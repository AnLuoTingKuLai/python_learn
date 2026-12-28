# 常见 HTTP 错误状态码对应的提示
HTTP_ERROR_MESSAGE_MAP = {
    400: "请求参数错误",
    401: "未登录或登录已过期",
    403: "没有访问权限",
    404: "请求的资源不存在",
    405: "请求方法不被允许",
    408: "请求超时",
    429: "请求过于频繁",
    500: "服务器内部错误",
    502: "网关错误",
    503: "服务暂时不可用",
    504: "网关超时",
}


class APIError(Exception):
    """接口请求异常的基类，保存提示信息和 HTTP 状态码。"""

    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class APITimeoutError(APIError):
    """请求超时。"""


class APIConnectionError(APIError):
    """网络连接失败。"""


class APIHTTPError(APIError):
    """服务器返回 4xx 或 5xx 状态码。"""
