class node:
    def __init__(self,value):
        self.data=value
        self.next=None

class stack:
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
        else:
            temp=self.top
            print("the item to be deleted: ",temp.data)
            self.top=self.top.next
            temp=None

    def display(self):
        temp=self.top
        while temp:
            print(temp.data)
            temp=temp.next


st=stack()
st.push(node(10))
st.push(node(20))
st.push(node(30))
st.push(node(40))
st.push(node(50))
st.display()
st.pop()
st.display()