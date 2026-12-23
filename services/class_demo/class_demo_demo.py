# 使用方式
# 在main.py
# from services.class_demo.class_demo_demo import init as class_demo_init
# class_demo_init()

# 用户 / 管理员 / VIP 用户
def init():
    from services.class_demo.user import User, Admin, VipUser

    user = User("Tom", 25, "tom@test.com")

    admin = Admin(
        "Jack",
        30,
        "jack@test.com",
        "超级管理员"
    )

    vip = VipUser(
        "Lucy",
        28,
        "lucy@test.com",
        "黄金会员"
    )

    user.login()

    admin.login()
    admin.delete_user(user)

    vip.login()
    vip.use_vip_service()

    print(user.get_profile())
    print(admin.get_profile())
    print(vip.get_profile())
