class PriorityQueue:
    def __init__(self):
        self.items = []
    def isEmpty(self):
        return len(self.items)==0
    def push(self,data,priority):
        index = 0
        while index<len(self.items) and self.items[index][1]<priority:
            index+=1
        self.items.insert(index,(data,priority))
    def pop(self):
        return self.items.pop(0)
    def size(self):
        return len(self.items)
p = PriorityQueue()
p.push("hello",1)
p.push("ashish",2)
p.push("my",3)
p.push("code",4)
while not p.isEmpty():
    print(p.pop()[0])