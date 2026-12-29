# 使用方式
# 在main.py
# from demo.async_demo.demo_gather import init as async_demo_gather_init
# async_demo_gather_init()
import asyncio
import time


async def get_user(user_id):
    print("开始请求用户服务")

    await asyncio.sleep(2)

    print("用户服务完成")

    return {"id": user_id, "name": "Tom"}


async def get_permissions(user_id):
    print("开始请求权限服务")

    await asyncio.sleep(1)

    print("权限服务完成")

    return ["read", "write"]


async def get_orders(user_id):
    print("开始请求订单服务")

    await asyncio.sleep(3)

    print("订单服务完成")

    return [{"id": 101, "amount": 200}, {"id": 102, "amount": 300}]


async def main():
    start = time.perf_counter()

    user, permissions, orders = await asyncio.gather(get_user(1), get_permissions(1), get_orders(1))

    result = {"user": user, "permissions": permissions, "orders": orders}

    print("最终结果：", result)

    print("总耗时：", round(time.perf_counter() - start, 2))


# gather 并发请求并汇总结果
def init():
    """演示用 asyncio.gather 并发请求用户、权限和订单，并汇总结果。"""
    asyncio.run(main())
