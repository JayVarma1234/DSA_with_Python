# Implement pre-order, 

class Node:
    def __init__(self,item):
        self.left=None
        self.right=None
        self.val=item

def preorder(root):
    if root:
        print(str(root.val)+"->",end=" ")
        preorder(root.left)
        preorder(root.right)

root=Node(1)
root.left=Node(2)
root.right=Node(3)
root.left.left=Node(4)
root.left.right=Node(5)

print("Preorder Traversal")
preorder(root)