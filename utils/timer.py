import inspect
import time
from datetime import datetime
from functools import wraps

from utils.logging import logging


def _log_end(func, start):
    """记录函数的结束时间和执行耗时。"""
    end = time.perf_counter()
    logging.info("%s 结束时间：%s", func.__name__, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    logging.info("执行耗时：%.4f 秒", end - start)


def timer(func):
    """记录同步或异步函数的开始时间、结束时间和执行耗时，并保留原函数的名称和文档。"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("%s 开始时间：%s", func.__name__, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            _log_end(func, start)

    @wraps(func)
    async def async_wrapper(*args, **kwargs):
        logging.info("%s 开始时间：%s", func.__name__, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        start = time.perf_counter()

        try:
            # 必须 await 到协程执行结束，否则统计到的只是创建协程的时间
            return await func(*args, **kwargs)
        finally:
            _log_end(func, start)

    if inspect.iscoroutinefunction(func):
        return async_wrapper
    return wrapper
