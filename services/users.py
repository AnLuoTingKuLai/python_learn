"""用户业务处理：从演示 JSON 读取数据，并按接口需要筛选、查询、创建、更新、删除。"""

import json
from datetime import datetime

from utils.file import get_project_path, write_json

# 用户演示数据相对项目根目录的路径，各业务函数共用
USER_LIST_PATH = get_project_path("data/users.json")


def load_user_list():
    """读取 data/users.json，返回完整用户列表。"""
    with open(USER_LIST_PATH, encoding="utf-8") as file:
        return json.load(file)


# 获取用户列表
def get_user_list(
    keyword,
    enabled,
    page,
    page_size,
):
    """按 keyword、enabled 筛选用户，返回总数和当前页数据。"""
    user_list = load_user_list()
    matched_user_list = []

    for user in user_list:
        # 有 keyword 时，姓名必须包含该关键词；没传则不过滤姓名
        if keyword is not None and keyword not in user["user_name"]:
            continue

        # 有 enabled 时，启用状态必须相等；没传则不过滤启用状态
        if enabled is not None and user["user_enabled"] is not enabled:
            continue

        matched_user_list.append(user)

    # 分页：page 从 1 开始
    start_index = (page - 1) * page_size
    end_index = start_index + page_size

    return {
        "total": len(matched_user_list),
        "page": page,
        "page_size": page_size,
        "data": matched_user_list[start_index:end_index],
    }


def get_user_info(user_id):
    """按用户 id 查找单个用户，找不到时返回 None。"""
    user_list = load_user_list()

    for user in user_list:
        # JSON 字段是 id，路径参数名是 user_id，这里按 id 精确匹配
        if user["id"] == user_id:
            return user

    return None


def create_user(user_data):
    """新增用户并写回 JSON，返回创建后的完整用户。"""
    user_list = load_user_list()
    # 新 id 取当前最大 id 加 1；没有数据时从 1 开始
    next_id = max((user["id"] for user in user_list), default=0) + 1
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_user = {
        "id": next_id,
        "user_name": user_data["user_name"],
        "user_nickname": user_data["user_nickname"],
        "user_email": user_data["user_email"],
        "user_age": user_data["user_age"],
        "user_department_id": user_data["user_department_id"],
        "user_department_name": user_data["user_department_name"],
        "user_mobile": user_data["user_mobile"],
        # 创建时没传启用状态，按启用处理
        "user_enabled": user_data.get("user_enabled", True),
        "user_created_at": current_time,
        "user_updated_at": current_time,
    }
    user_list.append(new_user)
    write_json("data/users.json", user_list)
    return new_user


def delete_user(user_id):
    """按用户 id 删除用户并写回 JSON；找不到时返回 None。"""
    user_list = load_user_list()
    matched_user = get_user_info(user_id)
    if matched_user is None:
        return None

    # 只保留 id 不等于目标用户的记录
    next_user_list = [user for user in user_list if user["id"] != user_id]
    write_json("data/users.json", next_user_list)
    return user_id


def update_user(
    user_id,
    user_data,
):
    """按用户 id 更新资料并写回 JSON；找不到时返回 None。"""
    user_list = load_user_list()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for index, user in enumerate(user_list):
        if user["id"] != user_id:
            continue

        # id 和创建时间沿用原记录，更新时间由系统写入
        updated_user = {
            "id": user["id"],
            "user_name": user_data["user_name"],
            "user_nickname": user_data["user_nickname"],
            "user_email": user_data["user_email"],
            "user_age": user_data["user_age"],
            "user_department_id": user_data["user_department_id"],
            "user_department_name": user_data["user_department_name"],
            "user_mobile": user_data["user_mobile"],
            "user_enabled": user_data.get("user_enabled", True),
            "user_created_at": user["user_created_at"],
            "user_updated_at": current_time,
        }
        user_list[index] = updated_user
        write_json("data/users.json", user_list)
        return updated_user

    return None
