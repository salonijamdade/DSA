class node:
    def __init__(self,rollno,name,marks,department):
        self.rollno=rollno
        self.name=name
        self.marks=marks
        self.department=department
        self.next=None

class student_management:
    def __init__(self):
        self.head=None
    def add_stud(self,new_node):
        if self.head==None:
            self.head=new_node
            return
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=new_node

    def update_marks(self,rollno,marks):
        temp=self.head
        while temp:
            if temp.rollno==rollno:
                temp.marks=marks
                print("Marks updated")
                return
            temp=temp.next



        print("Student not found")


    def max_marks(self):
        temp=self.head
        max=temp
        while temp:
            if temp.marks>max.marks:
                max=temp
            temp=temp.next
        print("Maximum marks in the list is:",max.marks)

    def delete_stud(self,rollno):
        temp=self.head
        prev=temp
        while temp:
            if temp.rollno==rollno:
                break
            else:
                prev=temp
                temp=temp.next
            if temp==None:
                print("Student not found")
                return
        prev.next=temp.next
        temp=None
        
            

    def display(self):
        temp=self.head
        while temp:
            print("Roll No:",temp.rollno)
            print("Name:",temp.name)
            print("Marks:",temp.marks)
            print("Department:",temp.department)
            print()
            temp=temp.next

s1=student_management()
s1.add_stud(node(1,"saloni",90,"cse"))
s1.add_stud(node(2,"sae",60,"science"))
s1.add_stud(node(3,"bruni",80,"math"))
s1.add_stud(node(4,"harry",20,"english"))
s1.update_marks(2,70)
s1.delete_stud(4)
s1.display()
s1.max_marks()
