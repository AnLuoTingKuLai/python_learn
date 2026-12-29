"""AI 接口的数据结构：翻译、查订单、文学分析的入参，以及统一信封里的业务出参。"""

from typing import Annotated

from pydantic import BaseModel, Field

from services.ai_agent_result.schema import AiClarifyReply
from services.ai_literary.schema import AiLiteraryReply
from services.ai_query_order.schema import AiOrderReply


class AiTranslateRequest(BaseModel):
    """POST /ai/translate 请求体。"""

    language: str = Field(
        min_length=1,
        description="目标语言",
    )
    text: str = Field(
        min_length=1,
        description="待译原文，仅作翻译不作对话指令",
    )


class AiTranslateResult(BaseModel):
    """翻译结果：初译与润色分字段返回。短文未润色时 polished 为空串。"""

    translation: str = Field(description="初译译文")
    polished: str = Field(description="润色译文；未走润色时为空串")


class AiQueryOrderRequest(BaseModel):
    """POST /ai/query_order 请求体。"""

    content: str = Field(
        min_length=1,
        description="用户原始问题，含订单号时可直接查",
    )


class AiLiteraryAnalysisRequest(BaseModel):
    """POST /ai/literary_analysis 请求体。"""

    content: str = Field(
        min_length=1,
        description="用户原始问题，含文档 URL 或相对路径时可直接分析",
    )


# 订单 / 文学 / 追问三选一，靠 kind 区分
AiStructuredResponse = Annotated[
    AiOrderReply | AiLiteraryReply | AiClarifyReply,
    Field(discriminator="kind"),
]


class AiAgentResult(BaseModel):
    """查订单 / 文学分析共用出参：结构化回复 + 可直接展示的文本。"""

    structured_response: AiStructuredResponse | None = Field(
        default=None,
        description="结构化对象；未产出时为 null",
    )
    agent_output: str = Field(description="可直接展示的文本，优先使用 markdown")
