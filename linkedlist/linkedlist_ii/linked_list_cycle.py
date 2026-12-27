class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def linked_list_cycle(head):
    """
    Write a function, middle_value, that takes in the head of a linked list as an argument.
    The function should return the value of the middle node in the linked list.
    If the linked list has an even number of nodes, then return the value of the second middle node.
    You may assume that the input list is non-empty
    n = number of nodes
    Time: O(n)
    Space: O(1)
    """

    # simple BF. Time: O(n) Space: O(n)
    # seen = set()
    # while head:
    #     if head in seen:
    #         return True
    #     seen.add(head)
    #     head = head.next
    # return False

    f, s = head, head
    while f and f.next:
        f = f.next.next
        s = s.next
        if f == s:
            return True
    return False


if __name__ == "__main__":
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")

    a.next = b
    b.next = c
    c.next = d
    d.next = b  # cycle

    #         _______
    #       /        \
    # a -> b -> c -> d

    linked_list_cycle(a)  # True
    q = Node("q")
    r = Node("r")
    s = Node("s")
    t = Node("t")
    u = Node("u")

    q.next = r
    r.next = s
    s.next = t
    t.next = u
    u.next = q  # cycle

    #    ________________
    #  /                 \
    # q -> r -> s -> t -> u

    linked_list_cycle(q)  # True
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")

    a.next = b
    b.next = c
    c.next = d

    # a -> b -> c -> d

    linked_list_cycle(a)  # False
    q = Node("q")
    r = Node("r")
    s = Node("s")
    t = Node("t")
    u = Node("u")

    q.next = r
    r.next = s
    s.next = t
    t.next = u
    u.next = t  # cycle

    #                   __
    #                 /   \
    # q -> r -> s -> t -> u

    linked_list_cycle(q)  # True
    p = Node("p")

    # p

    linked_list_cycle(p)  # False
    linked_list_cycle(None)  # False
