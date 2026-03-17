class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev = prev
        self.item = item 
        self.next = next 

class Deque:
    def __init__(self):
        self.rear = None
        self.front = None
        self.count = 0
    def isEmpty(self):
        return self.front == None
    def insert_front(self,data):
        n = Node(None,data,self.front)
        if self.isEmpty():
            self.rear = n
        else:
            self.front.prev = n
        self.front = n
        self.count += 1
    def insert_rear(self,data):
        n = Node(self.rear,data,None)
        if self.isEmpty():
            self.front = n
        else:
            self.rear.next = n
        self.rear = n
        self.count += 1
    def delete_front(self):
        if self.isEmpty():
            raise IndexError("Queue is Empty")
        else:
            if self.front==self.rear:
                self.front = None
                self.rear = None
            else:
                self.front = self.front.next
                self.front.prev = None
            self.count -= 1
    def delete_rear(self):
        if self.isEmpty():
            raise IndexError("Queue is Empty")
        else:
            if self.front==self.rear:
                self.front = None
                self.rear = None
            else:
                self.rear = self.rear.prev
                self.rear.next = None
            self.count -= 1
    def get_front(self):
        if self.isEmpty():
            raise IndexError("Queue is Empty")
        else:
            return self.front.item
    def get_rear(self):
        if self.isEmpty():
            raise IndexError("Queue is Empty")
        else:
            return self.rear.item
    def size(self):
        return self.count
q1 = Deque()
q1.insert_front(10)
q1.insert_rear(20)
print(q1.size())
print(q1.get_front(),q1.get_rear())
q1.delete_front()
print(q1.size())
print(q1.get_front(),q1.get_rear())
       
