"""订单查询工具：按订单编号返回状态。当前为演示占位，未连接真实数据库。"""

from langchain.tools import tool

from services.ai_query_order.schema import QueryOrderToolInput
from utils.logging import logging


@tool(
    "query_order",
    args_schema=QueryOrderToolInput,
    description=(
        "根据订单编号查询订单状态（发货/物流等）。"
        "仅在用户给出订单号或询问订单进度时使用；没有订单号时不要调用。"
    ),
)
async def query_order_tool(order_id: str) -> str:
    """根据订单编号查询订单状态；用户询问订单进度时由 Agent 调用。"""
    logging.info("query_order 开始 order_id=%s", order_id)
    # 实际项目中替换成订单数据库查询
    result = f"订单 {order_id} 的状态：已发货"
    logging.info("query_order 完成 order_id=%s result=%s", order_id, result)
    return result
