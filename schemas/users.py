"""用户接口的数据结构：描述创建、更新入参和返回给前端的用户字段。"""

from pydantic import BaseModel, EmailStr, Field

from schemas.table import TableBase


class UserBase(BaseModel):
    """创建用户时提交的资料字段。"""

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
    # 创建时没传启用状态，按启用处理
    user_enabled: bool = Field(default=True, description="是否启用")


class UserCreate(UserBase):
    """创建用户时前端提交的字段。id、创建时间、更新时间由系统生成。"""


class UserUpdate(BaseModel):
    """更新用户时前端提交的字段。未传的字段保持原值。id、创建时间、更新时间不接受用户传入。"""

    # 更新允许只传部分字段；有值时沿用与创建相同的长度约束
    user_name: str | None = Field(
        default=None,
        min_length=3,
        max_length=30,
        description="用户姓名",
    )
    user_nickname: str | None = Field(
        default=None,
        min_length=2,
        max_length=20,
        description="用户昵称",
    )
    user_email: EmailStr | None = Field(default=None, description="用户邮箱")
    user_age: int | None = Field(default=None, description="用户年龄")
    user_department_id: int | None = Field(default=None, description="部门 id")
    user_department_name: str | None = Field(default=None, description="部门名称")
    user_mobile: int | None = Field(default=None, description="手机号")
    user_enabled: bool | None = Field(default=None, description="是否启用")


class UserResponse(BaseModel):
    """查询用户时返回的完整用户信息。只描述已落库字段，含系统生成的 id 和时间。"""

    # id：系统生成，创建后不可改
    id: int = Field(description="用户 id")
    # 出参不套用创建时的长度校验，避免历史数据被拦住
    user_name: str = Field(description="用户姓名")
    user_nickname: str = Field(description="用户昵称")
    user_email: EmailStr = Field(description="用户邮箱")
    user_age: int = Field(description="用户年龄")
    user_department_id: int = Field(description="部门 id")
    user_department_name: str = Field(description="部门名称")
    user_mobile: int = Field(description="手机号")
    user_enabled: bool = Field(description="是否启用")
    # 按 "YYYY-MM-DD HH:MM:SS" 字符串返回
    user_created_at: str = Field(description="创建时间")
    user_updated_at: str = Field(description="更新时间")


class UserListResponse(TableBase):
    """查询用户列表时返回的分页结果。分页字段来自 TableBase，这里只补当前页用户。"""

    data: list[UserResponse] = Field(description="当前页用户列表")
