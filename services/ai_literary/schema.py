"""文学分析最终结构化回复：模型拉取文本并完成统计后按此形状填写。"""

from typing import Literal

from pydantic import BaseModel, Field


class FetchTextToolInput(BaseModel):
    """fetch_text_from_url 工具入参。"""

    url: str = Field(
        min_length=1,
        description="文档路径或完整 HTTP(S) URL",
    )


class AiLiteraryReply(BaseModel):
    """文学/文档分析结构化回复。仅在拉取文本并完成统计后使用。"""

    kind: Literal["literary"] = Field(description="固定为 literary，表示文学分析结果")
    gatsby_line_count: int = Field(description="包含子串 Gatsby 的行数，同行多次只计 1")
    daisy_first_line: int | None = Field(
        default=None,
        description="第一个包含 Daisy 的行号，从 1 起；未找到则不要输出该字段",
    )
    summary: str = Field(description="两句中性语言概要")
    markdown: str = Field(
        description="面向用户的 Markdown 正文：含行数、行号与概要，可用标题/列表，勿塞原始 JSON",
    )
