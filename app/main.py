from fastapi import FastAPI

app = FastAPI(title="SaaS Backend API", description="企业级用户管理系统 API", version="1.0.0")


@app.get("/")
async def root(name: int):
    return {"code": 200, "message": "SaaS Backend is running"}
