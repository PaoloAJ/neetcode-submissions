class MinStack:
    def __init__(self):
        self.minimum = []
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minimum or val <= self.minimum[-1]:
            self.minimum.append(val)
        

    def pop(self) -> None:
        popVal = self.stack.pop()
        if popVal == self.minimum[-1]:
            self.minimum.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        for num in self.minimum:
            print(num)
        return self.minimum[-1]
        
