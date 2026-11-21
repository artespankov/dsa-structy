class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def merge_lists(head_1, head_2):
    """
    Write a function, merge_lists, that takes in the head of two sorted linked lists as arguments.
    The function should merge the two lists together into single sorted linked list.
    The function should return the head of the merged linked list.
    Do this in-place, by mutating the original Nodes.
    You may assume that both input lists are non-empty and contain increasing sorted numbers.
    n = length of list 1
    m = length of list 2
    Time: O(min(n, m))
    Space: O(1)

    """
    a, b = head_1, head_2
    curr = Node(-1)
    while a and b:
        if a.val <= b.val:
            curr.next = a
            a = a.next
        else:
            curr.next = b
            b = b.next
        curr = curr.next
    if a:
        curr.next = a
    else:
        curr.next = b
    return head_1 if head_1.val <= head_2.val else head_2



def merge_lists_rec(head_1, head_2):
    if not head_1 or not head_2:
        return head_1 or head_2
    if head_1.val <= head_2.val:
        nxt = head_1.next
        head_1.next = merge_lists(nxt, head_2)
        return head_1
    else:
        nxt = head_2.next
        head_2.next = merge_lists(head_1, nxt)
        return head_2


if __name__ == "__main__":
    a = Node(5)
    b = Node(7)
    c = Node(10)
    d = Node(12)
    e = Node(20)
    f = Node(28)
    a.next = b
    b.next = c
    c.next = d
    d.next = e
    e.next = f
    # 5 -> 7 -> 10 -> 12 -> 20 -> 28

    q = Node(6)
    r = Node(8)
    s = Node(9)
    t = Node(25)
    q.next = r
    r.next = s
    s.next = t
    # 6 -> 8 -> 9 -> 25

    merge_lists(a, q)
    # 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 12 -> 20 -> 25 -> 28
    a = Node(5)
    b = Node(7)
    c = Node(10)
    d = Node(12)
    e = Node(20)
    f = Node(28)
    a.next = b
    b.next = c
    c.next = d
    d.next = e
    e.next = f
    # 5 -> 7 -> 10 -> 12 -> 20 -> 28

    q = Node(1)
    r = Node(8)
    s = Node(9)
    t = Node(10)
    q.next = r
    r.next = s
    s.next = t
    # 1 -> 8 -> 9 -> 10

    merge_lists(a, q)
    # 1 -> 5 -> 7 -> 8 -> 9 -> 10 -> 10 -> 12 -> 20 -> 28
    h = Node(30)
    # 30

    p = Node(15)
    q = Node(67)
    p.next = q
    # 15 -> 67

    merge_lists(h, p)
    # 15 -> 30 -> 67
