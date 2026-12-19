def compress(s):
    """
    Implement the insert method for the existing class.
    The method should properly add a given value into the heap, maintaining min heap order and height balance.
    Time: O(logn)
    Space: O(n)
    """



if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(12)
    heap.insert(13)
    heap.insert(11)
    heap.insert(4)
    heap.insert(20)
    heap.insert(9)
    heap.insert(22)
    heap.insert(14)

    #
    #               4
    #            /    \
    #          11      9
    #         / \    /  \
    #       13  20  12  22
    #      /
    #    14
    #
    print(heap) # [ 4, 11, 9, 13, 20, 12, 22, 14 ]


    heap = MinHeap()
    heap.insert(12)
    heap.insert(93)
    heap.insert(63)
    heap.insert(16)
    heap.insert(-500)
    heap.insert(21)
    heap.insert(11)
    heap.insert(43)
    heap.insert(-6)
    heap.insert(35)
    heap.insert(15)
    heap.insert(37)
    heap.insert(29)
    heap.insert(-501)
    heap.insert(80)

    #                              -501
    #                      /                \
    #                    -6                -500
    #                 /     \            /       \
    #               12      15          29        11
    #             /  \     /  \       /  \       /  \
    #            93  43   35  16    63   37     21  80
    #
    #
    print(heap) # [ -501, -6, -500, 12, 15, 29, 11, 93, 43, 35, 16, 63, 37, 21, 80 ]
