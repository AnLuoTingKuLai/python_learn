# demo 案例目录

这里存放各个 Python 学习案例。每个案例的入口是 `demo*.py` 里的 `init()`，在项目根目录的 `main.py` 中导入并调用即可运行，例如：

```python
from demo.class_demo.demo_user import init as class_demo_user_init

class_demo_user_init()
```

## 目录说明

### `async_demo`：异步案例

- `demo.py`：并发请求用户、权限、订单和消息；用户失败则中断，其他服务失败时降级。
- `demo_task.py`：用 `asyncio.create_task` 创建任务，并发获取用户和订单。
- `demo_gather.py`：用 `asyncio.gather` 并发请求用户、权限和订单，并汇总结果。

### `class_demo`：面向对象（类）案例

- `demo_account.py`：封装案例，演示 `UserAccount` 的存款、取款、余额查询和停用账户。
- `demo_user.py`：继承与重写案例，演示普通用户、管理员和 VIP 用户的行为。
- `user/`：`User`、`Admin`、`VipUser` 三个用户类。

### `exception_demo`：异常处理案例

- `demo_error.py`：自定义业务异常，并用 `logging` 记录错误。
- `demo_validate.py`：参数校验，用多组测试数据验证 `ValueError` 和 `TypeError`。

### `file_demo`：文件读写案例

- `demo.py`：以 JSON 格式写入、追加和读取用户数据。
- `file/`：封装文件读取、写入和逐行输出的 `FileManager`。
- `users.json`：案例读写的数据文件。

### `iterator_demo`：迭代器案例

- `demo.py`：用 `for` 循环遍历自定义的 `OrderIterator` 订单迭代器。

### `requests_demo`：HTTP 请求案例

- `demo.py`：通过 `api` 模块用 GET 查询用户、用 POST 创建用户。
- `demo_error.py`：分别处理请求超时、连接失败、HTTP 错误和其他请求异常。

### `user_or_order`：模块拆分与导入案例

- `demo.py`：演示 `import` 和 `from ... import` 两种导入方式，查询用户和订单。
- `data/`：用户和订单的演示数据。
- `user/`：用户查询函数。
- `order/`：订单查询和金额统计函数。

### `wraps_demo`：装饰器案例

- `demo.py`：用 `timer` 装饰器统计函数耗时，并通过 `functools.wraps` 保留原函数的名称和文档。
