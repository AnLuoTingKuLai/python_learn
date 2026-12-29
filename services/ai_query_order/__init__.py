"""订单查询：按用户问题中的订单号调用 query_order，返回结构化状态与 Markdown。"""

from langchain.agents import create_agent
from langchain.agents.middleware import ModelFallbackMiddleware
from langchain.agents.structured_output import ToolStrategy
from langgraph.checkpoint.memory import InMemorySaver

from core.ai_llm import create_llm
from services.ai_agent_result import to_agent_result
from services.ai_agent_result.schema import AiClarifyReply
from services.ai_query_order.prompt import ORDER_SYSTEM_PROMPT
from services.ai_query_order.schema import AiOrderReply
from services.ai_query_order.tools import query_order_tool
from utils.logging import logging

# 订单接口主模型；单次调用失败后再换备用模型
PRIMARY_LLM_NAME = "gemini-3-flash-preview"
FALLBACK_LLM_NAME = "deepseek-flash"
# 本接口 checkpointer 线程，与文学接口分开，避免串状态
ORDER_THREAD_ID = "query-order"


async def _invoke_agent(content):
    """跑订单查询 Agent：只挂 query_order，Gemini 优先，失败后同一轮改走 DeepSeek。"""
    logging.info(
        "query_order.invoke_agent 开始 content_length=%s primary=%s fallback=%s",
        len(content),
        PRIMARY_LLM_NAME,
        FALLBACK_LLM_NAME,
    )
    # 主模型：默认优先调用；单次调用失败时由 middleware 切换到备用模型
    primary_model = create_llm(PRIMARY_LLM_NAME)
    fallback_model = create_llm(FALLBACK_LLM_NAME)
    agent = create_agent(
        model=primary_model,
        tools=[query_order_tool],
        system_prompt=ORDER_SYSTEM_PROMPT,
        response_format=ToolStrategy(AiOrderReply | AiClarifyReply),
        middleware=[ModelFallbackMiddleware(fallback_model)],
        # 每次调用新建内存检查点，隔离各次请求的工具调用上下文
        checkpointer=InMemorySaver(),
    )
    agent_result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": content}]},
        {
            "configurable": {
                "thread_id": ORDER_THREAD_ID,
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
        "query_order.invoke_agent 完成 message_count=%s kind=%s",
        len(agent_result.get("messages") or []) if isinstance(agent_result, dict) else 0,
        kind,
    )
    return agent_result


async def query_order(content):
    """查询订单：根据用户问题中的订单号返回状态与 Markdown。

    Args:
        content: 用户原问题。

    Returns:
        含 structured_response 与 agent_output 的字典。
    """
    logging.info("query_order 开始 content_length=%s", len(content))
    agent_result = await _invoke_agent(content)
    result = to_agent_result(agent_result)
    logging.info(
        "query_order 完成 kind=%s output_length=%s",
        None
        if result["structured_response"] is None
        else result["structured_response"].get("kind"),
        len(result["agent_output"]),
    )
    return result
