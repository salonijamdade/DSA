class node:
    def __init__(self,value):
        self.data=value
        self.next=None

class linkedlist:
    def __init__(self):
        self.head=None
    def insert(self,new_node):
        if self.head==None:
            self.head=new_node
            return
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=new_node

    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:
            self.head=self.head.next
            return
        while temp.next!=None:
            if temp.data==value:
                break
            else:
                prev=temp
                temp=temp.next

        if temp==None:
            print("value not present")
            return
        prev.next=temp.next
        temp=None

    def sum(self):
        temp=self.head
        sum=0
        count=0
        while temp!=None:
            count+=1
            sum+=temp.data
            temp=temp.next
        print(sum)
        print(count)


    def reverse(self):
        prev = None
        curr = self.head

        while curr != None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        self.head = prev


    def insert_at_pos(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
            return

        temp=self.head
        for i in range(pos-2):
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node

    def delete_alt(self):
        temp=self.head
        while temp!=None and temp.next!=None:
            temp.next=temp.next.next
            temp=temp.next

    def delete_at_pos(self,pos):
        if self.head==pos:
            self.head=self.head.next
            return
        temp=self.head
        for i in range(pos-2):
            temp=temp.next
        temp.next=temp.next.next

    


    def display(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next

a=linkedlist()
a.insert(node(10))
a.insert(node(20))
a.insert(node(30))
a.insert(node(40))
a.display()
print()
# a.delete(30)
# a.display()
# a.sum()
# a.reverse()
a.insert_at_pos(node(50),3)
# a.display()
a.delete_at_pos(2)
a.display()