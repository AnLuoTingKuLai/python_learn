"""文学分析：按用户问题中的 URL/路径拉取文本，统计并摘要，返回结构化结果与 Markdown。"""

from langchain.agents import create_agent
from langchain.agents.middleware import ModelFallbackMiddleware
from langchain.agents.structured_output import ToolStrategy
from langgraph.checkpoint.memory import InMemorySaver

from core.ai_llm import create_llm
from services.ai_agent_result import to_agent_result
from services.ai_agent_result.schema import AiClarifyReply
from services.ai_literary.prompt import LITERARY_SYSTEM_PROMPT
from services.ai_literary.schema import AiLiteraryReply
from services.ai_literary.tools import fetch_text_from_url_tool
from utils.logging import logging

# 文学接口主模型；单次调用失败后再换备用模型
PRIMARY_LLM_NAME = "gemini-3-flash-preview"
FALLBACK_LLM_NAME = "deepseek-flash"
# 本接口 checkpointer 线程，与订单接口分开，避免串状态
LITERARY_THREAD_ID = "literary-analysis"


async def _invoke_agent(content):
    """跑文学分析 Agent：只挂 fetch_text_from_url，Gemini 优先，失败后同一轮改走 DeepSeek。"""
    logging.info(
        "literary.invoke_agent 开始 content_length=%s primary=%s fallback=%s",
        len(content),
        PRIMARY_LLM_NAME,
        FALLBACK_LLM_NAME,
    )
    primary_model = create_llm(PRIMARY_LLM_NAME)
    fallback_model = create_llm(FALLBACK_LLM_NAME)
    agent = create_agent(
        model=primary_model,
        tools=[fetch_text_from_url_tool],
        system_prompt=LITERARY_SYSTEM_PROMPT,
        response_format=ToolStrategy(AiLiteraryReply | AiClarifyReply),
        middleware=[ModelFallbackMiddleware(fallback_model)],
        checkpointer=InMemorySaver(),
    )
    agent_result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": content}]},
        {
            "configurable": {
                "thread_id": LITERARY_THREAD_ID,
            },
        },
    )
    structured_response = None
    if isinstance(agent_result, dict):
        structured_response = agent_result.get("structured_response")
    kind = None
    if hasattr(structured_response, "kind"):
        kind = structured_response.kind
    elif isinstance(structured_response, dict):
        kind = structured_response.get("kind")
    logging.info(
        "literary.invoke_agent 完成 message_count=%s kind=%s",
        len(agent_result.get("messages") or []) if isinstance(agent_result, dict) else 0,
        kind,
    )
    return agent_result


async def literary_analysis(content):
    """文学分析：根据用户问题中的文档 URL/路径做统计与摘要。

    Args:
        content: 用户原问题。

    Returns:
        含 structured_response 与 agent_output 的字典。
    """
    logging.info("literary_analysis 开始 content_length=%s", len(content))
    agent_result = await _invoke_agent(content)
    result = to_agent_result(agent_result)
    logging.info(
        "literary_analysis 完成 kind=%s output_length=%s",
        None
        if result["structured_response"] is None
        else result["structured_response"].get("kind"),
        len(result["agent_output"]),
    )
    return result
