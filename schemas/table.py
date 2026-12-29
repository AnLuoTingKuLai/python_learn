"""表格列表共用结构：描述分页结果里的总数、页码和每页条数。"""

from pydantic import BaseModel, Field


class TableBase(BaseModel):
    """表格列表共用的分页结果字段。总数、页码、每页条数与具体业务无关。"""

    total: int = Field(description="筛选后的总条数")
    page: int = Field(description="当前页码")
    page_size: int = Field(description="每页条数")
