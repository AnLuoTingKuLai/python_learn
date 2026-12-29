"""统一组装接口返回，避免每个路由各自拼 code、data、message。"""

from typing import Any

from schemas.response import ApiResponse

# 成功时固定使用 0，前端据此判断业务是否成功
SUCCESS_CODE = 200


def success(data: Any = None, message: str = "ok") -> ApiResponse:
    """组装成功响应。

    Args:
        data: 业务数据，列表传数组，详情传对象，没有数据时为 None。
        message: 提示信息，默认 ok。

    Returns:
        统一结构的成功响应。
    """
    return ApiResponse(code=SUCCESS_CODE, data=data, message=message)


def fail(code: int, message: str, data: Any = None) -> ApiResponse:
    """组装失败响应。

    Args:
        code: 业务码，建议与 HTTP 状态码保持一致，例如 400、404、500。
        message: 失败原因，给调用方看。
        data: 失败时的附加数据，默认 None。

    Returns:
        统一结构的失败响应。
    """
    return ApiResponse(code=code, data=data, message=message)
