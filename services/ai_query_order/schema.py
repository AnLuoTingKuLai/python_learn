"""订单查询最终结构化回复：模型调用 query_order 后按此形状填写。"""

from typing import Literal

from pydantic import BaseModel, Field


class QueryOrderToolInput(BaseModel):
    """query_order 工具入参。"""

    order_id: str = Field(description="订单编号")


class AiOrderReply(BaseModel):
    """订单查询结构化回复。仅在调用了 query_order 后使用。"""

    kind: Literal["order"] = Field(description="固定为 order，表示订单查询结果")
    order_id: str = Field(description="订单编号")
    status: str = Field(description="订单状态文案，如已发货")
    markdown: str = Field(
        description="面向用户的 Markdown 正文：说明订单号与状态，可用简短段落或列表，勿塞原始 JSON",
    )
