from ..data.user import USER_LIST


def get_user_by_id_or_name(user_id=None, user_name=None):
    """根据 ID 或姓名查找用户；姓名可能重复，因此返回列表。"""
    # id 和姓名都没传时无法查找
    if user_id is None and user_name is None:
        return []

    matched_user_list = []
    for user in USER_LIST:
        # 传入 id 或姓名任意一个匹配即可；姓名可能重复，所以要收集全部结果
        id_matched = user_id is not None and user["id"] == user_id
        name_matched = user_name is not None and user["name"] == user_name
        if id_matched or name_matched:
            matched_user_list.append(user)
    return matched_user_list


def get_adult_users():
    """返回年龄大于等于 18 的用户列表。"""
    return [
        user for user in USER_LIST
        if user["age"] >= 18
    ]


def get_user_count(user_list):
    """返回用户列表数量。"""
    return len(user_list)
