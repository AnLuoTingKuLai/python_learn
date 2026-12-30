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

## AI 环境变量

复制 `.env.example` 为 `.env`，填入本机密钥。`.env` 已被 gitignore，不要提交。

| 变量 | 说明 |
| --- | --- |
| `DEFAULT_MODEL` | 未指定模型名时的默认映射名，例如 `ollama` |
| `OLLAMA_BASE_URL` / `OLLAMA_MODEL` | 本地 Ollama，翻译固定走这里 |
| `DEEPSEEK_API_KEY` / `DEEPSEEK_MODEL` | DeepSeek 云端，订单和文学分析失败时回退 |
| `GEMINI_API_KEY` / `GEMINI_MODEL` | Google Gemini，订单和文学分析主模型 |
| `PORT` | HTTP 端口，默认 `8000` |
| `PUBLIC_BASE_URL` | 相对路径拉文本基址；默认 `http://127.0.0.1:$PORT` |

翻译需要本机 Ollama 已启动并拉取 `deepseek-r1:8b`。查订单和文学分析需要 Gemini、DeepSeek 密钥。

## 当前接口

应用标题是 `后台系统接口`。当前已注册：

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| `GET` | `/` | 测试接口是否正常 |
| `GET` | `/users/` | 用户列表 |
| `POST` | `/ai/translate` | 初译 + 长文润色，固定本地 Ollama |
| `POST` | `/ai/query_order` | 按订单号查询状态，缺单号时追问 |
| `POST` | `/ai/literary_analysis` | 拉取 URL/路径文本并做文学/文档分析 |
| `GET` | `/great-gatsby-excerpt.txt` | 文学分析示例文本 |

示例：

```text
GET http://127.0.0.1:8000/users/
POST http://127.0.0.1:8000/ai/translate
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
| `log/` | 运行日志文件，后续写入 |
| `public/` | 文学分析示例文本等静态资源 |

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
