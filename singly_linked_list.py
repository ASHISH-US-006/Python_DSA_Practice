class Node:
    def __init__(self,item = None,nextt = None):
        self.item = item
        self.next = nextt
        
class SLL:
    def __init__(self,start = None):
        self.start = start
        
    def is_empty(self):
        return self.start == None

    def insert_at_start(self,data):
        n = Node(data,self.start)
        self.start  = n

    def insert_at_last(self,data):
        n = Node(data)
        if self.start == None:
            self.start = n
        else :
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.next = n
    def search(self,data):
        temp = self.start
        while temp.next is not None:
            if temp.item == data:
                return temp
            temp = temp.next
        return None
    def insert_after(self,temp,data):
        if temp is not None:
            n = Node(data,temp.next)
            temp.next = n

    def print_list(self):
        if self.start is None:
            return None
        else:
            temp = self.start
            while temp is not None:
                print(temp.item,end = " ")
                temp =temp.next

    def delete_first(self):
        if self.start is not None:
            self.start = self.start.next

    def delete_last(self):
        if self.start is None:
            pass
        
        elif self.start.next is None:
            self.start = None
            
        else:
            temp = self.start
            while temp.next.next is not None:
                temp = temp.next
            temp.next = None

    def delete_item(self,data):
        if self.start is None:
            pass
        
        elif self.start.item == data:
            self.start = self.start.next
            
        else:
            temp = self.start
            while temp.next is not None:
                if temp.next.item == data:
                    temp.next = temp.next.next
                    break
                temp = temp.next
                    
    # ≧▽≦  


mylist = SLL()
mylist.print_list()
mylist.is_empty()
mylist.insert_at_start(20)
print()
mylist.print_list()
print()
mylist.insert_at_start(10)
mylist.print_list()
print()
mylist.insert_at_last(40)
mylist.print_list()
print()
mylist.insert_after(mylist.search(20),30)
mylist.print_list()
print()
mylist.delete_last()
mylist.print_list()
print()
mylist.delete_first()
mylist.print_list()
print()
mylist.delete_item(30)
mylist.print_list()
print()
mylist.delete_item(20)
mylist.print_list()
mylist.insert_at_last(40)
mylist.print_list()
























        
        
