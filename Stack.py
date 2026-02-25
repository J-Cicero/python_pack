class Stack:
    def __init__(self):
        self.__tab = []
    
    def push(self, v):
        self.__tab.append(v)
    
    def pop(self):
        val = self.__tab[-1]
        del self.__tab[-1]
        return val 
    
class CountStacking(Stack):
    def __init__(self):
        Stack.__init__ (self)
        self.__counter = 0 
    
    def get_counter(self):
        return self.__counter

    def pop(self):
        self.__counter =+ 
        self.Stack.pop(self)


stk = CountStacking()
for in range(100)
    stk.push(i)
    stk.pop()

print(stk.get_counter())
        
