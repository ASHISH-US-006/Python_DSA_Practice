class stack:
    
    def __init__(self):
        self.items = []
        
    def isEmpty(self):
        print( len(self.items)==0)
    
    def push(self,data):
        self.items.append(data)
        print(f"Element {data} inserted in stack")
        
    def pop(self):
        if not self.isEmpty():
            print( f"{self.items.pop()} has been removed from stack !")
        else:
            raise IndexError("Stack underflow !!")
        
    def peek(self):
        if not self.isEmpty():
            print( f"Top most element is {self.items[-1]}!!")
        else:
            raise IndexError("Stack underflow !!")
        
    def size(self):
       print( len(self.items))
s1 = stack()
s1.isEmpty()
s1.push(10)
s1.push(20)
s1.push(30)
s1.size()
s1.peek()
s1.pop()
s1.size()
s1.isEmpty()
