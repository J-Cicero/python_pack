class QueueError(IndexError):
    pass

class Queue:
    def __init__(self):
        self.__tab = []

    def put(self, v):
        self.__tab.insert(0,v)
    
    def get(self):
        if( 0 < len(self.__tab)) : 
            elem = self.__tab[-1]
            del self.__tab[-1] 
            return elem 
        else : 
            raise QueueError 

class SuperQueue(Queue):
    def isempty(self):
        return len(self.__tab) == 0 

queue = Queue()
queue.put(1)
queue.put("jude")
queue.put("False")   
try:
    for i in range(4):
        queue.get() 
except :
    print("Queue Error")



