"""把 create_agent 的 invoke 结果收成结构化回复 + 可展示文本。订单与文学共用。"""

import json

from langchain_core.messages import AIMessage

from utils.logging import logging

# 允许的结构化回复 kind，校验不通过时统一置为 null
ALLOW_STRUCTURED_KIND_LIST = (
    "literary",
    "order",
    "clarify",
)


def _to_plain_dict(value):
    """把 Pydantic 模型或普通对象收成 dict；无法转换时返回 None。"""
    if value is None:
        return None
    if hasattr(value, "model_dump"):
        # 未找到的可选字段不输出，对齐文学分析缺 daisy_first_line 的约定
        return value.model_dump(exclude_none=True)
    if isinstance(value, dict):
        return value
    return None


def is_agent_structured_response(value):
    """判断对象是否为订单 / 文学 / 追问结构化回复。"""
    if value is None:
        return False
    plain_value = _to_plain_dict(value)
    if not isinstance(plain_value, dict):
        return False
    return plain_value.get("kind") in ALLOW_STRUCTURED_KIND_LIST


def _get_message_display_text(message):
    """从消息中取出可展示正文，避免把推理块暴露给用户。"""
    from_text = getattr(message, "text", None)
    if isinstance(from_text, str) and from_text.strip():
        return from_text.strip()

    content = getattr(message, "content", None)
    if isinstance(content, str):
        return content
    return ""


def _format_last_message_content(messages):
    """取最后一条有正文的 AI 回复，跳过仅含 tool_calls 的中间轮。"""
    for message in reversed(messages):
        if not isinstance(message, AIMessage):
            continue
        text = _get_message_display_text(message)
        if text:
            return text
    return ""


def _format_structured_response(structured_response):
    """把结构化回复转成可展示文本。业务结果优先 markdown，追问用 question。"""
    kind = structured_response.get("kind")
    if kind in ("literary", "order"):
        markdown = (structured_response.get("markdown") or "").strip()
        if markdown:
            return markdown

    if kind == "clarify":
        return structured_response.get("question") or ""

    return f"```json\n{json.dumps(structured_response, ensure_ascii=False, indent=2)}\n```"


def to_agent_result(agent_result):
    """把分支 invoke 结果收成对外返回值。

    Args:
        agent_result: create_agent 的 invoke 结果，需包含 structured_response、messages。

    Returns:
        含 structured_response 与 agent_output 的字典。
    """
    raw_structured = None
    messages = []
    if isinstance(agent_result, dict):
        raw_structured = agent_result.get("structured_response")
        messages = agent_result.get("messages") or []

    structured_response = None
    if is_agent_structured_response(raw_structured):
        structured_response = _to_plain_dict(raw_structured)

    if structured_response is not None:
        agent_output = _format_structured_response(structured_response)
    else:
        agent_output = _format_last_message_content(messages)

    logging.info(
        "to_agent_result kind=%s output_length=%s",
        None if structured_response is None else structured_response.get("kind"),
        len(agent_output),
    )
    return {
        "structured_response": structured_response,
        "agent_output": agent_output,
    }
