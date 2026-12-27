class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def linked_palindrome(head):
    """
    Write a function, linked_palindrome, that takes in the head of a linked list as an argument.
    The function should return a boolean indicating whether or not the linked list is a palindrome.
    A palindrome is a sequence that is the same both forwards and backwards.
    n = number of nodes
    Time: O(n)
    Space: O(1)
    """

    # simple BF. Time: O(n) Space: O(n)
    # l = []
    # curr = head
    # while curr:
    #     l.append(curr.val)
    #     curr = curr.next
    # return l == l[::-1]

    f = s = head
    while f and f.next:
        f = f.next.next
        s = s.next

    prev, curr = None, s
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    l, r = head, prev
    while r:
        if r.val != l.val:
            return False
        l = l.next
        r = r.next
    return True


if __name__ == "__main__":
    a = Node(3)
    b = Node(2)
    c = Node(7)
    d = Node(7)
    e = Node(2)
    f = Node(3)

    a.next = b
    b.next = c
    c.next = d
    d.next = e
    e.next = f

    # 3 -> 2 -> 7 -> 7 -> 2 -> 3
    linked_palindrome(a)  # True
    a = Node(3)
    b = Node(2)
    c = Node(4)

    a.next = b
    b.next = c

    # 3 -> 2 -> 4
    linked_palindrome(a)  # False
    a = Node(3)
    b = Node(2)
    c = Node(3)

    a.next = b
    b.next = c

    # 3 -> 2 -> 3
    linked_palindrome(a)  # True
    a = Node(0)
    b = Node(1)
    c = Node(0)
    d = Node(1)
    e = Node(0)

    a.next = b
    b.next = c
    c.next = d
    d.next = e

    # 0 -> 1 -> 0 -> 1 -> 0
    linked_palindrome(a)  # True
    a = Node(0)
    b = Node(1)
    c = Node(0)
    d = Node(1)
    e = Node(1)

    a.next = b
    b.next = c
    c.next = d
    d.next = e

    # 0 -> 1 -> 0 -> 1 -> 1
    linked_palindrome(a)  # False
    a = Node(5)

    # 5
    linked_palindrome(a)  # True
    linked_palindrome(None)  # True
