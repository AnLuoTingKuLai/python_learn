from .class_user import User

class VipUser(User):

    def __init__(self, name,age,email,level):
        super().__init__(name,age,email)
        self.level = level

    def login(self):
        super().login()
        print(f"VIP 用户 {self.name} 登录成功")

    def use_vip_service(self):
        print(f"{self.name} 正在使用 VIP 服务，等级：{self.level}")


