class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    # noinspection PyInterpreter
    def insert(self, el, pos):
        if pos != 0:
            raise IndexError

        print({el.value})

        el.next = self.head
        el.previous = None
        el.list = self

        if self.head:
            self.head.previous = el

        self.head = el
        self.size += 1
        print({self.size})

    def find(self, val):
        print({val})
        curr = self.head
        idx = 0
        while curr:
            if curr.value == val:
                print({val}, {idx})
                return idx
            curr = curr.next
            idx += 1
        print({val})
        return -1

    def __getitem__(self, i):
        if i < 0 or i >= self.size:
            print({i}, {self.size})
            raise IndexError("Out of bounds")

        curr = self.head
        for _ in range(i):
            curr = curr.next
        return curr


class LinkedListElement:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None
        self.list = None

    def remove(self):
        parent = self.list
        if not parent:
            return

        print({self.value})

        if self.previous:
            self.previous.next = self.next
        else:
            parent.head = self.next

        if self.next:
            self.next.previous = self.previous

        parent.size -= 1
        self.next = self.previous = self.list = None
        print({parent.size})

    def insert(self, el):
        print({self.value}, {el.value})
        el.previous = self
        el.next = self.next

        if self.next:
            self.next.previous = el

        self.next = el
        el.list = self.list

        if self.list:
            self.list.size += 1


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

