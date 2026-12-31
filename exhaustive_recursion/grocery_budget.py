def grocery_budget(grocery_list, budget):
    """
    Write a function, grocery_budget, that takes in grocery_list and a number budget.
    Every item in grocery_list is a pair containing the item name and price.
    Your function should return all possible ways to purchase items without spending more than the given budget.
    The order of the items in the return value does not matter.
    You cannot purchase an item more than once. You do not have to spend the budget fully.
    n = # of groceries
    Time: ~O(2^n)
    Space: ~O(2^n)
    """
    curr = []
    ans = []

    def comb(i, budget_):
        if budget_ < 0:
            return
        if i >= len(grocery_list):
            if budget_ >= 0:
                ans.append(curr[:])
            return
        item, price = grocery_list[i]
        curr.append(item)
        comb(i + 1, budget_ - price)
        curr.pop()
        comb(i + 1, budget_)

    comb(0, budget)
    return ans

    # if budget < 0:
    #     return []

    # if not grocery_list:
    #     return [[]]

    # all_lists = []

    # current_item_name, current_item_price = grocery_list[0]
    # for list_with_current_item in grocery_budget(
    #     grocery_list[1:], budget - current_item_price
    # ):
    #     list_with_current_item.append(current_item_name)
    #     all_lists.append(list_with_current_item)

    # lists_without_current_item = grocery_budget(grocery_list[1:], budget)
    # all_lists += lists_without_current_item

    # return all_lists


if __name__ == "__main__":
    grocery_budget([("eggs", 5), ("milk", 3), ("butter", 3)], 7)  # ->
    # [
    #   [ 'eggs' ],
    #   [ 'butter', 'milk' ],
    #   [ 'milk' ],
    #   [ 'butter' ],
    #   []
    # ]
    grocery_budget([("eggs", 5), ("milk", 3), ("butter", 3)], 7)  # ->
    # [
    #   [ 'eggs' ],
    #   [ 'butter', 'milk' ],
    #   [ 'milk' ],
    #   [ 'butter' ],
    #   []
    # ]
    grocery_budget([("eggs", 5), ("milk", 3), ("butter", 3), ("garlic", 1)], 7)  # ->
    # [
    #   [ 'garlic', 'eggs' ],
    #   [ 'eggs' ],
    #   [ 'garlic', 'butter', 'milk' ],
    #   [ 'butter', 'milk' ],
    #   [ 'garlic', 'milk' ],
    #   [ 'milk' ],
    #   [ 'garlic', 'butter' ],
    #   [ 'butter' ],
    #   [ 'garlic' ],
    #   []
    # ]
    grocery_budget(
        [("salt", 1), ("apples", 5), ("tofu", 7), ("chicken", 4), ("salmon", 10)], 9
    )  # ->
    # [
    #   [ 'salt', 'apples' ],
    #   [ 'chicken', 'apples' ],
    #   [ 'apples' ],
    #   [ 'salt', 'tofu' ],
    #   [ 'tofu' ],
    #   [ 'chicken', 'salt' ],
    #   [ 'salt' ],
    #   [ 'chicken' ],
    #   []
    # ]
    grocery_budget(
        [
            ("apples", 5),
            ("tofu", 7),
            ("salt", 1),
            ("chicken", 4),
            ("salmon", 10),
            ("thyme", 2),
        ],
        12,
    )  # ->
    # [
    #   [ 'tofu', 'apples' ],
    #   [ 'thyme', 'chicken', 'salt', 'apples' ],
    #   [ 'chicken', 'salt', 'apples' ],
    #   [ 'thyme', 'salt', 'apples' ],
    #   [ 'salt', 'apples' ],
    #   [ 'thyme', 'chicken', 'apples' ],
    #   [ 'chicken', 'apples' ],
    #   [ 'thyme', 'apples' ],
    #   [ 'apples' ],
    #   [ 'chicken', 'salt', 'tofu' ],
    #   [ 'thyme', 'salt', 'tofu' ],
    #   [ 'salt', 'tofu' ],
    #   [ 'chicken', 'tofu' ],
    #   [ 'thyme', 'tofu' ],
    #   [ 'tofu' ],
    #   [ 'thyme', 'chicken', 'salt' ],
    #   [ 'chicken', 'salt' ],
    #   [ 'salmon', 'salt' ],
    #   [ 'thyme', 'salt' ],
    #   [ 'salt' ],
    #   [ 'thyme', 'chicken' ],
    #   [ 'chicken' ],
    #   [ 'thyme', 'salmon' ],
    #   [ 'salmon' ],
    #   [ 'thyme' ],
    #   []
    # ]
