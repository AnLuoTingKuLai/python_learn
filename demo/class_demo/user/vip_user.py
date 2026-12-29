from .user import User


class VipUser(User):
    """VIP 用户：在普通用户基础上增加会员等级和 VIP 服务能力。"""

    def __init__(self, name, age, email, level):
        super().__init__(name, age, email)
        self.level = level

    def login(self):
        """先完成基础登录，再输出 VIP 身份。"""
        super().login()
        print(f"VIP 用户 {self.name} 登录成功")

    def use_vip_service(self):
        """输出当前 VIP 用户正在使用的会员服务。"""
        print(f"{self.name} 正在使用 VIP 服务，等级：{self.level}")
