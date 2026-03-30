class Node:
    def __init__(self, val, next=None,prev=None):
        self.val: int = val
        self.next = next
        self.prev = prev

class MyStack:

    def __init__(self):
        self.head = Node(-1)
        self.tail = self.head

    def push(self, x: int) -> None:
        new_node = Node(x, prev=self.tail)
        self.tail.next = new_node
        self.tail = new_node        

    def pop(self) -> int:
        self.tail.prev.next = None
        value = self.tail.val
        self.tail = self.tail.prev
        return value

    def top(self) -> int:
        return self.tail.val

    def empty(self) -> bool:
        return self.head == self.tail

