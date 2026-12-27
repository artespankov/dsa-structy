class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def middle_value(head):
    """
    Write a function, middle_value, that takes in the head of a linked list as an argument.
    The function should return the value of the middle node in the linked list.
    If the linked list has an even number of nodes, then return the value of the second middle node.
    You may assume that the input list is non-empty.
    n = number of nodes
    Time: O(n)
    Space: O(1)
    """

    # simple BF. Time: O(n) Space: O(n)
    # l = []
    # while head:
    #     l.append(head.val)
    #     head = head.next
    # return l[len(l)//2] if l else None

    f, s = head, head
    while f and f.next:
        f = f.next.next
        s = s.next
    return s.val if s else None


if __name__ == "__main__":
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")
    e = Node("e")

    a.next = b
    b.next = c
    c.next = d
    d.next = e

    # a -> b -> c -> d -> e
    middle_value(a)  # c

    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")
    e = Node("e")
    f = Node("f")

    a.next = b
    b.next = c
    c.next = d
    d.next = e
    e.next = f

    # a -> b -> c -> d -> e -> f
    middle_value(a)  # d
    x = Node("x")
    y = Node("y")
    z = Node("z")

    x.next = y
    y.next = z

    # x -> y -> z
    middle_value(x)  # y
    x = Node("x")
    y = Node("y")

    x.next = y

    # x -> y
    middle_value(x)  # y
    q = Node("q")

    # q
    middle_value(q)  # q
