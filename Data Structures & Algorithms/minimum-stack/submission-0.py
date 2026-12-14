class MinStack:

    def __init__(self):
        self.stack = list()
        self.min_items = list()
        self.popped = defaultdict(int)

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_items:
            self.min_items.append(val)
        else:
            cur_min = self.min_items.pop()
            self.min_items.append(max(cur_min, val))
            self.min_items.append(min(cur_min, val))

        

    def pop(self) -> None:
        if not self.stack:
            return None

        last_val = self.stack.pop()
        if self.min_items and self.min_items[-1] == last_val:
            self.min_items.pop()
        else:
            min_item = self.min_items.pop()
            self.min_items.pop() # should match top of stack
            self.min_items.append(min_item)
        

    def top(self) -> int:
        return self.stack[-1] if self.stack else None
        

    def getMin(self) -> int:
        return self.min_items[-1] if self.min_items else None
        
