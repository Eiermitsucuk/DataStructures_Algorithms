class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self._root = None

    def search(self, n):
        curr = self._root
        while curr:
            if n == curr.key:
                return curr
            if n < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return None

    def insert(self, n):
        new = Node(n)
        if self._root is None:
            self._root = new
            return new
        curr = self._root
        while True:
            if n <= curr.key:
                if curr.left is None:
                    curr.left = new
                    return new
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = new
                    return new
                curr = curr.right

    def delete(self, n):
        parent = None
        curr = self._root
        while curr and curr.key != n:
            parent = curr
            curr = curr.left if n < curr.key else curr.right
        if curr is None:
            return None

        if curr.left is None:
            replacement = curr.right

        elif curr.right is None:
            replacement = curr.left
        
        else:
            succ_parent = curr
            succ = curr.right
            while succ.left:
                succ_parent = succ
                succ = succ.left
            replacement = succ
            if succ_parent != curr:
                succ_parent.left = succ.right
                succ.right = curr.right
            succ.left = curr.left

        if parent is None:
            self._root = replacement
        elif parent.left == curr:
            parent.left = replacement
        else:
            parent.right = replacement
        curr.left = curr.right = None
        return curr

    def _min_node(self, node):
        while node and node.left:
            node = node.left
        return node

    def _collect_inorder(self, node, keys):
        if node is None:
            return
        self._collect_inorder(node.left, keys)
        keys.append(node.key)
        self._collect_inorder(node.right, keys)

    def inorder_keys(self):
        keys = []
        self._collect_inorder(self._root, keys)
        return keys


def test_search_empty():
    t = BST()
    result = t.search(5)
    print(result)
    assert result is None


def test_search_single():
    t = BST()
    t.insert(10)
    print(t.inorder_keys())
    node = t.search(10)
    print(node.key if node else None)
    assert node is not None and node.key == 10
    print(t.search(9))
    print(t.search(11))
    assert t.search(9) is None
    assert t.search(11) is None
    


def test_search_multiple():
    t = BST()
    keys = [5, 3, 7, 1, 4, 6, 8]
    for k in keys:
        t.insert(k)
    print(keys, t.inorder_keys())
    for n in [5, 1, 8]:
        node = t.search(n)
        print("  search(%d) -> %s" % (n, node.key if node else None))
        assert node is not None and node.key == n
    for n in [0, 9]:
        node = t.search(n)
        print("  search(%d) -> %s (expect None)" % (n, node))
        assert node is None



def test_insert_maintains_order():
    t = BST()
    for k in [5, 3, 7, 1, 4]:
        t.insert(k)
        print("  insert(%d) -> inorder so far: %s" % (k, t.inorder_keys()))
    expected = [1, 3, 4, 5, 7]
    assert t.inorder_keys() == expected
    print(t.inorder_keys(), "== expected", expected)


def test_delete_leaf():
    t = BST()
    t.insert(5)
    t.insert(3)
    t.insert(7)
    print(t.inorder_keys())
    deleted = t.delete(3)
    print(deleted.key if deleted else None)
    print(t.inorder_keys())
    assert deleted is not None and deleted.key == 3
    assert t.inorder_keys() == [5, 7]
    assert t.search(3) is None


def test_delete_node_with_one_child():
    t = BST()
    t.insert(5)
    t.insert(3)
    t.insert(1)
    print(t.inorder_keys())
    t.delete(3)
    print(t.inorder_keys())
    assert t.inorder_keys() == [1, 5]
    assert t.search(3) is None


def test_delete_node_with_two_children():
    t = BST()
    for k in [5, 3, 7, 1, 4, 6, 8]:
        t.insert(k)
    print(t.inorder_keys())
    t.delete(5)
    print(t.inorder_keys())
    assert t.inorder_keys() == [1, 3, 4, 6, 7, 8]
    assert t.search(5) is None


def test_delete_root():
    t = BST()
    t.insert(10)
    print(t.inorder_keys())
    t.delete(10)
    print(t.inorder_keys())
    assert t.search(10) is None
    assert t.inorder_keys() == []


def test_delete_nonexistent():
    t = BST()
    t.insert(5)
    print(t.inorder_keys())
    deleted = t.delete(99)
    print(deleted)
    assert deleted is None
    assert t.inorder_keys() == [5]
    


def test_delete_empty():
    t = BST()
    deleted = t.delete(1)
    print(deleted)
    assert deleted is None


if __name__ == "__main__":
    test_search_empty()
    test_search_single()
    test_search_multiple()
    test_insert_maintains_order()
    test_delete_leaf()
    test_delete_node_with_one_child()
    test_delete_node_with_two_children()
    test_delete_root()
    test_delete_nonexistent()
    test_delete_empty()
    print("\n" + "=" * 40)
