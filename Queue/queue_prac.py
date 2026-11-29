class node:
    def __init__(self,value):
        self.data=value
        self.next=None
class LQueue:
    def __init__(self):
        self.front=self.rear=None
    def enqueue(self,new_node):
        if self.rear==None:
            self.front=self.rear=new_node
            return
        else:
            self.rear.next=new_node
            self.rear=new_node
    def dequeue(self):
        if self.front==None:
            print("queue is empty")
            return
        temp=self.front
        print("delete",temp.data)
        self.front=self.front.next

        if self.front==None:
            print("queue is empty")
            self.rear=None
        temp=None 
    def display(self):
        if self.front==None:
            print("queue is empty")
            return
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next
lq=LQueue()
lq.enqueue(node(10))
lq.enqueue(node(20))
lq.enqueue(node(30))
lq.enqueue(node(40))
lq.enqueue(node(50))
lq.display()
lq.dequeue()
lq.display()



