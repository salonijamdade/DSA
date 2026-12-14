class node:
    def __init__(self,pid,name,priority):
        self.pid=pid
        self.name=name
        self.priority=priority  
        self.next=None

class hospital_management:
    def __init__(self):
        self.front=self.rear=None

    def enqueue(self,new_node):
        if self.front==None:
            self.front=new_node
            return
        else:
            while self.front.priority>new_node.priority:
                new_node.next=self.front
                self.front=new_node
                return
            else:
                temp=self.front
                while temp:
                    if new_node.priority<=temp.priority:
                        break
                    else:
                        prev=temp
                        temp=temp.next
                prev.next=new_node
                new_node.next=temp

    def dequeue(self):
        if self.front==None:
            print("quueue is empt")
            return
        temp=self.front
        print("deleted:",temp.pid,temp.name,temp.priority)
        self.front=self.front.next
        if self.front==None:
            print("queue is empty now")
            temp=None

    def display(self):
        temp=self.front
        while temp:
            print(temp.pid,temp.name,temp.priority)
            temp=temp.next

pq=hospital_management()
pq.enqueue(node(1,"a",2))
pq.enqueue(node(2,"b",1))
pq.enqueue(node(3,"c",6))
pq.enqueue(node(4,"d",3))
pq.enqueue(node(5,"e",5))
pq.display()

    