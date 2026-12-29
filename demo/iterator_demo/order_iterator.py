class OrderIterator:
    """按顺序逐条返回订单，遍历结束后抛出 StopIteration。"""

    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        user = self.data[self.index]
        self.index += 1
        return user
