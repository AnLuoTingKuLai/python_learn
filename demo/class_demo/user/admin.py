from .user import User


class Admin(User):
    """管理员：在普通用户基础上增加角色和删除用户能力。"""

    def __init__(self, name, age, email, role):
        super().__init__(name, age, email)
        self.role = role

    def login(self):
        """先完成基础登录，再输出管理员权限验证结果。"""
        super().login()
        print(f"管理员权限验证成功：{self.role}")

    def delete_user(self, user):
        """输出管理员删除指定用户的结果。"""
        print(f"{self.name} 删除用户：{user.name}")
