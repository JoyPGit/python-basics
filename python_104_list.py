# where are varibales defined?

class Node:
    key = "node" # static
    def __init__(self, data):
        self.data = data
        self.next = None

# No, variables are not strictly "declared" inside __init__—they are created
# dynamically whenever you assign a value to self.variable_name.
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    # how is current defined
    # what is _ in range()
    # why current.value?
    def __getitem__(self, index):
        if index < 0  or index >= self.size :
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value

    def __setitem__(self, index, value):
        if index < 0  or index >= self.size :
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index):
            current = current.next
        current.value = value

    def __delitem__(self, index):
        if index < 0 or index >= self.size :
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index-1):
            current = current.next
        current.next = current.next.next
        self.size -= 1




