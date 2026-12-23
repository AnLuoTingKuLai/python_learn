from ..data.user import users


# 1. get_user_by_id(user_id)：根据 ID 查找用户。

def get_user_by_id_or_name(user_id=None, user_name=None):
    # id 和姓名都没传时无法查找
    if user_id is None and user_name is None:
        return []

    matched_users = []
    for user in users:
        # 传入 id 或姓名任意一个匹配即可；姓名可能重复，所以要收集全部结果
        id_matched = user_id is not None and user["id"] == user_id
        name_matched = user_name is not None and user["name"] == user_name
        if id_matched or name_matched:
            matched_users.append(user)
    return matched_users

# 2. get_adult_users()：获取成年人。
def  get_adult_users():
    return [
        user for user in users
        if user["age"] >= 18
    ]

# 3. get_user_count()：返回用户数量。

def  get_user_count(user_list):
    return len(user_list)