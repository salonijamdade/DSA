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
        else:
            self.rear.next=new_node
            self.rear=new_node
    def dequeue(self):
        if self.front==None:
            print("queue is empty")
            return