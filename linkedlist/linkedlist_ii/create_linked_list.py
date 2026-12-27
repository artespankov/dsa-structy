class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def create_linked_list(values):
    """
    Write a function, create_linked_list, that takes in a list of values as an argument.
    The function should create a linked list containing each item of the list as the values of the nodes.
    The function should return the head of the linked list.
    n = length of values
    Time: O(n)
    Space: O(n)
    """
    curr = dummy = Node(None)
    for n in values:
        curr.next = Node(n)
        curr = curr.next
    return dummy.next


# def create_linked_list_rec(values):
#     if not values:
#         return None
#     node = Node(values[0])
#     node.next = create_linked_list(values[1:])
#     return node


def create_linked_list_rec2(values, i=0):
    if i == len(values):
        return None
    node = Node(values[i])
    node.next = create_linked_list_rec2(values, i + 1)
    return node


if __name__ == "__main__":
    create_linked_list(["h", "e", "y"])
    # h -> e -> y
    create_linked_list([1, 7, 1, 8])
    # 1 -> 7 -> 1 -> 8
    create_linked_list(["a"])
    # a
    create_linked_list([])
    # null
