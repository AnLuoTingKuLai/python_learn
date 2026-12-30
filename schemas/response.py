"""统一接口返回结构：所有接口都按 code、data、message 三个字段返回。"""

from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """统一接口返回。列表接口 data 为数组，详情接口 data 为对象。"""

    code: int = Field(description="业务码，200 表示成功")
    data: T | None = Field(default=None, description="业务数据，失败时一般为 null")
    message: str = Field(description="提示信息")
