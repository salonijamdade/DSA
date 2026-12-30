class node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None

class bst:
    def __init__(self):
        self.root=None
    def insert(self,new_node):
        if self.root==None:
            self.root=new_node
            return
        else:
            temp=self.root
            while True:
                if new_node.data<=temp.data:
                    if temp.left==None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right==None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right
    def inorder(self,temp):
        if temp==None:
            return
        else:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)

    def search(self,value):
        temp=self.root
        while temp:
            if value==temp.data:
                print("found")
                return
            elif value<=temp.data:
                temp=temp.left
            else:
                temp=temp.right
        print("not found")
    def min(self):
        temp=self.root
        if temp==None:
            print("tree is empty")
            return
        while temp.left:
            temp=temp.left
        print(temp.data)

    def max(self):
        temp=self.root
        if temp==None:
            print("empty")
            return
        while temp.right:
            temp=temp.right
        print(temp.data)


    def delete(self,rt,value):
        if rt is None:
            return None
        
bt=bst()
bt.insert(node(10))
bt.insert(node(77))
bt.insert(node(44))
bt.insert(node(99))
bt.insert(node(22))
bt.insert(node(55))
bt.inorder(bt.root)
bt.search(77)
bt.min()
bt.max()