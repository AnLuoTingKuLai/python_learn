class User:
    """普通用户：保存基础资料，并提供登录、退出和资料查询。"""

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def login(self):
        """输出普通用户登录成功信息。"""
        print(f"{self.name} 登录成功")

    def logout(self):
        """输出普通用户退出登录信息。"""
        print(f"{self.name} 退出登录")

    def get_profile(self):
        """返回用户基础资料。"""
        return {
            "name": self.name,
            "age": self.age,
            "email": self.email,
        }
