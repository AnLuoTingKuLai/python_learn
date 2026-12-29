"""读取 AI 相关环境变量，供模型创建、静态资源地址和端口回退使用。"""

import os
from pathlib import Path

from dotenv import load_dotenv

# 项目根目录下的 .env；真实密钥只放这里，不写进代码
ENV_FILE_PATH = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(ENV_FILE_PATH)

# FastAPI 本地默认端口，PUBLIC_BASE_URL 未配置时用来拼静态资源地址
DEFAULT_HTTP_PORT = "8000"


def read_env(name, default=""):
    """读取环境变量并去掉首尾空白；未设置时返回 default。"""
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip()


def get_default_model_name():
    """create_llm 未传模型名时使用的映射名。"""
    return read_env("DEFAULT_MODEL", "deepseek-flash")


def get_ollama_api_key():
    """Ollama 本地密钥；本地服务通常不校验，允许为空。"""
    return read_env("OLLAMA_API_KEY")


def get_ollama_model():
    """本地 Ollama 模型 ID。"""
    return read_env("OLLAMA_MODEL", "deepseek-r1:8b")


def get_ollama_base_url():
    """Ollama 服务地址，去掉末尾斜杠，避免和接口路径拼出双斜杠。"""
    return read_env("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")


def get_deepseek_api_key():
    """DeepSeek 云端密钥。"""
    return read_env("DEEPSEEK_API_KEY")


def get_deepseek_model():
    """DeepSeek 云端模型 ID。"""
    return read_env("DEEPSEEK_MODEL", "deepseek-flash")


def get_gemini_api_key():
    """Google Gemini 密钥，不与 DeepSeek、Ollama 共用变量。"""
    return read_env("GEMINI_API_KEY")


def get_gemini_model():
    """Google Gemini 模型 ID。"""
    return read_env("GEMINI_MODEL", "gemini-3-flash-preview")


def get_http_port():
    """当前服务端口；未配置 PORT 时回退 FastAPI 默认 8000。"""
    return read_env("PORT", DEFAULT_HTTP_PORT)


def get_public_base_url():
    """文学分析相对路径的拉取基址；未配置时指向本机当前端口。"""
    public_base_url = read_env("PUBLIC_BASE_URL")
    if public_base_url:
        return public_base_url.rstrip("/")
    return f"http://127.0.0.1:{get_http_port()}"
