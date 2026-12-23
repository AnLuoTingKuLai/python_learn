class User:

    def __init__(self,name,age,email):
        self.name = name
        self.age = age
        self.email = email


    def login(self):
        print(f"{self.name} 登录成功")

    def logout(self):
         print(f"{self.name} 退出登录")

    def get_profile(self):
        return {
            "name": self.name,
            "age": self.age,
            "email": self.email
        }

