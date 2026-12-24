# 使用方式
# 在main.py
# from services.exception_demo.demo_error import init as exception_demo_error_init
# exception_demo_error_init()

# 自定义异常与日志
def init():
    """演示自定义异常、抛出校验错误和日志记录。"""
    import logging

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    class UserCreateError(Exception):
        """用户创建失败时抛出的业务异常。"""

        def __init__(self, message, code):
            super().__init__(message)
            self.code = code

    def create_user(user_name, age, emaill):
        """校验用户名、年龄和邮箱，通过后返回用户字典。"""
        if not user_name:
            raise UserCreateError("用户名不能为空。", 3)
        elif age <= 0:
            raise UserCreateError("年龄必须大于 0", 2)
        elif "@" not in emaill:
            raise UserCreateError("邮箱必须包含 @。", 1)
        return {
            "user_name": user_name,
            "age": age,
            "emaill": emaill,
        }

    try:
        user = create_user("Tom", -1, "tom@example.com")
        print(user)
    except UserCreateError as error:
        logging.exception("计算失败")
        logging.error("用户创建失败: %s, code=%s", error, error.code)
