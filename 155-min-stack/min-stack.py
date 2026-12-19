class MinStack:

    def __init__(self):
        self.items = []

    def push(self, value: int) -> None:
        items = self.items

        if len(items) == 0:
            self.items.append([value, value])
        else:
            mini = min(items[-1][1] , value)
            self.items.append([value, mini])

        
    def pop(self) -> None:
        self.items.pop()

    def top(self) -> int:
        return self.items[-1][0]

    def getMin(self) -> int:
        return self.items[-1][1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()