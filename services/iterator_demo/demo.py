# 使用方式
# 在main.py
# from services.iterator_demo.demo import init as iterator_demo_init
# iterator_demo_init()

# 订单迭代演示数据
ORDER_LIST = [
    {"id": 101, "amount": 200, "status": "paid"},
    {"id": 102, "amount": 300, "status": "pending"},
    {"id": 103, "amount": 500, "status": "paid"},
    {"id": 104, "amount": 800, "status": "paid"},
]


# 订单迭代器
def init():
    """用 OrderIterator 遍历订单列表并打印每条订单。"""
    from services.iterator_demo.order_iterator import OrderIterator

    # 要求：
    # 1. 创建 OrderIterator 类。
    # 2. 初始化时接收订单列表。
    # 3. 实现 __iter__()。
    # 4. 实现 __next__()。
    # 5. 每次返回一条订单。
    # 6. 全部订单遍历完毕后，正确结束迭代。
    # 7. 使用 for 循环遍历订单，打印订单 ID。
    user_order = OrderIterator(ORDER_LIST)
    for order in user_order:
        print(order)
