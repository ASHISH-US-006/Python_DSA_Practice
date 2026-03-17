class Node:
    def __init__(self,prev=None,item=None,nextt=None):
        self.prev = prev
        self.item = item
        self.next = nextt

class DLL:
    def __init__(self,start=None):
        self.start=start

    def is_empty(self):
        return self.start == None

    def insert_at_start(self,item):
        n = Node(None,item,self.start)
        if self.start is not None:
            self.start.prev = n
        self.start = n

    def insert_at_last(self,item):
        temp = self.start
        while temp.next is not None:
            temp=temp.next
        n = Node(temp,item,None)
        if temp is None:
            self.start  = n
        else:
            temp.next = n

    def search(self,data):
        temp = self.start
        while temp is not None:
            if temp.item == data:
                return temp
            else:
                temp=temp.next
        return None

    def insert_after(self,temp,data):
        if temp is not None:
            n = Node(temp,data,temp.next)
            if temp.next is not None:
                 temp.next.prev = n
            temp.next = n

    def print_list(self):
        temp = self.start
        while temp is not None:
            print(temp.item)
            temp = temp.next

    def delete_first(self):
        if self.start is not None:
            self.start= self.start.next
            if self.start is not None:
                self.start.prev = None

    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next == None:
            self.start = None
        else:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.prev.next=None
         
    def delete_item(self,data):
        if self.start is None:
            pass
        else:
            temp = self.start
            while temp is not None:
                if temp.item == data:
                    if temp.next is not None:
                        temp.next.prev = temp.prev
                    if temp.prev is not None:
                        temp.prev.next = temp.next
                    else:
                        self.start = temp.next
                    break
                temp = temp.next
    
    def __iter__(self):
        return DLLIterator(self.start)

class DLLIterator:
    
    def __init__(self,start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        data = self.current
        self.current = self.current.next
        return data
    
        
mylist = DLL()

mylist.insert_at_start(10)
mylist.insert_at_last(30)
mylist.insert_after(mylist.search(10),20)
mylist.insert_at_last(40)
mylist.insert_at_last(50)
mylist.insert_at_last(60)
mylist.insert_at_last(70)
mylist.insert_at_last(80)
mylist.print_list()
print()
mylist.delete_last()
mylist.print_list()
print()
mylist.delete_first()
mylist.print_list()
print()

mylist.delete_item(20)
mylist.print_list()
print()

mylist.delete_item(70)
mylist.print_list()
print()

mylist.delete_item(50)
mylist.print_list()
print()

mylist.delete_item(500)
mylist.print_list()
print()

for x in mylist:
    print(x.item,end = " ")





                    
