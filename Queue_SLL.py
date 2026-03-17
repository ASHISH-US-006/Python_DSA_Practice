class Node:
    def __init__(self,item=None,next=None):
        self.item = item
        self.next = next

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0
    def is_empty(self):
        return self.rear == None
    def enqueue(self,data):
        n = Node(data)
        if self.is_empty():
            self.front = n
        else:            
            self.rear.next = n
        self.rear = n
        self.count += 1
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Underflow!!")
        elif self.front == self.rear:
            self.front = None
            self.rear = None
            self.count -= 1
        else:
            self.front = self.front.next
            self.count-=1
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Underflow!!")
        else:
            return self.rear.item
    def get_front(self):
        if self.is_empty():
            raise IndexError("Underflow!!")
        else:
            return self.front.item
    def size(self):
        return self.count

q1 = Queue()
q1.enqueue(10)
q1.enqueue(20)
print(q1.size())
print(q1.get_front(),q1.get_rear())
q1.dequeue()
print(q1.size())
print(q1.get_front(),q1.get_rear())
       

