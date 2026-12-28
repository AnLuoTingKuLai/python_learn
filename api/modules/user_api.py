from ..client import api_client


def get_user_list(user_id=None, **kwargs):
    """查询用户列表；传入 user_id 时按 ID 筛选。"""
    params = {"id": user_id} if user_id is not None else None
    return api_client.get("/users", params=params, **kwargs)


def create_user(user):
    """创建用户，返回服务器返回的用户数据。"""
    return api_client.post("/users", json=user)
