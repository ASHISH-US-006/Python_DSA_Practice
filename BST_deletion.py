class Node:

    def __init__(self,item = None,left = None,right = None):
        self.item = item
        self.left = left
        self.right = right

class BST:

    def __init__(self,root = None):
        self.root = root

    def insert(self,data):
        self.root = self.rinsert(self.root,data)

    def rinsert(self,root,data):
        if root is None:
            return Node(data)
        if data < root.item:
            root.left  = self.rinsert(root.left,data)
        elif data > root.item:
            root.right = self.rinsert(root.right,data)
        return root

    def search(self,data):
        return self.rsearch(self.root,data)
    
    def rsearch(self,root,data):
        if root is None or root.item == data:
            return root
        if data < root.item:
            return self.rsearch(root.left,data)
        elif data > root.item:
            return self.rsearch(root.right,data) 

    def preorder(self):
        result = []
        self.rpreorder(self.root,result)
        return result
    
    def rpreorder(self,root,result):
        if root:
            result.append(root.item)
            self.rpreorder(root.left,result)
            self.rpreorder(root.right,result)

    def inorder(self):
        result = []
        self.rinorder(self.root,result)
        return result
    
    def rinorder(self,root,result):
        if root:
            self.rinorder(root.left,result)
            result.append(root.item)
            self.rinorder(root.right,result)

    def postorder(self):
        result = []
        self.rpostorder(self.root,result)
        return result
    
    def rpostorder(self,root,result):
        if root:
            self.rpostorder(root.left,result)
            self.rpostorder(root.right,result)
            result.append(root.item)
    def minvalue(self,temp):
        cur = temp
        while cur.left is not None:
            cur = cur.left
        return cur.item
    def maxvalue(self,temp):
        cur = temp
        while cur.right is not None:
            cur = cur.right
        return cur.item
    def delete(self,data):
        self.root = self.rdelete(self.root,data)
    def rdelete(self,root,data):
        if root is None:
            return root
        if data < root.item:
            root.left = self.rdelete(root.left,data)
        elif data > root.item:
            root.right = self.rdelete(root.right,data)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            root.item = self.minvalue(root.right)
            root.right = self.rdelete(root.right,root.item)
        return root
    def size(self):
        return len(self.inorder())

    
bst = BST()
bst.insert(10)
bst.insert(20)
bst.insert(30)
bst.insert(40)
bst.insert(50)
bst.insert(60)
bst.insert(70)
bst.insert(80)
bst.insert(90)
bst.search(40)
bst.search(400)
print(bst.size())
print("Preorder:", bst.preorder())
print("Postorder:", bst.postorder())
print("Inorder:", bst.inorder())
bst.delete(60)
print(bst.size())