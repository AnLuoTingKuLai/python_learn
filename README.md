# python_learn

Python 学习项目，同时包含 FastAPI 后端练习。学习案例放在 `demo/`，FastAPI 应用入口在 `app/main.py`。

## 环境准备

需要 Python 3.14。在项目根目录创建并激活虚拟环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
```

安装依赖：

```bash
pip install -r requirements.txt
```

如果是第一次安装 FastAPI，也可以执行：

```bash
pip install "fastapi[standard]"
```

## 更新 requirements.txt

安装、升级或卸载依赖后，需要把当前虚拟环境里的包版本写回 `requirements.txt`。先确认终端已激活 `.venv`，并且当前目录是项目根目录，然后执行：

```bash
pip freeze > requirements.txt
```

注意：

- `>` 会覆盖整个文件，不是增量追加。
- 不要写成 `pip freeze >> requirements.txt`，否则旧内容还在，文件会重复。
- `pip freeze` 列出的是当前环境里所有已安装的包，包括 FastAPI 自动带上的依赖，例如 `starlette`、`pydantic`、`uvicorn`。
- 更新后可以用下面命令确认文件内容：

```bash
cat requirements.txt
```

别人拿到项目后，执行 `pip install -r requirements.txt`，就会按同样版本安装这些包。

## 运行 FastAPI

先回到项目根目录，并确认已激活 `.venv`。不要在 `app/` 目录里启动。

推荐命令：

```bash
fastapi dev -e app.main:app
```

开发模式会监听代码变更并自动重启。启动成功后：

- 服务地址：http://127.0.0.1:8000
- 交互文档：http://127.0.0.1:8000/docs
- ReDoc 文档：http://127.0.0.1:8000/redoc

也可以用 uvicorn 启动：

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

停止服务：在运行服务的终端按 `Ctrl + C`。

注意：

- 根目录现在有空的 `main.py`，直接执行 `fastapi dev` 会先找到它，然后报找不到 FastAPI 应用。
- `fastapi dev` 后面如果跟路径，要写文件路径，例如 `fastapi dev app/main.py`；导入字符串必须加 `-e`，写成 `fastapi dev -e app.main:app`。
- 当前 `app/main.py` 使用 `from app.routers.users ...`，必须从项目根目录启动，才能正确导入 `app` 包。

## 当前接口

应用标题是 `后台系统接口`。当前已注册：

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| `GET` | `/users/` | 用户列表，当前先返回空数组 |

示例：

```text
GET http://127.0.0.1:8000/users/
```

## 目录说明

| 目录 | 说明 |
| --- | --- |
| `app/` | FastAPI 应用核心，当前入口是 `app/main.py` |
| `schemas/` | Pydantic 请求和响应模型 |
| `services/` | 业务逻辑层 |
| `models/` | 数据库模型，后续接入数据库时使用 |
| `core/` | 配置和公共基础设施 |
| `api/` | HTTP 客户端，给学习案例请求外部接口 |
| `demo/` | Python 学习案例 |
| `utils/` | 日志、计时等通用工具 |

更细的分层约定见 `.agents/rules/structure.md`。

## 运行学习案例

根目录 `main.py` 可用于调用 `demo/` 中的案例，例如：

```python
from demo.class_demo.demo_user import init as class_demo_user_init

class_demo_user_init()
```

然后执行：

```bash
python main.py
```

各案例说明见 `demo/README.md`。
