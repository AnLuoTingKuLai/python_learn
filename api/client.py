import os
from pathlib import Path

import requests
from dotenv import load_dotenv

from utils.logging import logging

from .exceptions import (
    HTTP_ERROR_MESSAGE_MAP,
    APIConnectionError,
    APIError,
    APIHTTPError,
    APITimeoutError,
)

# 当前文件位于 api 目录，上一级是项目根目录
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

logger = logging.getLogger(__name__)


class APIClient:
    """通用请求客户端：统一管理接口地址、请求头、超时时间和错误拦截。"""

    def __init__(self, base_url=None, token=None, timeout=10):
        # 未传入时从环境变量读取，方便各模块直接初始化
        base_url = base_url or os.getenv("API_BASE_URL")
        token = token or os.getenv("API_TOKEN")
        if not base_url:
            raise ValueError("请在 .env 中配置 API_BASE_URL")
        if not token:
            raise ValueError("请在 .env 中配置 API_TOKEN")

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {token}",
                "Accept": "application/json",
            }
        )

    def request(self, method, path, **kwargs):
        """发送请求并统一拦截错误，返回解析后的 JSON 数据。

        出错时记录日志并抛出 APIError 或其子类。
        """
        url = f"{self.base_url}/{path.lstrip('/')}"
        # 单个请求可以传入 timeout 覆盖默认值
        kwargs.setdefault("timeout", self.timeout)

        try:
            response = self.session.request(method=method, url=url, **kwargs)
            logger.info("%s %s %s", method, response.url, response.status_code)

            response.raise_for_status()

            # 204 等空响应没有 JSON 内容，直接返回 None
            if not response.content:
                return None
            return response.json()

        except requests.Timeout as error:
            logger.error("%s %s 请求超时", method, url)
            raise APITimeoutError("请求超时") from error
        except requests.ConnectionError as error:
            logger.error("%s %s 网络连接失败", method, url)
            raise APIConnectionError("网络连接失败") from error
        except requests.HTTPError as error:
            status_code = error.response.status_code
            error_message = HTTP_ERROR_MESSAGE_MAP.get(status_code, "HTTP 请求错误")
            logger.error("%s %s %s: %s", method, url, status_code, error_message)
            raise APIHTTPError(error_message, status_code) from error
        except requests.JSONDecodeError as error:
            logger.error("%s %s 响应内容不是有效的 JSON", method, url)
            raise APIError("响应内容不是有效的 JSON", response.status_code) from error
        except requests.RequestException as error:
            logger.error("%s %s 请求异常: %s", method, url, error)
            raise APIError(f"请求异常: {error}") from error

    def get(self, path, **kwargs):
        """发送 GET 请求。"""
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        """发送 POST 请求。"""
        return self.request("POST", path, **kwargs)

    def put(self, path, **kwargs):
        """发送 PUT 请求。"""
        return self.request("PUT", path, **kwargs)

    def patch(self, path, **kwargs):
        """发送 PATCH 请求。"""
        return self.request("PATCH", path, **kwargs)

    def delete(self, path, **kwargs):
        """发送 DELETE 请求。"""
        return self.request("DELETE", path, **kwargs)


# 全局共享实例，各业务接口模块复用同一个 Session
api_client = APIClient()
