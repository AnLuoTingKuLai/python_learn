---
description: "Python 格式与代码规范"
globs: **/*.py
alwaysApply: false
---

# Python 格式与代码规范

## 总原则

- 以 [PEP 8](https://peps.python.org/pep-0008/) 为基础，结合本仓库现有写法。
- 新代码按本规范写；不为格式问题大面积改动无关旧代码。
- 同一文件内保持风格一致，不混用两套命名或引号习惯。
- 注释使用简体中文；API 名、类型名、专有名词保持原文。

## 缩进与换行

- 使用 4 个空格缩进，不用 Tab。
- 单行建议不超过 100 个字符；超长时优先拆参数、拆条件，不把多条语句写在一行。
- 函数参数达到 2 个及以上时，每个参数单独占一行，最后一个参数后面保留逗号。保存时 Ruff 会按末尾逗号保持分行，不要收成一行。
- 只有 1 个参数时可以写在同一行，例如 `async def get_user(user_id: int):`。
- 文件末尾保留一个空行。
- 顶层函数、类之间空 2 行。
- 类内方法之间空 1 行。
- 函数内部按逻辑分段，段与段之间空 1 行；不要连续多个空行。

```python
# 2 个及以上参数：分行，并保留末尾逗号
async def create_user(
    keyword: str,
    user_name: str,
    user_age: int,
    user_department_id: int,
):
    return success(message="创建成功")


# 不要写成一行，也不要省略最后一个参数后的逗号
async def create_user(keyword: str, user_name: str, user_age: int, user_department_id: int):
    return success(message="创建成功")
```

## 符号与空格

- 语句结尾不加分号。
- 逗号、冒号后面加空格：`func(a, b)`、`{"name": "Tom"}`。
- 赋值、比较、算术运算符两侧加空格：`age = 18`、`age >= 18`。
- 函数默认值的 `=` 两侧不加空格：`def init(name="Tom"):`。
- 切片冒号两侧不加空格：`items[1:3]`。
- 括号内侧不加空格：`print(user)`，不写 `print( user )`。

## 字符串

- 默认使用双引号。
- 字符串内部本身有双引号时，再改用单引号。
- 需要拼接变量时优先用 f-string：`f"用户 {user_name} 不存在"`。
- 日志占位继续用 `%s`：`logging.info("文件读取成功: %s", file_content)`。

## 命名

- 模块、函数、变量、方法、参数使用 `snake_case`：`user_name`、`get_file_path`。
- 类名使用 `PascalCase`：`UserAccount`、`FileManager`。
- 常量使用 `SCREAMING_SNAKE_CASE`：`TEST_CASE_LIST`。
- 私有属性、内部方法以单下划线开头：`_get_file_path`；需要避免子类覆盖时再用双下划线。
- 文件名、目录名使用 `snake_case`：`user_account.py`、`file_demo/`。
- 命名表达业务含义，避免含糊单单词，如 `data` 应写成 `user_data`；`i`、`e` 这类循环或异常短名除外。
- 布尔值用 `is_`、`has_` 开头：`is_strip`。已有 `isStrip` 不强制立刻改名。

### 配置常量

模块内不会重新赋值的配置数据，使用全大写下划线：

- 选项列表、测试用例列表
- 允许值白名单
- 映射表

```python
TEST_CASE_LIST = [
    {"username": "Tom", "age": 25, "expected": "成功"},
]

ALLOW_READ_MODE_LIST = ("read", "readline", "readlines")
```

不适用全大写：

- 普通变量、运行时状态
- 从其他模块导入的名字，保持其原导出命名

## 导入

- 导入放在文件顶部；演示入口 `init()` 内为避免提前加载，允许函数内导入。
- 分组顺序：标准库 → 第三方库 → 本项目模块。组与组之间空 1 行。
- 同组内按模块名字母序排列。
- 使用绝对导入：`from demo.class_demo.user import User`。
- 包内相对导入仅用于同一包内部：`from .user import User`。
- 禁止 `from module import *`。
- 立即删除未使用的导入。

```python
from pathlib import Path

from demo.file_demo.file.file_wr import FileManager
from utils.logging import logging
```

## 函数与类

- 函数只做一件事；超过一屏且能拆出独立步骤时再拆函数。
- 公共函数、类、方法补充简短 docstring，说明做什么、关键参数和返回值。
- 默认参数只用不可变值：`None`、数字、字符串、元组。禁止 `def f(items=[]):`。
- 需要“没传就用默认路径”时，参数默认 `None`，函数内再回退，不写 `file_path=self.__file_path`。
- 类型标注不是当前学习阶段的强制要求；一旦开始标注，同一文件内保持一致。

## 条件与循环

- 优先写清晰的 `if / elif / else`，不写嵌套三元表达式。
- 单层三元仅用于简单赋值：`name = user_name if user_name else "匿名"`。
- 遍历列表需要下标时用 `enumerate()`，不手写累加计数器。
- 比较 `None` 用 `is None` / `is not None`，不用 `== None`。

## 文件、异常与日志

- 文件操作使用 `with open(...)`，并显式传入 `encoding="utf-8"`。
- 路径用 `pathlib.Path`，不拼接字符串路径。
- 只捕获预期异常，如 `FileNotFoundError`、`ValueError`；不要裸 `except:`。
- 业务代码统一 `from utils.logging import logging`，不要写 `import logging`。
- 只有 `utils/logging.py` 负责 `import logging` 和 `logging.basicConfig()`；其他文件不要再初始化日志。
- 业务失败记 `logging.error()` 或 `logging.exception()`；正常流程记 `logging.info()`。
- `logging.exception()` 只写在 `except` 中。

## 禁止事项

- 不用可变对象做默认参数。
- 不在循环里反复拼接大量字符串，优先 `join()`。
- 不把业务数据挂到内置模块或随意修改全局状态。
- 不为“看起来更高级”引入与当前练习无关的框架、类型工具或格式化配置。
