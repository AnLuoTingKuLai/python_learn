"""AI 接口：翻译、查询订单、文学分析。本层只收参、调服务、回统一信封。"""

from fastapi import APIRouter

from core.response import fail, success
from schemas.ai import (
    AiAgentResult,
    AiLiteraryAnalysisRequest,
    AiQueryOrderRequest,
    AiTranslateRequest,
    AiTranslateResult,
)
from schemas.response import ApiResponse
from services.ai_literary import literary_analysis as literary_analysis_service
from services.ai_query_order import query_order as query_order_service
from services.ai_translate import translate_text as translate_text_service
from utils.logging import logging

router = APIRouter(prefix="/ai", tags=["AI 能力"])


@router.post("/translate", summary="翻译", response_model=ApiResponse[AiTranslateResult])
async def translate(payload: AiTranslateRequest):
    """初译；原文超过长度阈值时再润色，返回两份正文。"""
    try:
        result = await translate_text_service(
            payload.language,
            payload.text,
        )
        return success(data=result, message="翻译成功")
    except Exception:
        logging.exception("翻译失败")
        return fail(code=500, message="翻译失败")


@router.post(
    "/query_order",
    summary="查询订单",
    response_model=ApiResponse[AiAgentResult],
    response_model_exclude_none=True,
)
async def query_order(payload: AiQueryOrderRequest):
    """按问题中的订单号查询状态，缺订单号时返回追问。"""
    try:
        result = await query_order_service(payload.content)
        return success(data=result, message="查询成功")
    except Exception:
        logging.exception("查询订单失败")
        return fail(code=500, message="查询订单失败")


@router.post(
    "/literary_analysis",
    summary="文学分析",
    response_model=ApiResponse[AiAgentResult],
    response_model_exclude_none=True,
)
async def literary_analysis(payload: AiLiteraryAnalysisRequest):
    """按问题中的 URL 或相对路径拉取纯文本，完成统计与摘要。"""
    try:
        result = await literary_analysis_service(payload.content)
        return success(data=result, message="分析成功")
    except Exception:
        logging.exception("文学分析失败")
        return fail(code=500, message="文学分析失败")
