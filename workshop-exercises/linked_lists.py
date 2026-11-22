class Node:
    
    def __init__(self, value):
     self.value = value
     self.next = None

    def __repr__(self):
       return f"Node({self.value})"

class LinkedList:

   def __init__(self):
      self.head = None

   def insert_at_beginning(self, value):

      new_node = Node(value)

      new_node.next = self.head

      self.head = new_node 

   def insert_at_end(self, value):
#create new node
     new_node = Node(value)
#check to see if list is empty
     if self.head in None: 
       self.head = new_node
       return

     current = self.head

     while current.next:
       current = current.next
       


   def display(self):

    elements = []

    current = self.head

    while current:
     elements.append(str(current.value))
     current = current.next

    print(" -> ".join(elements) + " -> None")

my_list = LinkedList()

my_list.insert_at_beginning(3)
my_list.insert_at_beginning(2)
my_list.insert_at_beginning(1)

my_list.display()






     

