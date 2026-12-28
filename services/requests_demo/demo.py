# 使用方式
# 在main.py
# from services.requests_demo.demo import init as requests_demo_init
# requests_demo_init()

# HTTP 请求
def init():
    """演示使用 GET 查询用户，以及使用 POST 创建用户。"""
    import logging

    from api.modules.user_api import create_user, get_user_list

    # 请求 URL 和状态码由 APIClient 统一记录到日志
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    # 1. 使用 requests.get()。
    # 2. 使用 params 传递 id=1。
    # 3. 打印最终请求 URL。
    # 4. 解析 JSON。
    # 5. 输出用户名称和邮箱。
    response_data = get_user_list(1)
    print(response_data)

    for user in response_data:
        print(f"用户名:{user['name']},邮箱:{user['email']} ")

    # 1. 准备一个用户字典：
    # https://jsonplaceholder.typicode.com/users
    user = {"name": "Mike", "username": "mike001", "email": "mike@example.com"}
    # 2. 使用 POST 请求。
    # 3. 使用 json 参数提交数据。
    # 4. 设置 headers，包含 Accept: application/json。
    # 5. 输出状态码。
    # 6. 输出服务器返回的 JSON。
    # 7. 输出返回数据中的 id。
    response_data = create_user(user)
    print(response_data)
    print(response_data["id"])
