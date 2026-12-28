from ..client import api_client


def get_order_list():
    """查询订单列表。"""
    return api_client.get("/orders")
