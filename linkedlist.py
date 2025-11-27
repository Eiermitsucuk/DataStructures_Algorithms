class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0
        
        
    def insert(self, element, pos):
       if pos < 0 or pos > self.size:
            raise Exception("Invalid position")

        if pos == 0:
            if self.head is None:
                self.head = element
            else:
                element.next = self.head
                self.head.previous = element
                self.head = element
            self.size += 1
            return
        
        current = self.head 
        idx = 0
        while idx < pos - 1:
            current = current.next
            idx += 1
        current.insert(element)
        self.size += 1
        return True
           

    def find(self, value):
        cur = self.head
        index = 0
        while cur is not None:
            if cur.value == value:
                return index
            cur = cur.next
            index += 1
        return -1
        

    def __getitem__(self, pos):
        if pos < 0 or pos >= self.size:
            raise Exception("Invalid position")

        cur = self.head
        i = 0
        while i < pos:
            cur = cur.next
            i += 1
        return cur

class LinkedListElement:
    # Pointer to next element in LinkedList
    next = None
    
    # Pointer to previous element in LinkedList
    previous = None

    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None

    def remove(self):
        if self.previous is not None:
            self.previous.next = self.next

        self.next = None
        self.previous = None

    def insert(self, element):

        element.next = self.next
        element.previous = self
        if self.next is not None:
            self.next.previous = element
        self.next = element 
        

if __name__ == "__main__":
    # Create a new LinkedList
    l = LinkedList()

    # Create a new LinkedListElement
    e1 = LinkedListElement(23)
    assert e1.value == 23, "LinkedListElement e1 does have the wrong value."

    # Insert LinkedListElement to beginning of l
    l.insert(e1, 0)
    assert l.find(23) >= 0, "Cannot find element with value '23' in l"
    assert l[0] == e1, "Element l[0] is not e1"

    # Insert another LinkedListElement at the start
    e2 = LinkedListElement(42)
    l.insert(e2, 0)
    assert l.find(42) >= 0, "Cannot find element with value '42' in l"
    assert l[0] == e2, "Element l[0] is not e2"
    assert l[1] == e1, "Element l[1] is not e1"

    # Remove e1 from LinkedList
    e1.remove()
    assert l.find(42) >= 0, "Cannot find element with value '42' in l"
    assert l.find(23) < 0, "Element with value '23' is still in l"
    assert l[0] == e2, "Element l[0] is not e2"
    try:
        assert l[1] == e1
    except IndexError:
        pass
    else:
        raise RuntimeError("Reading out of bounds should raise IndexError!")

