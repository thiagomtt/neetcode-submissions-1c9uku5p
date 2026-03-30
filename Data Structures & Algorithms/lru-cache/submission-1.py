class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head        


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert_head(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # update and move to head
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self._insert_head(node)
        else:
            if len(self.cache) >= self.cap:
                self._remove_tail()
            node = Node(key, value)
            self.cache[key] = node
            self._insert_head(node)


    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _remove_tail(self):
        if self.tail.prev == self.head:
            return
        lru_node = self.tail.prev
        self._remove(lru_node)
        del self.cache[lru_node.key]

    def _insert_head(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
