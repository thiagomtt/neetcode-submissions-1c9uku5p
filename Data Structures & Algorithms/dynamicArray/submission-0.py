class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.array = [None] * capacity

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        if self.array[i] == None:
            self.length += 1
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.length + 1 > self.capacity:
            self.resize()
        self.set(self.length, n)

    def popback(self) -> int:
        value = self.array[self.length-1]
        self.array[self.length-1] = None
        self.length -= 1
        return value

    def resize(self) -> None:
        new_array = [None] * self.capacity
        self.array += new_array
        self.capacity *= 2

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity
