class node:
    def __init__(self,value,priority):
        self.data=value
        self.priority=priority
        self.next=None

class queue:
    def __init__(self):
        self.front=self.rear=None

    def enqueue(self,new_node):
        if self.rear==None:
            self.front=self.rear=new_node
            return
        else:
            if self.front.priority>new_node.priority:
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
            print("empty")

        temp=self.front
        print(temp.data)
        self.front=self.front.next

        if self.front==None:
            print("empty now")
            self.rear=None
        temp=None

    def display(self):
        if self.front==None:
            print("empty")
        
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next


q=queue()
q.enqueue(node(10,1))
q.enqueue(node(40,5))

q.enqueue(node(20,2))

q.enqueue(node(50,7))

q.enqueue(node(30,4))

q.display()

print()
q.dequeue()
print()
q.display()
