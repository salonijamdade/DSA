class node:
    def __init__(self,ticketid):
        self.ticketid=ticketid
        self.next=None

class railway_reservation:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.isempty():
            print("stack is empty")
            return
        else:
            print("popped element: ",self.top.ticketid)
            self.top=self.top.next
            return

    def search(self,ticketid):
        temp=self.top
        while temp:
            if temp.ticketid==ticketid:
                print("ticket found")
                return
            temp=temp.next
        print("ticket not found")

    def count(self):
        temp=self.top
        count=0
        while temp:
            count+=1
            temp=temp.next
        print("Total tickets in stack: ",count)

    def print(self):
        temp=self.top
        print("Stack elements...")
        while temp:
            print(temp.ticketid)
            temp=temp.next

    def reverse(self):
        temp=railway_reservation()
        while self.top!=None:
            temp.push(node(self.top.ticketid))
            self.top=self.top.next
        self.top=temp.top

    def middle(self):
        slow=self.top
        fast=self.top.next
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        print("Middle element is: ",slow.ticketid)

    def sum(self):
        temp=self.top
        sum=0
        while temp:
            sum+=temp.ticketid
            temp=temp.next
        print(sum)
        

tr=railway_reservation()
tr.push(node(101))
tr.push(node(102))
tr.push(node(103))
tr.print()
# tr.pop()
# tr.print()
tr.search(102)
tr.count()
tr.reverse()
tr.print()
tr.middle()
tr.sum()