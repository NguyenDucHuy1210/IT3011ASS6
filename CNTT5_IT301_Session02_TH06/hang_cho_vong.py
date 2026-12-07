class KitchenQueue:
    def __init__(self, capacity):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._capacity = capacity
        self._data = [None] * capacity
        self._front = 0
        self._rear = 0
        self._size = 0

    def enqueue(self, code):
        if self.is_full():
            return False
        self._data[self._rear] = code
        self._rear = (self._rear + 1) % self._capacity
        self._size += 1
        return True

    def dequeue(self):
        if self._size == 0:
            return None
        code = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return code

    def peek(self):
        if self._size == 0:
            return None
        return self._data[self._front]

    def size(self):
        return self._size

    def is_full(self):
        return self._size == self._capacity

    def to_list(self):
        result = []
        for i in range(self._size):
            result.append(self._data[(self._front + i) % self._capacity])
        return result


def demo():
    queue = KitchenQueue(3)
    results = [queue.enqueue(code) for code in ["GF1", "GF2", "GF3", "GF4"]]
    print("Thêm 4 đơn:", results)
    first = queue.dequeue()
    print("Nấu:", first, "| đầu hàng:", queue.peek(), "| hàng:", queue.to_list())
    added = queue.enqueue("GF5")
    print("Thêm GF5:", added, "| hàng:", queue.to_list(), "| đầy:", queue.is_full())
    cooked = [queue.dequeue(), queue.dequeue(), queue.dequeue(), queue.dequeue()]
    print("Nấu hết:", cooked, "| còn:", queue.size())

    large = KitchenQueue(200000)
    for i in range(200000):
        large.enqueue("GF" + str(i))
    cooked_count = 0
    for i in range(199960):
        if large.dequeue() is not None:
            cooked_count += 1
    print("200.000 đơn, đã nấu:", cooked_count, "| đang chờ:", large.size(), "| đầu hàng:", large.peek())


if __name__ == "__main__":
    demo()
