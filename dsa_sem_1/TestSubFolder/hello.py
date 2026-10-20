def solution():
    class Node:
        def_init_(self,data):
        delf.data=data
        self.next=None
    class Linkedlist:
        def_init__(self):
        self.head=None

    def append(self,data):
        new.node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        cur=self.head
        while cur.next:
            cur=cur.next
        cur.next =new_node

    def display(self):
        cur=self.head
        values=[]
        while cur:
            values.append(str(cur.data))
            cur=cur.next
        print(" ".joint(values))

    def insert (self,data,pos):
        new_node=Node(data)
        if pos < 1:
            return
        if pos ==1:
            new_node.next = self.head
            self.head=new_node
            return
        cur = self.head
        for_in range (pos -2):
            if cur is None:
            return
          cur =cur.next
        if cur is None:
            return
        new_node.next=cur.next
        cur.next=new_node 



