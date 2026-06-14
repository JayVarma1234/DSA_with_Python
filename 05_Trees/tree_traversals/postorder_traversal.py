# Post-order traversal of a binary tree. 

class Node:
    def __init__(self,item):
        self.left=None
        self.right=None
        self.val=item
        
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(str(root.val)+"->",end=" ")
        
root=Node(1)
root.left=Node(2)
root.right=Node(3)
root.left.left=Node(4)
root.left.right=Node(5)

print("\nPostorder Traversal")
postorder(root)