class MinStack:

    def __init__(self):
        self.min_val = float('inf')
        self.stack = []
        self.min_val_list=[]

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val<=self.min_val:
            self.min_val = val  
            self.min_val_list.append(val)     

    def pop(self) -> None:
        pop_val=self.stack.pop()
        if self.min_val==pop_val:
            self.min_val_list.pop()
            if self.min_val_list:
                self.min_val=self.min_val_list[-1]
            else:
                self.min_val = float('inf')
        
    def top(self) -> int:
            return self.stack[-1]      

    def getMin(self) -> int:
        return self.min_val
        
