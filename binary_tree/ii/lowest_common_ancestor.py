class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def all_tree_paths(root):
    """
    Write a function, lowest_common_ancestor, that takes in the root of a binary tree and two values.
    The function should return the value of the lowest common ancestor of the two values in the tree.
    You may assume that the tree values are unique and the tree is non-empty.
    Note that a node may be considered an ancestor of itself
    """
    if not root:
        return []
    paths = []
    s = [(root, [root.val])]

    while s:
        curr, path = s.pop()
        if curr.right is None and curr.left is None:
            paths.append(path)

        if curr.left:
            s.append((curr.left, path[:] + [curr.left.val]))

        if curr.right:
            s.append((curr.right, path[:] + [curr.right.val]))

    return paths


if __name__ == "__main__":
a = Node('a')
b = Node('b')
c = Node('c')
d = Node('d')
e = Node('e')
f = Node('f')
g = Node('g')
h = Node('h')

a.left = b
a.right = c
b.left = d
b.right = e
c.right = f
e.left = g
e.right = h

#      a
#    /    \
#   b      c
#  / \      \
# d   e      f
#    / \
#    g  h


lowest_common_ancestor(a, 'd', 'h') # b
lowest_common_ancestor(a, 'd', 'g') # b
lowest_common_ancestor(a, 'g', 'c') # a
lowest_common_ancestor(a, 'b', 'g') # b
lowest_common_ancestor(a, 'f', 'c') # c

l = Node('l')
m = Node('m')
n = Node('n')
o = Node('o')
p = Node('p')
q = Node('q')
r = Node('r')
s = Node('s')
t = Node('t')

l.left = m
l.right = n
n.left = o
n.right = p
o.left = q
o.right = r
p.left = s
p.right = t

#        l
#     /     \
#    m       n
#         /    \
#         o     p
#        / \   / \
#       q   r s   t
lowest_common_ancestor(l, 'r', 'p') # n
lowest_common_ancestor(l, 'm', 'o') # l
lowest_common_ancestor(l, 't', 'q') # n
lowest_common_ancestor(l, 's', 'p') # p



