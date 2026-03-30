class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        minimum_val = val if len(self.min_stack) == 0 or val < self.min_stack[-1] else self.min_stack[-1]

        self.min_stack.append(minimum_val)
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop(-1)
        self.min_stack.pop(-1)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return 0 or self.min_stack[-1]
