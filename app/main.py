from fastapi import FastAPI

from app.routers.roles import router as roles_router
from app.routers.users import router as user_router
from core.response import success
from schemas.response import ApiResponse

app = FastAPI(title="后台系统接口", description="企业级用户管理系统 API", version="1.0.0")


@app.get("/", summary="测试接口是否正常", response_model=ApiResponse[None])
def check_api():
    return success(message="接口正常")


# 角色
app.include_router(roles_router)
# 用户
app.include_router(user_router)
