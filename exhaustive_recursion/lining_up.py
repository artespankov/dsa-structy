def lining_up(people, capacity):
    """
    Write a function, lining_up, that takes in a list of people and a capacity number.
    We need to add people to the waitlist for a popular restaurant, but space is limited.
    The function should return a 2D list containing all the possible orders by which the people can line up.
    A valid line must be filled up exactly to the capacity.
    n = # of people
    k = capacity
    Time: ~O(n! / (n - k)!)
    Space: ~O(n! / (n - k)!)
    """

    if capacity > len(people):
        return []

    if capacity == 0:
        return [[]]

    all_lines = []

    current_person = people[0]
    remaining_people = people[1:]

    for line in lining_up(remaining_people, capacity - 1):
        for i in range(0, len(line) + 1):
            line_with_current = [*line[:i], current_person, *line[i:]]
            all_lines.append(line_with_current)

    for line_without_current in lining_up(remaining_people, capacity):
        all_lines.append(line_without_current)

    return all_lines

    # BACKTRACKING
    # ans = []
    # def line(ppl, curr):
    #     if len(curr) == capacity:
    #         ans.append(curr[:])
    #         return
    #     if len(people) == 0:
    #         return
    #     for i in range(len(ppl)):
    #         curr.append(ppl[i])
    #         line(ppl[:i] + ppl[i + 1 :], curr)
    #         curr.pop()
    # line(people, [])
    # return ans


if __name__ == "__main__":
    lining_up(["jason", "jen", "cody", "vicky"], 3)  # ->
    # [
    #   [ 'jason', 'jen', 'cody' ],
    #   [ 'jen', 'jason', 'cody' ],
    #   [ 'jen', 'cody', 'jason' ],
    #   [ 'jason', 'cody', 'jen' ],
    #   [ 'cody', 'jason', 'jen' ],
    #   [ 'cody', 'jen', 'jason' ],
    #   [ 'jason', 'jen', 'vicky' ],
    #   [ 'jen', 'jason', 'vicky' ],
    #   [ 'jen', 'vicky', 'jason' ],
    #   [ 'jason', 'vicky', 'jen' ],
    #   [ 'vicky', 'jason', 'jen' ],
    #   [ 'vicky', 'jen', 'jason' ],
    #   [ 'jason', 'cody', 'vicky' ],
    #   [ 'cody', 'jason', 'vicky' ],
    #   [ 'cody', 'vicky', 'jason' ],
    #   [ 'jason', 'vicky', 'cody' ],
    #   [ 'vicky', 'jason', 'cody' ],
    #   [ 'vicky', 'cody', 'jason' ],
    #   [ 'jen', 'cody', 'vicky' ],
    #   [ 'cody', 'jen', 'vicky' ],
    #   [ 'cody', 'vicky', 'jen' ],
    #   [ 'jen', 'vicky', 'cody' ],
    #   [ 'vicky', 'jen', 'cody' ],
    #   [ 'vicky', 'cody', 'jen' ]
    # ]
    lining_up(["autumn", "anj", "aud"], 2)  # ->
    # [
    #   [ 'autumn', 'anj' ],
    #   [ 'anj', 'autumn' ],
    #   [ 'autumn', 'aud' ],
    #   [ 'aud', 'autumn' ],
    #   [ 'anj', 'aud' ],
    #   [ 'aud', 'anj' ]
    # ]
    lining_up(["anj", "aud"], 2)  # ->
    # [
    #   [ 'anj', 'aud' ],
    #   [ 'aud', 'anj' ]
    # ]
    lining_up(["anj", "aud"], 1)  # ->
    # [
    #   [ 'anj' ],
    #   [ 'aud' ]
    # ]
