"""按调用方传入的模型名创建 LangChain 聊天模型。各业务链自行创建，不做模块级单例。"""

from langchain.chat_models import init_chat_model

from core.ai_config import (
    get_deepseek_api_key,
    get_deepseek_model,
    get_default_model_name,
    get_gemini_api_key,
    get_gemini_model,
    get_ollama_base_url,
    get_ollama_model,
)
from utils.logging import logging

# 未传模型名且 DEFAULT_MODEL 为空时的兜底映射名
DEFAULT_DEEPSEEK_MODEL = "deepseek-flash"

# 调用方传入的映射名，不是供应商侧的模型 ID
LLM_NAME_OLLAMA = "ollama"
LLM_NAME_DEEPSEEK = "deepseek-flash"
LLM_NAME_GEMINI = "gemini-3-flash-preview"

ALLOW_LLM_NAME_LIST = (
    LLM_NAME_OLLAMA,
    LLM_NAME_DEEPSEEK,
    LLM_NAME_GEMINI,
)


def _require_api_key(api_key, env_name):
    """云端模型必须有密钥；缺失时直接失败，避免把空密钥交给供应商。"""
    if api_key:
        return api_key
    raise ValueError(f"请在 .env 中配置 {env_name}")


def create_llm(model_name=""):
    """按模型名创建对应 LLM。

    Args:
        model_name: ollama、deepseek-flash 或 gemini-3-flash-preview。
            空字符串时改用 DEFAULT_MODEL，再兜底 DEFAULT_DEEPSEEK_MODEL。

    Returns:
        初始化完成的 LangChain 聊天模型实例。
    """
    # 优先级：调用方显式传入 > 环境变量 DEFAULT_MODEL > 兜底常量
    resolved_name = model_name or get_default_model_name() or DEFAULT_DEEPSEEK_MODEL
    logging.info("create_llm 开始 model_name=%s", resolved_name)

    if resolved_name not in ALLOW_LLM_NAME_LIST:
        raise ValueError(f"未登记模型 {resolved_name}")

    if resolved_name == LLM_NAME_OLLAMA:
        model = init_chat_model(
            get_ollama_model(),
            model_provider="ollama",
            base_url=get_ollama_base_url(),
            # deepseek-r1 默认会长思考，工具调用和翻译先关掉
            reasoning=False,
        )
    elif resolved_name == LLM_NAME_DEEPSEEK:
        model = init_chat_model(
            get_deepseek_model(),
            model_provider="deepseek",
            api_key=_require_api_key(get_deepseek_api_key(), "DEEPSEEK_API_KEY"),
            extra_body={
                # 官方默认开思考；关闭后下面的 effort 暂无效果，保留便于以后再开
                "thinking": {"type": "disabled"},
                "reasoning_effort": "low",
            },
        )
    else:
        model = init_chat_model(
            get_gemini_model(),
            model_provider="google_genai",
            api_key=_require_api_key(get_gemini_api_key(), "GEMINI_API_KEY"),
        )

    logging.info("create_llm 完成 model_name=%s", resolved_name)
    return model
