# 使用方式
# 在main.py
# from services.class_demo.class_demo2_demo import init as class_demo2_init
# class_demo2_init()

# 用户账户
def init():
    from services.class_demo.user_account import UserAccount

    # 原始测试数据
    user = UserAccount("Tom", 1000, True)

    print(user.deposit(500))
    print(user.withdraw(200))
    print(user.get_balance())

    print(user.withdraw(2000))

    disabled_user = UserAccount("Jack", 1000, False)
    print(disabled_user.deposit(500))
