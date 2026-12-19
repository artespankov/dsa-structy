class Node:
  def __init__(self, val):
    self.val = val
    self.left = None
    self.right = None


# class Node:
#   def __init__(self, val):
#     self.val = val
#     self.left = None
#     self.right = None

def binary_search_tree_includes(root, target):
    """
     Write a function, is_binary_search_tree, that takes in the root of a binary tree.
     The function should return a boolean indicating whether or not the tree satisfies the binary search tree property.
     A Binary Search Tree is a binary tree where all values within a node's left subtree are smaller than the node's value and all values in a node's right subtree are greater than the node's value.

    Worst Case
        Time: O(n)
        Space: O(n)
    Best Case (balanced-tree)
        Time: O(log(n))
        Space: O(log(n))
     """

    # if not root: return False
    # if root.val == target: return True

    # if target > root.val:
    #     return binary_search_tree_includes(root.right, target)

    # if target < root.val:
    #      return binary_search_tree_includes(root.left, target)

    #2 binary search iterative
    curr = root
    while curr:
        if target > curr.val:
            curr = curr.right
        elif target < curr.val:
            curr = curr.left
        else:
            return True
    return False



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
    binary_search_tree_includes(a, 9) # -> True
    binary_search_tree_includes(a, 15) # -> False
    binary_search_tree_includes(a, 15) # -> False
    binary_search_tree_includes(a, 12) # -> True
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
# ----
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
    binary_search_tree_includes(q, 55) # -> False
    binary_search_tree_includes(q, 47) # -> True
    binary_search_tree_includes(q, 49) # -> False
    binary_search_tree_includes(q, 70) # -> True
    binary_search_tree_includes(q, 100) # -> False
