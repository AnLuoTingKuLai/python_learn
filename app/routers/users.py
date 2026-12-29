from fastapi import APIRouter, Query

from core.response import fail, success
from schemas.response import ApiResponse
from schemas.users import UserCreate, UserListResponse, UserResponse, UserUpdate
from services.users import (
    create_user as create_user_service,
    delete_user as delete_user_service,
    get_user_info as get_user_info_service,
    get_user_list as get_user_list_service,
    update_user as update_user_service,
)

router = APIRouter(prefix="/users", tags=["用户管理"])


@router.get("/", summary="查询用户列表", response_model=ApiResponse[UserListResponse])
async def get_users(
    keyword: str | None = Query(
        default=None,
        min_length=1,
        max_length=50,
    ),
    enabled: bool | None = Query(
        default=None,
    ),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
):
    """返回用户列表。当前为演示数据。"""
    # 查询参数名与 get_user_list_service 一致，按同名关键字透传
    user_list = get_user_list_service(
        keyword=keyword,
        enabled=enabled,
        page=page,
        page_size=page_size,
    )
    return success(data=user_list, message="查询成功")


@router.get("/{user_id}", summary="查询用户详情", response_model=ApiResponse[UserResponse])
async def get_user(user_id: int):
    """根据路径参数 `user_id` 返回单个用户。当前为演示数据。"""
    user_data = get_user_info_service(user_id)
    if user_data is not None:
        return success(data=user_data, message="查询成功")
    # 演示数据里没有该 id 时，按资源不存在返回
    return fail(code=404, message="用户不存在")


@router.post("/", summary="创建用户", response_model=ApiResponse[None])
async def create_user(user: UserCreate):
    """创建用户。当前仅返回成功信息。"""
    try:
        create_user_service(user.model_dump())
        return success(message="创建成功")
    except KeyError, OSError, TypeError, ValueError:
        return fail(code=500, message="创建失败")


@router.put("/{user_id}", summary="更新用户", response_model=ApiResponse[None])
async def update_user(
    user_id: int,
    user: UserUpdate,
):
    """根据路径参数 `user_id` 更新用户。id 和创建时间不可改，更新时间由系统写入。"""
    # 只提交前端显式传入的字段，未传字段不覆盖原值
    updated_user = update_user_service(
        user_id,
        user.model_dump(exclude_unset=True),
    )
    if updated_user is not None:
        return success(message="更新成功")
    # 演示数据里没有该 id 时，按资源不存在返回
    return fail(code=404, message="用户不存在")


@router.delete("/{user_id}", summary="删除用户", response_model=ApiResponse[int])
async def delete_user(user_id: int):
    """根据路径参数 `user_id` 删除用户。"""
    deleted_user_id = delete_user_service(user_id)
    if deleted_user_id is not None:
        return success(data=deleted_user_id, message="删除成功")
    # 演示数据里没有该 id 时，按资源不存在返回
    return fail(code=404, message="用户不存在")
