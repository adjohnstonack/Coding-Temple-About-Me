from collections import deque


class Node:
    """A node in a singly linked list."""

    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"

class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None  # The list starts empty

    def insert_at_beginning(self, value):
        """Add a new node at the front of the list. O(1) time."""
        new_node = Node(value)
        new_node.next = self.head  # New node points to the old head
        self.head = new_node       # New node becomes the new head

    def insert_at_end(self, value):
        """Add a new node at the end of the list. O(n) time — must traverse to the end."""
        new_node = Node(value)
        if self.head is None:      # List is empty
            self.head = new_node
            return
        current = self.head
        while current.next:        # Walk to the last node
            current = current.next
        current.next = new_node    # Last node now points to the new node

    def search(self, target):
        """Find a value in the list. Returns True/False. O(n) time."""
        current = self.head
        while current:
            if current.value == target:
                return True
            current = current.next  # Follow the pointer to the next node
        return False

    def display(self):
        """Print the list in a readable format."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        print(" -> ".join(elements) + " -> None")

    #added methods
    #Remove first node. Return true if found, false if not

    def delete(self, target):
        if self.head is None:
            return False

        #target head node
        if self.head.value == target:
            self.head = self.head.next
            return True

        prev = self.head
        current = self.head.next

        while current:
            if current.value == target:
                prev.next = current.next
                return True
            
            prev = current
            current = current.next

        return False

    #return number of nodes in list
    def length(self):
        count = 0
        current = self.head

        while current:
         count += 1
         current = current.next

        return count

    #convert linked list to a python list
    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.value)
            current = current.next

            return result

# --------------------
# PART 1 TESTS
# --------------------

ll = LinkedList()

for val in [10, 20, 30, 40, 50]:
    ll.insert_at_end(val)

ll.display()
print(ll.length())

ll.delete(30)

ll.display()
print(ll.to_list())


# --------------------
# PART 2
# --------------------

def is_balanced(text):
    """Return True if all brackets are properly matched."""

    stack = []

    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in text:

        if char in "([{":
            stack.append(char)

        elif char in ")]}":

            if not stack:
                return False

            top = stack.pop()

            if top != pairs[char]:
                return False

  


print(is_balanced("()"))
print(is_balanced("({[]})"))
print(is_balanced("(]"))
print(is_balanced("([)]"))
print(is_balanced("hello (world)"))


# --------------------
# PART 3
# --------------------

class TaskProcessor:

    def __init__(self):
        self.tasks = deque()

    def add_task(self, name):
        self.tasks.append(name)

    def process_next(self):

        if self.tasks:
            return self.tasks.popleft()

        return None


processor = TaskProcessor()

processor.add_task("Print Report")
processor.add_task("Send Email")
processor.add_task("Backup Database")

print(processor.process_next())
print(processor.process_next())
print(processor.process_next())
print(processor.process_next())
