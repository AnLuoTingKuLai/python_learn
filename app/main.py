from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers.ai import router as ai_router
from app.routers.roles import router as roles_router
from app.routers.users import router as user_router
from core.response import success
from schemas.response import ApiResponse
from utils.file import get_project_path
from utils.logging import logging

app = FastAPI(title="后台系统接口", description="企业级用户管理系统 API", version="1.0.0")


@app.get("/", summary="测试接口是否正常", response_model=ApiResponse[None])
def check_api():
    return success(message="接口正常")


# AI
app.include_router(ai_router)
# 角色
app.include_router(roles_router)
# 用户
app.include_router(user_router)

# 文学分析示例文本等静态资源：GET /great-gatsby-excerpt.txt
# 必须挂在接口路由之后，避免盖住 /、/ai、/users
app.mount(
    "/",
    StaticFiles(directory=get_project_path("public")),
    name="public",
)

logging.info("FastAPI 应用已创建")
