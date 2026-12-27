# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
def prereqs_possible(num_courses, prereqs):
    """
    Write a function, prereqs_possible, that takes in a number of courses (n) and prerequisites as arguments.
    Courses have ids ranging from 0 through n - 1. A single prerequisite of (A, B) means that course A must be taken
    before course B.
    The function should return a boolean indicating whether or not it is possible to complete all courses.
    p = # prereqs
    n = # courses
    Time: O(n + p)
    Space: O(n + p)
    """

    graph = {}
    for req, c in prereqs:
        if c not in graph:
            graph[c] = []
        graph[c].append(req)

    unvisited = 0
    visited = 2
    visiting = 1

    state = [unvisited] * num_courses

    def has_cycle(c):
        if state[c] == visiting:
            return True
        if state[c] == visited:
            return False
        state[c] = visiting
        for req in graph.get(c, []):
            if has_cycle(req):
                return True
        state[c] = visited
        return False

    for course in range(num_courses):
        if has_cycle(course):
            return False
    return True

    # white-black-grey coloring
    # graph = build_graph(num_courses, prereqs)
    # visiting = set()
    # visited = set()
    # for node in range(0, num_courses):
    #     if has_cycle(graph, node, visiting, visited):
    #         return False
    # return True

    # def has_cycle(graph, node, visiting, visited):
    #     if node in visited:
    #         return False
    #     if node in visiting:
    #         return True
    #     visiting.add(node)
    #     for neighbor in graph[node]:
    #         if has_cycle(graph, neighbor, visiting, visited):
    #             return True
    #     visiting.remove(node)
    #     visited.add(node)
    #     return False

    # def build_graph(num_courses, prereqs):
    #     graph = {}

    #     for i in range(0, num_courses):
    #         graph[i] = []

    #     for prereq in prereqs:
    #         a, b = prereq
    #         graph[a].append(b)

    #     return graph


if __name__ == "__main__":
    numCourses = 6
    prereqs = [
        (0, 1),
        (2, 3),
        (0, 2),
        (1, 3),
        (4, 5),
    ]
    prereqs_possible(numCourses, prereqs)  # -> True
    numCourses = 6
    prereqs = [
        (0, 1),
        (2, 3),
        (0, 2),
        (1, 3),
        (4, 5),
        (3, 0),
    ]
    prereqs_possible(numCourses, prereqs)  # -> False
    numCourses = 5
    prereqs = [
        (2, 4),
        (1, 0),
        (0, 2),
        (0, 4),
    ]
    prereqs_possible(numCourses, prereqs)  # -> True

    numCourses = 6
    prereqs = [
        (2, 4),
        (1, 0),
        (0, 2),
        (0, 4),
        (5, 3),
        (3, 5),
    ]
    prereqs_possible(numCourses, prereqs)  # -> False
    numCourses = 8
    prereqs = [
        (1, 0),
        (0, 6),
        (2, 0),
        (0, 5),
        (3, 7),
        (4, 3),
    ]
    prereqs_possible(numCourses, prereqs)  # -> True
    numCourses = 8
    prereqs = [
        (1, 0),
        (0, 6),
        (2, 0),
        (0, 5),
        (3, 7),
        (7, 4),
        (4, 3),
    ]
    prereqs_possible(numCourses, prereqs)  # -> False
    numCourses = 42
    prereqs = [(6, 36)]
    prereqs_possible(numCourses, prereqs)  # -> True
