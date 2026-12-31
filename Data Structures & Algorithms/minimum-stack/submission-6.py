class MinStack:

    def __init__(self):
        self.minstack = []
        self.mins = self.minstack.copy()
        

    def push(self, val: int) -> None:
        self.minstack.append(val)
        if self.mins:
            self.mins.append(min(val, self.mins[-1]))
        else:
            self.mins.append(val)
        

    def pop(self) -> None:
        if self.minstack:
            item = self.minstack[-1]
            self.minstack.pop()
        
        if self.mins:
            item = self.mins[-1]
            self.mins.pop()
        

    def top(self) -> int:
        if self.minstack:
            return self.minstack[-1]

        

    def getMin(self) -> int:
        if self.mins:
            return self.mins[-1]
    