class MinStack:

    def __init__(self):
        self.minstack = []
        

    def push(self, val: int) -> None:
        self.minstack.append(val)
        

    def pop(self) -> None:
        if self.minstack:
            item = self.minstack[-1]
            self.minstack.pop()
        

    def top(self) -> int:
        if self.minstack:
            return self.minstack[-1]

        

    def getMin(self) -> int:
        if self.minstack:
            return min(self.minstack)
    
        
