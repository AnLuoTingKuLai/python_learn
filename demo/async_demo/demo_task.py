# 使用方式
# 在main.py
# from demo.async_demo.demo_task import init as async_demo_task_init
# async_demo_task_init()
import asyncio
import time


async def get_user():
    print("开始获取用户")

    await asyncio.sleep(2)

    print("用户获取完成")

    return {"name": "Tom"}


async def get_orders():
    print("开始获取订单")

    await asyncio.sleep(3)

    print("订单获取完成")

    return [{"id": 101}, {"id": 102}]


async def main():
    start = time.time()

    task1 = asyncio.create_task(get_user())
    task2 = asyncio.create_task(get_orders())

    print("两个任务已经创建")

    user = await task1
    orders = await task2

    print("用户数据：", user)
    print("订单数据：", orders)

    print("总耗时：", time.time() - start)


# create_task 并发任务
def init():
    """演示用 asyncio.create_task 并发获取用户和订单。"""
    asyncio.run(main())


# 两个任务已经创建
# 开始获取用户
# 开始获取订单
# 用户获取完成
# 订单获取完成
# 用户数据： {'name': 'Tom'}
# 订单数据： [{'id': 101}, {'id': 102}]
# 总耗时： 3.0016698837280273
