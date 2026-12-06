from collections import defaultdict, deque


def parse(text: str):

    ret = {}
    
    for line in text.strip().splitlines():

        a, b = line.split('-')

        ret[int(a)] = list(map(int, b.split(',')))

    return ret


def solve(connections: dict[int, list[int]]):

    # 1. create actual adjacency list
    
    adjacency_list = defaultdict(set)

    for node, neighbours in connections.items():

        adjacency_list[node].update(neighbours)

        for n in neighbours:
            adjacency_list[n].add(node)


    # 2. trace delta from node 2026 to nodes 1, 2

    frontier = deque()
    delta = {}

    assert len(adjacency_list[2026]) == 4

    a, b, c, d = adjacency_list[2026]

    north = a

    south = None
    if not (adjacency_list[a] & adjacency_list[b]):
        south = b
    elif not (adjacency_list[a] & adjacency_list[c]):
        south = c
        b, c = c, b
    else:
        south = d
        b, d = d, b

    west = c
    east = d

    # xy coordinates
    delta[north] = (0, 1)
    delta[south] = (0, -1)
    delta[east] = (-1, 0)
    delta[west] = (1, 0)

    frontier.extend([north, south, east, west])

    while 1 not in delta and 2 not in delta:

        node = frontier.popleft()

        pass

    # too lazy to finish