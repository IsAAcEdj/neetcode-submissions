class MinStack:

    def __init__(self):
        self.minStack = []
        self.ordered = []

    def push(self, val: int) -> None:
        self.minStack.append(val)
        val = min(val, self.ordered[-1] if self.ordered else val)
        self.ordered.append(val)
        

    def pop(self) -> None:
        self.minStack.pop()
        
        self.ordered.pop()

        

    def top(self) -> int:
        return self.minStack[-1]

    def getMin(self) -> int:
        return self.ordered[-1]
