class node:
    def __init__(self,val):
        self.data=val
        self.next=None

class linkedlist:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node

    def delete(self,value):
        temp=self.head
        prev=0
        if temp.data==value:
            self.head=self.head.next
            return
        while temp:
            if temp.data==value:
                break
            else:
                prev=temp
                temp=temp.next
        if temp==None:
            print("Not in list")
            return
        prev.next=temp.next
        temp=None

    def display(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next

ll=linkedlist()
ll.append(node(10))
ll.append(node(20))
ll.append(node(30))
ll.append(node(40))
ll.append(node(50))
ll.display()
ll.delete(20)
ll.display()