class Node:
    def __init__(self,item=None,nextt=None):
        self.item = item
        self.next = nextt
class CLL:
    def __init__(self,last=None):
        self.last = last

    def is_empty(self):
        return self.last == None

    def insert_at_start(self,item):
        n = Node(item)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n

    def insert_at_last(self,item):
        n = Node(item)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n
        self.last = n

    def search(self,data):
        if self.is_empty():
            return None
        else:
            temp = self.last.next
            while temp is not self.last:
                if temp.item == data:
                    return temp
                else:
                    temp = temp.next
            if temp.item == data:
                return temp
            return None

    def insert_after(self,temp,item):
        if temp is not None:  
            n = Node(item,temp.next)
            temp.next = n
            if temp == self.last:
                self.last = n
    
    def print_list(self):
        if not self.is_empty():
            temp = self.last.next
            while temp is not self.last:
                print(temp.item)
                temp = temp.next
            print(temp.item)

    def delete_first(self):
        if not self.is_empty():
            if self.last == self.last.next:
                self.last = None
            else:
                self.last.next = self.last.next.next

    def delete_last(self):
        if not self.is_empty():
            if self.last == self.last.next:
                self.last = None
            else:
                temp = self.last.next
                while temp.next != self.last:
                    temp = temp.next
                temp.next = self.last.next
                self.last = temp
                
    def delete_item(self,data):
        if not self.is_empty():
            if self.last == self.last.next:
                if self.last.item == data:
                    self.last = None
            else:
                if self.last.next.item == data:
                    self.delete_first()
                
                else:
                    temp = self.last.next
                    
                    while temp is not self.last:
                         if temp.next == self.last:
                             if self.last.item == data:  
                                self.delete_last()
                             break
                         if temp.next.item == data:
                             temp.next = temp.next.next
                             break
                         temp = temp.next
    def __iter__(self):
        if self.last == None:
            return CLLIterator(None)
        else:
            return CLLIterator(self.last.next)

class CLLIterator:
    def __init__(self,start):
        self.current = start
        self.start = start
        self.count = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.current == None:
            raise StopIteration
        if self.current == self.start and self.count == 1:
            raise StopIteration
        else:
            self.count = 1
        data = self.current.item
        self.current = self.current.next
        return data


cll = CLL()
cll.insert_at_start(10)
cll.print_list()
print("\n")
cll.insert_at_last(30)
cll.print_list()
print("\n")
cll.insert_after(cll.search(10),20)
cll.print_list()
cll.insert_at_last(40)
cll.insert_at_last(50)
cll.insert_at_last(60)
cll.insert_at_last(70)
cll.insert_at_last(80)
print("\n")
cll.print_list()

cll.delete_last()
cll.delete_first()
cll.delete_item(40)
print("\n")
cll.print_list()
















        
            
