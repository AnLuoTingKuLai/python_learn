# 使用方式
# 在main.py
# from services.requests_demo.demo_error import init as requests_demo_error_init
# requests_demo_error_init()

# 任务 1：构建请求头
# 要求：
# - Authorization 使用 Bearer Token。
# - Accept 设置为 application/json。

# 任务 2：发送 GET 请求
# 要求：
# - 使用 requests.get()。
# - 设置 headers。
# - 设置 timeout=(3, 10)。

# 任务 3：处理响应
# 要求：
# - 输出状态码。
# - 使用 raise_for_status()。
# - 解析 JSON。
# - 输出用户数据。

# 任务 4：异常处理
# 分别处理：
# - Timeout
# - HTTPError
# - ConnectionError
# - RequestException

# 任务 5：环境变量
# 将 Token 改为通过 os.getenv() 获取，不再硬编码。

# HTTP 请求异常处理
def init():
    """演示携带 Bearer Token 请求用户数据，并分别处理请求异常。"""
    import logging

    from api import APIConnectionError, APIError, APIHTTPError, APITimeoutError
    from api.modules.user_api import get_user_list

    # 请求 URL 和状态码由 APIClient 统一记录到日志
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        response_data = get_user_list(timeout=(3, 10))
        print("输出用户数据。", response_data)
    except APITimeoutError:
        print("请求超时")
    except APIConnectionError:
        print("网络连接失败")
    except APIHTTPError as error:
        print("输出状态码", error.status_code)
        print(f"HTTP 请求错误: {error}")
    except APIError as error:
        print(f"请求异常: {error}")
