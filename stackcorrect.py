class Node:
    def __init__(self,val):
        self.next=None
class stack:
    def  __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def isempty(self):
        return self.top is None
    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node
    def print(self):
        while temp:
            print(temp.data)
            temp=temp.next
    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            print("poped elements :,temp.data")
            self.top             
st=stack()
st.push(Node(10))
st.push(Node(100))
st.push(Node())