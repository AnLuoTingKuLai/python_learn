"""缺参追问的最终回复结构。订单缺订单号、文学缺 URL/路径时使用。"""

from typing import Literal

from pydantic import BaseModel, Field


class AiClarifyReply(BaseModel):
    """缺必要参数时的追问。不要臆造订单号或 URL。"""

    kind: Literal["clarify"] = Field(description="固定为 clarify，表示需要用户补充信息")
    question: str = Field(description="向用户追问的简短问题")
