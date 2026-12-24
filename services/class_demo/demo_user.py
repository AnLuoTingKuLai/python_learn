# 使用方式
# 在main.py
# from services.class_demo.demo_user import init as class_demo_user_init
# class_demo_user_init()

# 用户 / 管理员 / VIP 用户
def init():
    """演示普通用户、管理员和 VIP 用户的创建与行为。"""
    # 演示入口内再导入，避免未调用 init 时提前加载用户类
    from services.class_demo.user import Admin, User, VipUser

    # 普通用户：只有基础登录和资料能力
    user = User("Tom", 25, "tom@test.com")

    # 管理员：在普通用户基础上增加角色，以及删除用户能力
    admin = Admin(
        "Jack",
        30,
        "jack@test.com",
        "超级管理员",
    )

    # VIP 用户：在普通用户基础上增加会员等级，以及 VIP 服务能力
    vip = VipUser(
        "Lucy",
        28,
        "lucy@test.com",
        "黄金会员",
    )

    # 普通用户登录，只输出基础登录成功信息
    user.login()

    # 管理员登录会先走父类登录，再输出权限验证
    admin.login()
    # 管理员删除上面创建的普通用户
    admin.delete_user(user)

    # VIP 登录会先走父类登录，再输出 VIP 身份
    vip.login()
    # 调用 VIP 专属服务，并带上会员等级
    vip.use_vip_service()

    # 打印三类用户的基础资料，确认继承后仍能复用 get_profile()
    print(user.get_profile())
    print(admin.get_profile())
    print(vip.get_profile())
