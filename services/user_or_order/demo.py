# 使用方式
# 在main.py
# from services.user_or_order.demo import init as user_or_order_init
# user_or_order_init()

# 用户查询和订单查询的
def init():
    """演示按姓名查用户、查成年用户、查订单和统计金额。"""
    import services.user_or_order.order.order_service as order
    from services.user_or_order.user.user_service import get_adult_users, get_user_by_id_or_name

    # user_name = input("请输入用户名称")
    user_name = "Tom"

    # 要求：
    # - 使用 from xxx import xxx 导入函数。
    # - 查询 Tom 的信息。
    user_info = get_user_by_id_or_name(
        user_name=user_name,
    )
    user_id = user_info[0]["id"] if user_info[0] else None
    print("user_info", user_info)
    # - 查询成年人列表。
    adult_user_list = get_adult_users()
    print("adult_user_list", adult_user_list)
    # - 查询 Tom 的订单。

    user_order = order.get_order_by_user(user_id)
    print("user_order", user_order)

    # - 计算 Tom 的订单总金额。
    user_order_total_amount = order.get_total_amount(user_id)

    print("user_order_total_amount", user_order_total_amount)
