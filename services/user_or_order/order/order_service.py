from ..data.order import ORDER_LIST


def get_order_by_user(user_id):
    """查询指定用户的订单。"""
    return [
        order for order in ORDER_LIST
        if order["user_id"] == user_id
    ]


def get_total_amount(user_id):
    """统计指定用户的订单总金额。"""
    return sum(order["amount"] for order in get_order_by_user(user_id))
