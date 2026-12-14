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
    def max(self):
        temp=self.root
        if temp==None:
            print("tree is empty")
        while temp.right!=None:
            temp=temp.right
        print(temp.data)

    def min(self):
        temp=self.root
        if temp==None:
            print("tree is empty")

        while temp.left!=None:
            temp=temp.left
        print(temp.data)

    def search(self,value):
        temp=self.root
        while temp:
            if value==temp.data:
                print("value found")
                return
            elif value<temp.data:
                temp=temp.left
            else:
                temo=temp.right
            print("element not found")

        # def count(self,value):
        #     temp=self.root
        #     count=0
        #     while temp!=None:
        #         if value<=temp.data:
        #             count+=1
        #         temp=temp.right
        #     print(count)

    def delete(self,temp,value):
        if temp is None:
            return

        if value<temp.data:
            temp.left=self.delete(temp.left,value)

        if value>temp.data:
            temp.right=self.delete(temp.right,value)

        else:
            if temp.left==None:
                return temp.right
            if temp.right==None:
                return temp.left

            temp1=temp.right

            while temp1.left:
                temp1=temp1.left

            temp.data=temp1.data
            temp.right=self.delete(temp.right,temp1.data)
        return temp

    def level_order(self,rt):
        if rt is None:
            print("tree is empty")
            return
        arr=[]
        count=0
        level=0
        arr.append(rt)
        while count<len(arr):
            nodes=len(arr)-count
            print("\nlevel",count,end=" ")
            for i in range(nodes):
                temp=arr[count]
                count+=1
                print(temp.data,end=" ")
                if temp.left:
                    arr.append(temp.left)
                if temp.right:
                    arr.append(temp.right)
            level+=1
        print("height",level-1)

    def count(self,temp,value):
        if temp==None:
            return 0

        c=0
        if temp.data>value:
            c=1

        c=c+self.count(temp.left,value)
        c=c+self.count(temp.right,value)

        return c

    def total(self,temp):
        if temp==None:
            return 0

        return temp.data+self.total(temp.left)+self.total(temp.right)

    def count_nodes(self,temp):
        if temp==None:
            return 0
        return 1+self.count_nodes(temp.left)+self.count_nodes(temp.right)
    def avg(self):
        s=self.total(self.root)
        c=self.count_nodes(self.root)

        if c==None:
            print("tree is empty")
        else:
            print("\navg",s/c)

b=bst()
b.insert(node(45))
b.insert(node(78))
b.insert(node(32))
b.insert(node(89))
b.insert(node(56))
b.insert(node(92))
b.insert(node(67))
b.insert(node(34))
b.insert(node(85))
b.insert(node(73))
b.insert(node(61))
b.insert(node(98))
b.inorder(b.root)
# b.max()
# b.min()
# b.search(32)
# b.count(50)
# b.root=b.delete(b.root,67)
# b.inorder(b.root)

# b.level_order(b.root)

# print(b.count(b.root,50))
# print(b.count(b.root))

b.avg()
print(b.count_nodes(b.root))
print(b.total(b.root))
                    