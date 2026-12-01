class node:
    def __init__(self,prodid,prodname,quantity,price):
        self.prodid=prodid
        self.prodname=prodname
        self.quantity=quantity
        self.price=price
        self.next=None

class supermarket:
    def __init__(self):
        self.head=None
    def add(self,new_node):
        if self.head==None:
            self.head=new_node
            return
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=new_node

    def update(self,prodid,quantity):
        temp=self.head
        while temp:
            if temp.prodid==prodid:
                temp.quantity=quantity
                return
            temp=temp.next
        print("quantity updated")
            

    def max(self):
        temp=self.head
        max=temp
        while temp:
            if temp.price>max.price:
                max=temp

            temp=temp.next
        print("Maximum value in the list is:",max.price)

    def below_quantity(self,quantity):
        temp=self.head
        while temp:
            if temp.quantity<quantity:
                print("Product ID:",temp.prodid)
                print("Product Name:",temp.prodname)
                print("Quantity:",temp.quantity)
                print("Price:",temp.price)
                print()
            temp=temp.next


    def search(self,prodid):
        temp=self.head
        while temp:
            if temp.prodid==prodid:
                print("Product ID:",temp.prodid)
                print("Product Name:",temp.prodname)
                print("Quantity:",temp.quantity)
                print("Price:",temp.price)
                return
            temp=temp.next
        print("Product not found")

    def display(self):
        temp=self.head
        while temp:
            print("Product ID:",temp.prodid)
            print("Product Name:",temp.prodname)
            print("Quantity:",temp.quantity)
            print("Price:",temp.price)
            print()
            temp=temp.next

s1=supermarket()
s1.add(node(101,"milk",10,50))
s1.add(node(102,"fruit",40,5))
s1.add(node(103,"meat",100,50))
s1.add(node(104,"vegetables",110,20))
s1.add(node(105,"juice",60,50))
s1.display()
s1.max()
s1.update(102,100)
s1.display()
print("Products below quantity 100 are:")
s1.below_quantity(100)
s1.search(103)
