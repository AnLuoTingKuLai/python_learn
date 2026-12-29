"""翻译调用：先初译，长文再润色，并返回两份正文。固定走本地 Ollama。"""

from langgraph.graph import END, START, StateGraph

from core.ai_llm import create_llm
from services.ai_translate.prompt import (
    build_polish_system_prompt,
    build_translate_system_prompt,
)
from services.ai_translate.schema import AiTranslateGraphState
from utils.logging import logging

# 原文超过该长度视为长文，初译后再走润色节点
LONG_TEXT_MIN_LENGTH = 10

# 翻译模型按需创建，避免导入模块时就要求 Ollama 可用
_translate_llm = None


def _get_translate_llm():
    """翻译固定使用本地 Ollama，与工具调用的默认模型分开。"""
    global _translate_llm
    if _translate_llm is None:
        _translate_llm = create_llm("ollama")
    return _translate_llm


def _read_message_text(message):
    """取出模型返回的正文。"""
    text = getattr(message, "text", None)
    if isinstance(text, str):
        return text
    content = getattr(message, "content", None)
    if isinstance(content, str):
        return content
    return ""


async def _translate_node(state):
    """初译：把原文翻成目标语。原文用标签包裹，问句只翻译不回答。"""
    logging.info(
        "translate_node 开始 language=%s text_length=%s",
        state["language"],
        len(state["text"]),
    )
    llm = _get_translate_llm()
    message = await llm.ainvoke(
        [
            {
                "role": "system",
                "content": build_translate_system_prompt(state["language"]),
            },
            # 用标签包住原文，避免模型把问句当成对自己的 user 指令
            {"role": "user", "content": f"<原文>\n{state['text']}\n</原文>"},
        ]
    )
    translation = _read_message_text(message)
    logging.info("translate_node 完成 translation_length=%s", len(translation))
    return {"translation": translation}


async def _polish_node(state):
    """润色：在初译基础上整理通顺度，不覆盖 translation。"""
    logging.info("polish_node 开始 translation_length=%s", len(state["translation"]))
    llm = _get_translate_llm()
    message = await llm.ainvoke(
        [
            {
                "role": "system",
                "content": build_polish_system_prompt(state["language"]),
            },
            # 用标签包住初译，避免模型把译文里的问句当成新指令作答
            {"role": "user", "content": f"<译文>\n{state['translation']}\n</译文>"},
        ]
    )
    polished = _read_message_text(message)
    logging.info("polish_node 完成 polished_length=%s", len(polished))
    return {"polished": polished}


def _route_after_translate(state):
    """初译后分流：长文走 polish，短文直接结束。"""
    # 严格大于阈值才润色；等于阈值视为短文，减少本地模型二次推理耗时
    if len(state["text"]) > LONG_TEXT_MIN_LENGTH:
        next_node = "polish"
    else:
        next_node = END
    logging.info(
        "route_after_translate text_length=%s next=%s",
        len(state["text"]),
        next_node,
    )
    return next_node


# 编译后的翻译图：始终初译，长文额外润色，两份结果并存
translate_graph = (
    StateGraph(AiTranslateGraphState)
    .add_node("translate", _translate_node)
    .add_node("polish", _polish_node)
    .add_edge(START, "translate")
    .add_conditional_edges("translate", _route_after_translate, ["polish", END])
    .add_edge("polish", END)
    .compile()
)


async def translate_text(language, text):
    """走翻译图，返回初译与润色两份正文。

    Args:
        language: 目标语言。
        text: 原文。

    Returns:
        translation 为初译；polished 为润色，短文为空串。
    """
    logging.info("translate_text 开始 language=%s text_length=%s", language, len(text))
    state = await translate_graph.ainvoke(
        {
            "language": language,
            "text": text,
            # 显式初始化为空串，避免短文跳过 polish 时出现空值
            "translation": "",
            "polished": "",
        }
    )
    logging.info(
        "translate_text 完成 translation_length=%s polished_length=%s",
        len(state["translation"]),
        len(state["polished"]),
    )
    return {
        "translation": state["translation"],
        "polished": state["polished"],
    }
