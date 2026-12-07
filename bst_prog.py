class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right

    def inorder(self, rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)

    def preorder(self, rt):
        if rt is None:
            return
        else:
            print(rt.data, end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self, rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")

    def findminmax(self, rt):
        if rt is None:
            print("\nTree is empty")
            return
        temp = rt
        while temp.left:
            temp = temp.left
        print("\nMin : ", temp.data)
        temp = rt
        while temp.right:
            temp = temp.right
        print("\nMax : ", temp.data)

    def deletenode(self, rt, val):
        if rt is None:
            return None

        if val < rt.data:
            rt.left = self.deletenode(rt.left, val)
        elif val > rt.data:
            rt.right = self.deletenode(rt.right, val)
        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left

            succ = self.get_successor(rt)
            rt.data = succ.data
            rt.right = self.deletenode(rt.right, succ.data)

        return rt

    def get_successor(self, temp):
        temp = temp.right
        while temp is not None and temp.left is not None:
            temp = temp.left
        return temp

    def search(self, key):
        temp = self.root
        while temp is not None:
            if key == temp.data:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False

    def count_nodes(self, node):
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_left_subtree(self, rt):
        if rt is None:
            return 0
        return self.count_nodes(rt.left)


b1 = BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(4))
b1.insert(Node(65))
b1.insert(Node(300))
b1.insert(Node(500))
b1.insert(Node(50))

print("Inorder : ")
b1.inorder(b1.root)
print("\nPreorder : ")
b1.preorder(b1.root)
print("\nPostorder : ")
b1.postorder(b1.root)

b1.findminmax(b1.root)
print()

print("Search 65:", b1.search(65))
print("Search 999:", b1.search(999))

print("Left subtree nodes before delete:", b1.count_left_subtree(b1.root))

b1.root = b1.deletenode(b1.root, 4)
print("\nInorder after delete : ")
b1.inorder(b1.root)

b1.root = b1.deletenode(b1.root, 65)
print("\nInorder after delete : ")
b1.inorder(b1.root)

b1.root = b1.deletenode(b1.root, 450)
print("\nInorder after delete : ")
b1.inorder(b1.root)

print("\nLeft subtree nodes after deletes:", b1.count_left_subtree(b1.root))