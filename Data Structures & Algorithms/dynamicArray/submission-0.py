class DynamicArray:
    
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self.size = 0
        self.arr = [None] * capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        n = self.arr[self.size - 1]
        self.arr[self.size - 1] = None
        self.size -= 1
        return n

    def resize(self) -> None:
        self.capacity = self.capacity * 2
        arr2 = self.arr
        self.arr = [None] * self.capacity
        for i in range(0, self.size):
            self.arr[i] = arr2[i]

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity