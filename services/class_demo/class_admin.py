from .class_user import User

class Admin(User):

    def __init__(self, name,age,email,role):
        super().__init__(name,age,email)
        self.role = role

    def login(self):
        super().login()
        print(f"管理员权限验证成功：{self.role}")

    def delete_user(self,user):
        print(f"{self.name} 删除用户：{user.name}")

