"""文学分析工具：按路径或 URL 拉取纯文本。相对路径指向本服务 public 静态资源。"""

from urllib.parse import urljoin

import httpx
from langchain.tools import tool

from core.ai_config import get_public_base_url
from services.ai_literary.schema import FetchTextToolInput
from utils.logging import logging

# 单次拉取超时（秒）；对应 Nest 的 120_000 毫秒
FETCH_TIMEOUT_SECONDS = 120


def resolve_fetch_url(url):
    """把相对路径收成可请求的绝对 URL。相对路径默认指向本服务静态资源。"""
    trimmed = url.strip()
    # 已是完整 HTTP(S) 地址时直接使用，不拼接本地基址
    if trimmed.lower().startswith("http://") or trimmed.lower().startswith("https://"):
        return trimmed
    # 与 Nest new URL(trimmed, base) 一致：相对路径拼到 PUBLIC_BASE_URL / 本机端口
    return urljoin(get_public_base_url(), trimmed)


@tool(
    "fetch_text_from_url",
    args_schema=FetchTextToolInput,
    description=(
        "从路径或 URL 拉取文档纯文本，供文学/文档统计、摘要、按行检索。"
        "相对路径（如 /great-gatsby-excerpt.txt）由本服务 public 提供。"
        "只对用户给出的那一个 URL/路径调用一次，不要探测其它路径；用户未给出路径时不要调用。"
    ),
)
async def fetch_text_from_url_tool(url: str) -> str:
    """按路径/URL 拉取纯文本；失败时返回错误串，交给模型自行说明限制。"""
    resolved_url = resolve_fetch_url(url)
    logging.info("fetch_text_from_url 开始 url=%s resolved_url=%s", url, resolved_url)
    try:
        async with httpx.AsyncClient(timeout=FETCH_TIMEOUT_SECONDS) as client:
            response = await client.get(resolved_url)
        # 非 2xx 不抛错，转成可读错误串交由模型向用户解释
        if response.status_code < 200 or response.status_code >= 300:
            failed = f"Fetch failed: HTTP {response.status_code} {response.reason_phrase}"
            logging.info(
                "fetch_text_from_url 完成 url=%s resolved_url=%s failed=%s",
                url,
                resolved_url,
                failed,
            )
            return failed
        text = response.text
        logging.info(
            "fetch_text_from_url 完成 url=%s resolved_url=%s text_length=%s",
            url,
            resolved_url,
            len(text),
        )
        return text
    except Exception as error:
        # 网络异常或超时同样转为错误串返回，避免中断 Agent 流程
        failed = f"Fetch failed: {error}"
        logging.info(
            "fetch_text_from_url 完成 url=%s resolved_url=%s failed=%s",
            url,
            resolved_url,
            failed,
        )
        return failed
