class Node:
    def __init__(self, value, next_node=None, prev=None):
        self.value = value
        self.next_node = next_node
        self.prev = prev

class Deque:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def isEmpty(self) -> bool:
        return self.length == 0        

    def append(self, value: int) -> None:
        new_node = Node(value)
        # Empty list
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next_node = new_node
            self.tail = new_node
        self.length += 1

    def appendleft(self, value: int) -> None:
        new_node = Node(value)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.head.prev = new_node
            new_node.next_node = self.head
            self.head = new_node
        self.length += 1

    def pop(self) -> int:
        if self.tail:
            value = self.tail.value
            # One element
            if self.head == self.tail:
                self.head = self.tail = None
            else:
                self.tail.prev.next_node = None
                self.tail = self.tail.prev
            self.length -= 1
            return value
        else:
            return -1

    def popleft(self) -> int:
        if self.head:
            value = self.head.value
            # One element
            if self.head == self.tail:
                self.head = self.tail = None
            else:
                self.head.next_node.prev = None        
                self.head = self.head.next_node
            self.length -= 1
            return value
        else:
            return -1
