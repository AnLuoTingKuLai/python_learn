# 使用方式
# 在main.py
# from services.wraps_demo.demo import init as wraps_demo_init
# wraps_demo_init()

# 装饰器耗时统计
def init():
    """演示用 timer 装饰器统计获取用户列表的耗时。"""
    import time

    from services.wraps_demo.timer import timer

    @timer
    def get_user(user_id, enabled=True):
        """根据 ID 获取用户"""
        time.sleep(0.5)

        return {"id": user_id, "enabled": enabled}

    user = get_user(1001, enabled=False)

    print(user)
    print(get_user.__name__)
    print(get_user.__doc__)
