class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def add_lists(head_1, head_2):
    """
    Write a function, add_lists, that takes in the head of two linked lists, each representing a number.
    The nodes of the linked lists contain digits as values. The nodes in the input lists are reversed;
    this means that the least significant digit of the number is the head. The function should return the head of a new linked listed representing the sum of the input lists. The output list should have its digits reversed as well.
    You must do this by traversing through the linked lists once.
    Say we wanted to compute 621 + 354 normally. The sum is 975:
      621
    + 354
    -----
      975
    Then, the reversed linked list format of this problem would appear as:
       1 -> 2 -> 6
    +  4 -> 5 -> 3
    --------------
       5 -> 7 -> 9

    n = length of list 1
    m = length of list 2
    Time: O(max(n, m))
    Space: O(max(n, m))
    """
    carry = 0
    curr = dummy = Node(None)
    while head_1 or head_2 or carry:
        v1 = head_1.val if head_1 else 0
        v2 = head_2.val if head_2 else 0
        summ = v1 + v2 + carry
        carry, val = divmod(summ, 10)
        curr.next = Node(val)
        head_1 = head_1.next if head_1 else None
        head_2 = head_2.next if head_2 else None
        curr = curr.next
    return dummy.next

    # alternative
    dummy_head = Node(None)
    tail = dummy_head
    carry = 0
    current_1 = head_1
    current_2 = head_2
    while current_1 is not None or current_2 is not None or carry == 1:
        val_1 = 0 if current_1 is None else current_1.val
        val_2 = 0 if current_2 is None else current_2.val
        sum = val_1 + val_2 + carry
        carry = 1 if sum > 9 else 0
        digit = sum % 10
        tail.next = Node(digit)
        tail = tail.next
        if current_1 is not None:
            current_1 = current_1.next
        if current_2 is not None:
            current_2 = current_2.next
    return dummy_head.next


if __name__ == "__main__":
    #   621
    # + 354
    # -----
    #   975

    a1 = Node(1)
    a2 = Node(2)
    a3 = Node(6)
    a1.next = a2
    a2.next = a3
    # 1 -> 2 -> 6

    b1 = Node(4)
    b2 = Node(5)
    b3 = Node(3)
    b1.next = b2
    b2.next = b3
    # 4 -> 5 -> 3

    add_lists(a1, b1)
    # 5 -> 7 -> 9
    #  7541
    # +  32
    # -----
    #  7573

    a1 = Node(1)
    a2 = Node(4)
    a3 = Node(5)
    a4 = Node(7)
    a1.next = a2
    a2.next = a3
    a3.next = a4
    # 1 -> 4 -> 5 -> 7

    b1 = Node(2)
    b2 = Node(3)
    b1.next = b2
    # 2 -> 3

    add_lists(a1, b1)
    # 3 -> 7 -> 5 -> 7
    #   39
    # + 47
    # ----
    #   86

    a1 = Node(9)
    a2 = Node(3)
    a1.next = a2
    # 9 -> 3

    b1 = Node(7)
    b2 = Node(4)
    b1.next = b2
    # 7 -> 4

    add_lists(a1, b1)
    # 6 -> 8
    #   89
    # + 47
    # ----
    #  136

    a1 = Node(9)
    a2 = Node(8)
    a1.next = a2
    # 9 -> 8

    b1 = Node(7)
    b2 = Node(4)
    b1.next = b2
    # 7 -> 4

    add_lists(a1, b1)
    # 6 -> 3 -> 1
    #   999
    #  +  6
    #  ----
    #  1005

    a1 = Node(9)
    a2 = Node(9)
    a3 = Node(9)
    a1.next = a2
    a2.next = a3
    # 9 -> 9 -> 9

    b1 = Node(6)
    # 6

    add_lists(a1, b1)
    # 5 -> 0 -> 0 -> 1
