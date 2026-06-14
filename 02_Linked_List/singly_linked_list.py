#Create a singly linked list. 

class SinglyLinkedNode:
    def __init__(self, data):
        self.data= data
        self.next= None

class SinglyLinkedList:
    def __init__(self):
        self.head=None
        self.size=0

    def insert_at_beginning(self,data):
        new_node=SinglyLinkedNode(data)
        new_node.next=self.head
        self.head=new_node
        self.size+=1

    def insert_at_end(self,data):
        new_node=SinglyLinkedNode(data)
        if not self.head:
            self.head=new_node
        else:
            current=self.head
            while current.next:
                current=current.next
            current.next=new_node
        self.size+=1

    def delete_node(self,data):
        if not self.head:
            return
        if self.head.data==data:
            self.head= self.head.next
            self.size-=1
            return

        current=self.head
        while current.next and current.next.data !=data:
            current=current.next

        if current.next:
            current.next=current.next.next
            self.size-=1

    def search_node(self,data):
        current=self.head
        while current:
            if current.data==data:
                return current
            current=current.next
        return None

    def print_list(self):
        current=self.head
        while current:
            print(current.data,end="->")
            current=current.next
            print("None")

if __name__=="__main__":
    SL=SinglyLinkedList()
    SL.insert_at_beginning(3)
    SL.insert_at_beginning(2)
    SL.insert_at_beginning(1)

    print("After inserting 1,2,3 at the beginning:")
    SL.print_list()

    SL.insert_at_end(4)
    SL.insert_at_end(5)
 
    print("After inserting 4,5 at the end:")
    SL.print_list()

    SL.delete_node(3)
    print("After deleting node with value 3:")
    SL.print_list()

    found_node= SL.search_node(4)
    print(f"Searched for 4 found: {found_node.data if found_node else 'Not found_node'}")