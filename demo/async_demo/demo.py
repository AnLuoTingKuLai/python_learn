# 需求
# 1. 三个服务必须并发执行。
# 2. 整个聚合接口最多允许执行 5 秒。
# 3. 用户服务失败，整个业务失败。
# 4. 权限服务失败，降级为空对象。
# 5. 订单服务超过整体超时时间，取消未完成任务，并降级为空列表。
# 6. 被取消的任务必须记录日志。
# 7. 必须保证任务结束后资源清理逻辑得到执行。
# 8. 使用 time.perf_counter() 统计总耗时。
# 额外挑战
# 再实现一个场景：
# - 三个备用服务同时请求相同数据。
# - 谁先成功，就采用谁的结果。
# - 其他请求全部取消。
# - 等待取消任务完成清理。


# 使用方式
# 在main.py
# from demo.async_demo.demo import init as async_demo_init
# async_demo_init()
import asyncio

from utils.logging import logging
from utils.timer import timer


async def user_base_serve():
    logging.info("用户基础服务")
    await asyncio.sleep(2)
    return_data = {
        "id": 1001,
        "username": "zhangsan",
        "nickname": "张三",
        "email": "zhangsan@example.com",
        "enabled": True,
        "department": "技术部",
    }
    logging.info(f"{user_base_serve.__name__}返回数据:{return_data}")
    return return_data


async def user_permissions_serve():
    logging.info("权限服务")
    await asyncio.sleep(1)

    return_data = {
        "roles": ["admin", "developer"],
        "permissions": ["user:read", "user:write", "order:read"],
    }
    logging.info(f"{user_permissions_serve.__name__}返回数据:{return_data}")
    return return_data


async def order_serve():
    logging.info("订单服务")
    try:
        await asyncio.sleep(3)
        return_data = [
            {"id": 9001, "amount": 199.0, "status": "paid"},
            {"id": 9002, "amount": 299.0, "status": "pending"},
            {"id": 9003, "amount": 99.0, "status": "paid"},
        ]
        logging.info(f"{order_serve.__name__}返回数据:{return_data}")
        return return_data
    except asyncio.CancelledError:
        logging.warning("订单服务被取消")
        raise
    finally:
        # 正常结束、出错或被取消时都会执行，保证清理逻辑不会被跳过
        logging.info("订单服务清理完成")


async def message_serve():
    logging.info("消息服务")
    await asyncio.sleep(2)
    return_data = {"unread_count": 8}
    logging.info(f"{message_serve.__name__}返回数据:{return_data}")
    return return_data


async def main_init():
    user_info, permissions_info, orders_info, message_info = await asyncio.gather(
        user_base_serve(),
        user_permissions_serve(),
        asyncio.wait_for(order_serve(), timeout=5),
        message_serve(),
        return_exceptions=True,
    )

    if isinstance(user_info, Exception):
        logging.error("获取用户信息失败")
        raise RuntimeError("用户详情聚合失败") from user_info

    if isinstance(permissions_info, Exception):
        logging.error("未获取到权限信息 数据降级")
        permissions_info = {
            "roles": [],
            "permissions": [],
        }

    if isinstance(orders_info, Exception):
        logging.error("未获取到订单 数据降级")
        orders_info = []

    if isinstance(message_info, Exception):
        logging.error("未获取到消息信息 数据降级")
        message_info = {"unread_count": 0}

    return_data = {
        "user": user_info,
        "permissions": permissions_info,
        "orders": orders_info,
        "message": message_info,
    }
    logging.info("main函数执行结束 ")
    return return_data


@timer
async def main():
    try:
        async with asyncio.timeout(5):
            return await main_init()

    except TimeoutError:
        print("整个业务执行超时")


# 并发聚合用户详情，失败时按服务降级
def init():
    """演示并发请求用户、权限、订单和消息，并在部分服务失败时降级。"""
    result = asyncio.run(main())
    print(result)
