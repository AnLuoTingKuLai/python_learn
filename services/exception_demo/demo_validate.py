# 使用方式
# 在main.py
# from services.exception_demo.demo_validate import init as exception_demo_validate_init
# exception_demo_validate_init()

# 用户创建校验与测试数据
def init():
    """用多组测试数据校验用户创建规则。"""

    # 1. username 不能为空，否则抛出 ValueError。
    # 2. age 必须是整数，否则抛出 TypeError。
    # 3. age 必须大于等于 18，否则抛出 ValueError。
    # 4. email 必须包含 @，否则抛出 ValueError。
    def create_user(username, age, email):
        """按题目规则校验用户创建参数。"""
        if not username.strip():
            raise ValueError("username 不能为空")
        if isinstance(age, bool) or not isinstance(age, int):
            raise TypeError("age 必须是整数")
        if age < 18:
            raise ValueError("age 必须大于等于 18")
        if "@" not in email:
            raise ValueError("email 必须包含 @")
        return {
            "username": username,
            "age": age,
            "email": email,
        }

    # 测试数据：覆盖成功、空用户名、年龄类型、未成年、邮箱格式
    TEST_CASE_LIST = [
        {"username": "Tom", "age": 25, "email": "tom@test.com", "expected": "成功"},
        {"username": "", "age": 25, "email": "tom@test.com", "expected": "ValueError"},
        {"username": "Jack", "age": "25", "email": "jack@test.com", "expected": "TypeError"},
        {"username": "Lucy", "age": 16, "email": "lucy@test.com", "expected": "ValueError"},
        {"username": "Mike", "age": 25, "email": "mike.com", "expected": "ValueError"},
    ]

    for index, test_case in enumerate(TEST_CASE_LIST, start=1):
        try:
            user = create_user(
                test_case["username"],
                test_case["age"],
                test_case["email"],
            )
            actual = "成功"
            print(f"测试{index}: {actual}", user)
        except (TypeError, ValueError) as error:
            actual = type(error).__name__
            print(f"测试{index}: {actual}: {error}")

        if actual == test_case["expected"]:
            print(f"测试{index} 符合预期: {test_case['expected']}")
        else:
            print(f"测试{index} 不符合预期: 预期 {test_case['expected']}，实际 {actual}")
