class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        # remove node
        # insert node head
        self._remove(node)
        self._insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # update
            node = self.cache[key]
            node.val = value
            # move to head
            self._remove(node)
            self._insert(node)
        else:
            if len(self.cache) >= self.cap:
                # remove lru
                last_node = self.tail.prev
                self._remove(last_node)
                del self.cache[last_node.key]
            # insert node head
            new_node = Node(key, value)
            self._insert(new_node)
            self.cache[key] = new_node

    def _remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node
    
    def _insert(self, node):
        next_node = self.head.next

        self.head.next = node
        node.prev = self.head
        node.next = next_node
        next_node.prev = node