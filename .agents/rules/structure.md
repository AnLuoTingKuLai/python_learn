---
description: "Python 项目目录规范与分层职责"
globs: **/*
alwaysApply: true
---

# 目录规范

## 总原则

- 新代码按目录职责放置，不把路由、校验、业务、数据模型写进同一个文件。
- 代码与文档冲突时，以当前实际代码和目录为准。
- 学习案例与 FastAPI 应用代码分开，不互相混放。
- 不为“看起来更完整”新增未使用的空模块；目录可以先只有说明文件。

## 当前目录

```text
python/
├── main.py                 # 学习阶段入口，可按需调用 demo
├── app/                    # FastAPI 应用核心
│   ├── main.py             # 创建应用、挂载路由
│   └── routers/            # 按模块拆分的接口路由
├── schemas/                # Pydantic 请求 / 响应模型
├── services/               # 业务逻辑层
├── models/                 # 数据库模型，后续接入数据库时使用
├── core/                   # 配置和公共基础设施
├── api/                    # HTTP 客户端，供学习案例请求外部接口
├── demo/                   # Python 学习案例
├── utils/                  # 通用小工具，如日志、计时
├── log/                    # 运行日志文件，后续写入
├── requirements.txt
└── pyproject.toml
```

## 分层职责

| 目录 | 职责 | 不放什么 |
| --- | --- | --- |
| `app/` | 创建 FastAPI 应用、挂载路由、挂载中间件 | 复杂业务、数据库表结构、大段字段校验 |
| `app/routers/` | 按模块登记接口路由，接收请求并返回响应 | 业务规则、数据库表结构、再次创建 `FastAPI()` |
| `schemas/` | 请求和响应数据结构，以及 Pydantic 字段校验 | 业务规则、路由、数据库表结构 |
| `services/` | 业务逻辑，如创建用户、筛选、分页、查重 | 路由定义、Pydantic 模型、表结构 |
| `models/` | 数据库模型，描述数据如何存储 | 接口入参出参模型 |
| `core/` | 配置、公共依赖、统一异常等基础设施 | 具体业务、接口路由 |
| `api/` | 现有 HTTP 客户端封装，给 `demo/` 发请求 | FastAPI 路由 |
| `demo/` | Python 学习案例 | FastAPI 业务代码 |
| `utils/` | 与业务无关的小工具 | 应用配置、依赖注入、业务规则 |

## 调用关系

FastAPI 请求按下面顺序流转：

```text
app/main.py 接收请求
  -> app/routers/ 匹配路由
  -> schemas/ 校验参数
  -> services/ 处理业务
  -> models/ 访问数据库（后续使用）
  -> app/routers/ 返回响应

core/ 为以上各层提供配置和公共组件
```

## 放置规则

- FastAPI 应用入口是 `app/main.py`，只创建应用并 `include_router()`。
- 具体接口路由写在 `app/routers/`，一个模块一个文件；详细格式见 `routers.md`。
- 请求体、查询参数、响应结构写在 `schemas/`，例如 `UserCreate`、`UserRead`。
- 业务处理写在 `services/`，路由函数只负责收参、调服务、回响应。
- 数据库表结构后续写在 `models/`；未接库前，临时数据可先放在 `services/`。
- 配置、`Depends()` 公共依赖、统一异常写在 `core/`。
- 日志、计时这类通用工具继续放在 `utils/`；业务代码和 `demo/` 都通过 `from utils.logging import logging` 使用日志。
- 学习案例继续放在 `demo/`，不要写回 `services/`。
- 现有 `api/` 是 HTTP 客户端，不要把 FastAPI 路由写进这个目录。

## 易混目录

- `schemas/` 管接口怎么传、怎么校验；`models/` 管数据库怎么存。
- `core/` 管应用基础设施；`utils/` 管通用小工具。两者可以并存。
- `app/` 是 FastAPI 应用；`api/` 是请求外部接口的客户端。
- `services/` 是业务逻辑层；旧的学习案例目录已经改名为 `demo/`。

## 新增文件

- 按业务拆分文件，例如 `app/routers/users.py`、`schemas/user.py`、`services/user_service.py`。
- 文件名、目录名使用 `snake_case`。
- 新增目录时，先确认它属于上表中的哪一层，再放代码。
- 不把密钥、密码写进代码；环境变量放 `.env`。
