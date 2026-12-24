"""
用户账户：维护用户名、余额和启用状态，提供查询、存款、取款。
余额使用私有属性保存，外部通过 get_balance() 读取。
"""


class UserAccount:
    """用户账户。"""

    def __init__(self, username, balance, enabled):
        # 初始余额不允许为负数，避免账户一创建就处于非法状态
        if balance < 0:
            raise ValueError("初始余额不能小于 0")
        self.username = username
        # 私有余额，外部不能直接改 self.__balance
        self.__balance = balance
        # 账户停用后，存款和取款都会失败
        self.enabled = enabled

    def get_balance(self):
        """返回当前余额。"""
        return self.__balance

    def deposit(self, amount):
        """
        存款。
        账户停用或金额不合法时返回 False，成功时增加余额并返回 True。
        """
        if not self._validate_amount_and_amount(amount):
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        """
        取款。
        账户停用、金额不合法或余额不足时返回 False，成功时扣减余额并返回 True。
        """
        if not self._validate_amount_and_amount(amount):
            return False
        # 余额不足时不扣款，避免出现负余额
        if self.__balance < amount:
            return False
        self.__balance -= amount
        return True

    def _validate_amount_and_amount(self, amount):
        """校验账户是否启用，以及金额是否为正数。"""
        if not self.enabled:
            return False
        if amount <= 0:
            return False
        return True
