class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def undupe_sorted_linked_list(head):
    """
    Write a function that takes in a linked list that contains values in increasing order.
    The function should return a new linked list containing the original values, with duplicates removed.
    The relative order of values in the resulting linked list should be unchanged.
    You must create and return a new set of linked list nodes and not just modify the input nodes.
    n = number of nodes
    Time: O(n)
    Space: O(n)
    """
    dummy = Node(None)
    unique = dummy
    curr = head
    while curr:
        if curr.val != unique.val:
            unique.next = Node(curr.val)
            unique = unique.next
        curr = curr.next
    return dummy.next


if __name__ == "__main__":
    a = Node(4)
    b = Node(4)
    c = Node(6)
    d = Node(6)
    e = Node(6)
    f = Node(7)
    g = Node(7)

    a.next = b
    b.next = c
    c.next = d
    d.next = e
    e.next = f
    f.next = g

    # 4 -> 4 -> 6 -> 6 -> 6 -> 7 -> 7

    undupe_sorted_linked_list(a)  # 4 -> 6 -> 7
    w = Node(5)
    x = Node(5)
    y = Node(5)
    z = Node(8)

    w.next = x
    x.next = y
    y.next = z

    # 5 -> 5 -> 5 -> 8

    undupe_sorted_linked_list(x)  # 5 -> 8
    p = Node(10)
    q = Node(20)
    r = Node(30)

    p.next = q
    q.next = r

    # 10 -> 20 -> 30

    undupe_sorted_linked_list(p)  # 10 -> 20 -> 30
