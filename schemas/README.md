# schemas：Pydantic 数据模型

这里放接口用的 Pydantic 模型，负责描述请求和响应的数据结构，并做字段校验。

## 放什么

- 请求体模型，例如创建用户时的 `UserCreate`
- 查询参数模型，例如用户列表的分页、搜索、状态筛选
- 响应模型，例如返回给前端的 `UserRead`

## 不放什么

- 不写业务逻辑，例如查重、分页计算、权限判断
- 不写数据库表结构；表结构后续放到 `models/`
- 不直接处理 HTTP 路由

## 示例

```python
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    age: int = Field(ge=18)
```

接口收到请求后，先由这里的模型完成校验，再把合法数据交给 `services/`。
