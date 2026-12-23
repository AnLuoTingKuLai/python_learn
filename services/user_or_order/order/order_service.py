
from ..data.order import orders


# 实现：
# 1. get_orders_by_user(user_id)：查询指定用户的订单。

def get_order_by_user(user_id):
    return [
        order for order in orders
        if order["user_id"] == user_id
    ]

# 2. get_total_amount(user_id)：统计指定用户的订单总金额。

def get_total_amount(user_id):
    return sum(order["amount"] for order in get_order_by_user(user_id))


