class node:
    def __init__(self,value,pr):
        self.data=value
        self.priority=pr
        self.next=None


class pq:
    def __init__(self):
        self.front=self.rear=None
    def enqueue(self,new_node):
        if self.front==None:
            self.front=new_node
            return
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
        temp=self.front
        print("dequeued: ",temp.data)
        self.front=self.front.next

    def display(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next


pr=pq()
pr.enqueue(node(10,2))
pr.enqueue(node(20,5))
pr.enqueue(node(30,8))
pr.enqueue(node(40,4))
pr.enqueue(node(50,5))

pr.display()

pr.dequeue()
print()

pr.display()