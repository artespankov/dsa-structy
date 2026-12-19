class Node:
  def __init__(self, val):
    self.val = val
    self.left = None
    self.right = None


def is_binary_search_tree(root):
    """
    Write a function, is_binary_search_tree, that takes in the root of a binary tree.
    The function should return a boolean indicating whether or not the tree satisfies the binary search tree property.
    A Binary Search Tree is a binary tree where all values within a node's left subtree are smaller than the node's value and all values in a node's right subtree are greater than the node's value.
        Time: O(n)
        Space: O(n)
    """

    # def is_valid_bst(root, minn, maxx):
    #     if not root: return True
    #     return (
    #         minn < root.val < maxx
    #         and is_valid_bst(root.left, minn, root.val)
    #         and is_valid_bst(root.right, root.val, maxx)
    #     )
    # return is_valid_bst(root, float('-inf'), float('inf'))
    # left - smaller than root
    # rgith - bigger than root



    #2: Inorder traversal, save values to list, check if sorted
    tree_list = []
    def inorder(root):
        if not root:
            return
        inorder(root.left)
        tree_list.append(root.val)
        inorder(root.right)

    inorder(root)

    for i in range(len(tree_list) - 1):
        if tree_list[i] > tree_list[i + 1]:
            return False
    return True



if __name__ == "__main__":
    a = Node(12)
    b = Node(5)
    c = Node(18)
    d = Node(3)
    e = Node(9)
    f = Node(19)

    a.left = b
    a.right = c
    b.left = d
    b.right = e
    c.right = f

    #      12
    #    /   \
    #   5     18
    #  / \     \
    # 3   9     19

    is_binary_search_tree(a)  # -> True

    a = Node(12)
    b = Node(5)
    c = Node(18)
    d = Node(3)
    e = Node(9)
    f = Node(19)

    a.left = b
    a.right = c
    b.left = d
    b.right = e
    c.right = f

    #      12
    #    /   \
    #   5     18
    #  / \     \
    # 3   9     19

    is_binary_search_tree(a) # -> True
    a = Node(12)
    b = Node(5)
    c = Node(15)
    d = Node(3)
    e = Node(9)
    f = Node(19)

    a.left = b
    a.right = c
    b.left = d
    b.right = e
    c.right = f

    #      12
    #    /   \
    #   5     15
    #  / \     \
    # 3   9     19

    is_binary_search_tree(a) # -> True
    a = Node(12)
    b = Node(5)
    c = Node(10)
    d = Node(3)
    e = Node(9)
    f = Node(19)

    a.left = b
    a.right = c
    b.left = d
    b.right = e
    c.right = f

    #      12
    #    /   \
    #   5     10
    #  / \     \
    # 3   9     19

    is_binary_search_tree(a) # -> False
    q = Node(54)
    r = Node(42)
    s = Node(70)
    t = Node(31)
    u = Node(50)
    v = Node(72)
    w = Node(47)
    x = Node(90)

    q.left = r
    q.right = s
    r.left = t
    r.right = u
    s.right = v
    u.left = w
    v.right = x

    #       54
    #     /    \
    #    42     70
    #   / \      \
    # 31   50     72
    #     /        \
    #    47         90

    is_binary_search_tree(q) # -> True
    a = Node(12)
    b = Node(5)
    c = Node(10)
    d = Node(8)
    e = Node(9)
    f = Node(19)

    a.left = b
    a.right = c
    b.left = d
    b.right = e
    c.right = f

    #      12
    #    /   \
    #   5     10
    #  / \     \
    # 8   9     19

    is_binary_search_tree(a) # -> False




