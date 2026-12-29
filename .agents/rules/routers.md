---
description: "FastAPI 路由层 app/routers 格式规范"
globs: app/**/*.py
alwaysApply: false
---

# 路由层规范

## 职责

- `app/main.py` 只创建唯一的 `FastAPI()` 应用，并挂载各模块路由。
- `app/routers/` 按业务模块拆分路由文件，只负责登记路径、接收参数、返回响应。
- 业务逻辑放到 `services/`，请求和响应结构放到 `schemas/`。
- 根目录 `api/` 是 HTTP 客户端，不要把 FastAPI 路由写进去。
- 这一层目录名使用 `routers`，不用 `api`、`router`。

## 目录与命名

```text
app/
├── main.py
└── routers/
    ├── __init__.py
    ├── users.py
    ├── roles.py
    └── departments.py
```

- 一个业务模块一个文件，文件名用复数业务名：`users.py`、`roles.py`、`departments.py`。
- 每个路由文件导出名为 `router` 的 `APIRouter` 实例。
- `app/routers/` 需要保留 `__init__.py`，保证可以作为包导入。

## 路由文件写法

```python
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["用户信息"])


@router.get("")
async def get_user_list():
    return {"message": "查询用户"}


@router.post("")
async def create_user():
    return {"message": "创建用户"}


@router.put("/{user_id}")
async def update_user(user_id: int):
    return {"message": "更新用户"}


@router.delete("/{user_id}")
async def delete_user(user_id: int):
    return {"message": "删除用户"}
```

约定：

- 路由文件里创建 `APIRouter`，不要再写 `FastAPI()`。
- `prefix` 必须以 `/` 开头，例如 `prefix="/users"`，不能写成 `prefix="users"`。
- `tags` 用于 `/docs` 分组，使用能看懂的中文名称，例如 `["用户信息"]`。
- 列表、创建这类集合接口使用 `@router.get("")`、`@router.post("")`。
- 针对单个资源的接口把 ID 写进路径，例如 `@router.put("/{user_id}")`。
- 路径里出现 `{user_id}` 时，函数参数必须声明同名参数，例如 `user_id: int`。
- 路由函数使用 `async def`。
- 函数名表达动作和资源，例如 `create_user`、`update_user`、`delete_user`。

## 在 main.py 中挂载

```python
from fastapi import FastAPI

from app.routers.roles import router as roles_router
from app.routers.users import router as user_router

app = FastAPI(title="后台系统接口")

app.include_router(roles_router)
app.include_router(user_router)
```

约定：

- 整个项目只创建一个 `FastAPI()`，放在 `app/main.py`。
- `include_router()` 一次只挂一个路由，多个模块就写多次。
- 不要写成 `app.include_router(user_router, roles_router)`。
- 导入路由时使用别名，例如 `router as user_router`，避免多个 `router` 重名。
- 导入按模块名字母序排列：`departments`、`roles`、`users`。

## 不放什么

- 不在路由文件里写复杂业务、查重、分页计算。
- 不在路由文件里定义数据库模型。
- 不在每个模块文件里重复创建 FastAPI 应用。
