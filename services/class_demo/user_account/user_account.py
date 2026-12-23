class UserAccount:

    def __init__(self,username,balance,enabled):
        if balance < 0:
            raise ValueError("初始余额不能小于 0")
        self.username = username
        self.__balance = balance
        self.enabled = enabled

    def get_balance(self):
        return self.__balance

    def deposit(self,amount):
        if not self._validate_amount_and_amount(amount):
            return False
        self.__balance += amount
        return True
    def withdraw(self,amount):
        if not self._validate_amount_and_amount(amount):
            return False
        if self.__balance < amount:
            return False
        self.__balance -= amount
        return True
    def _validate_amount_and_amount(self,amount):
        if not self.enabled:
            return False
        if amount <= 0:
            return False
        return True
