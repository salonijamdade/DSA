class person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def get_age(self):
        return self.__age
    def get_name(self):
        return self.__name
    def set_age(self,age):
        self.__age=age

    def set_name(self,name):
        self.__name=name

class Student(person):
    count=0
    def __init__(self,name,age,rollno,m1,m2,m3):
        super().__init__(name,age)
        self.rollno=rollno
        self.m1=m1
        self.m2=m2
        self.m3=m3
        Student.count+=1

    def calculate_result(self):
        total=self.m1+self.m2+self.m3
        percentage=total/3
        return percentage

    @classmethod
    def get_count(cls):
        return cls.count

    def display(self):
        print("Name: ",self.get_name())
        print("Age: ",self.get_age())
        print("rollno: ",self.rollno)
        print("Percentage: ",self.calculate_result())


class classroom:
    def __init__(self):
        self.students=[]

    def add_students(self,Student):
        self.students.append(Student)

    def display_student(self):
        for student in self.students:
            student.display()

    def show_total_student(self):
        print("total students: ",Student.get_count())



s1=Student("saloni",20,82,70,80,99)
s2=Student("Sae",66,77,88,55,99)

c1=classroom()
c1.add_students(s1)
c1.add_students(s2)
c1.display_student()