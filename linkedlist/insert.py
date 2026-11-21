class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def insert_node(head, value, index):
    """
    Write a function, insert_node, that takes in the head of a linked list, a value, and an index.
    The function should insert a new node with the value into the list at the specified index.
    Consider the head of the linked list as index 0. The function should return the head of the resulting linked list.
    Do this in-place.
    You may assume that the input list is non-empty and the index is not greater than the length of the input list.
    O(n), O(1)
    """
    dummy = Node(-1)
    dummy.next = head
    curr = dummy
    while curr:
        if index == 0:
            new_node = Node(value)
            new_node.next = curr.next
            curr.next = new_node
            break
        index -= 1
        curr = curr.next
    return dummy.next

def insert_node_rec(head, value, index):
    if index == 0:
        new_head = Node(value)
        new_head.next = head
        return new_head
    if not head: return
    head.next = insert_node_rec(head.next, value, index-1)
    return head


if __name__ == "__main__":
    # 1
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")

    a.next = b
    b.next = c
    c.next = d

    # a -> b -> c -> d

    insert_node(a, 'x', 2)
    # a -> b -> x -> c -> d

    # 2
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")

    a.next = b
    b.next = c
    c.next = d

    # a -> b -> c -> d

    insert_node(a, 'v', 3)
    # a -> b -> c -> v -> d

    # 3
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")

    a.next = b
    b.next = c
    c.next = d

    # a -> b -> c -> d

    insert_node(a, 'm', 4)
    # a -> b -> c -> d -> m

    a = Node("a")
    b = Node("b")

    a.next = b

    # a -> b

    insert_node(a, 'z', 0)
    # z -> a -> b
