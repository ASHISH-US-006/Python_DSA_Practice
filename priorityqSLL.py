class Node:
    def __init__(self, item=None, priority=None, next=None):
        self.item = item
        self.priority = priority
        self.next = next

class priorityQSLL:
    def __init__(self):
        self.start = None
        self.count = 0

    def isEmpty(self):
        return self.start is None

    def push(self, data, priority):
        n = Node(data, priority)
        if self.start is None or priority < self.start.priority:
            n.next = self.start
            self.start = n
        else:
            temp = self.start
            while temp.next and temp.next.priority <= priority:
                temp = temp.next

            n.next = temp.next
            temp.next = n

        self.count += 1

    def pop(self):
        if self.isEmpty():
            raise IndexError("Queue is Empty !!")

        data = self.start.item
        self.start = self.start.next
        self.count -= 1
        return data

    def size(self):
        return self.count

p = priorityQSLL()
p.push("hello", 1)
p.push("ashish", 2)
p.push("my", 3)
p.push("code", 4)

while not p.isEmpty():
    print(p.pop())
