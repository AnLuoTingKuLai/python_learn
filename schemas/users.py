"""用户接口的数据结构：描述返回给前端的用户字段。"""

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """创建和更新共用的用户资料字段。"""

    # username：必填，3～30 个字符
    user_name: str = Field(
        min_length=3,
        max_length=30,
        description="用户姓名",
    )
    # nickname：必填，2～20 个字符
    user_nickname: str = Field(
        min_length=2,
        max_length=20,
        description="用户昵称",
    )
    user_email: EmailStr = Field(description="用户邮箱")
    user_age: int = Field(description="用户年龄")
    user_department_id: int = Field(description="部门 id")
    user_department_name: str = Field(description="部门名称")
    user_mobile: int = Field(description="手机号")
    user_enabled: bool = Field(default=True, description="是否启用")


class UserCreate(UserBase):
    """创建用户时前端提交的字段。id、创建时间、更新时间由系统生成。"""


class UserUpdate(UserBase):
    """更新用户时前端提交的字段。id、创建时间、更新时间不接受用户传入。"""
