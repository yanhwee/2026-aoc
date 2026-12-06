from collections import defaultdict
from sys import stdin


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

    # 2. find a corner first

    corner = next(node for node in adjacency_list
                  if len(adjacency_list[node]) == 2)

    # 3. move diagonally

    a = corner
    b, c = adjacency_list[a]

    diagonals = [a]

    while True:

        d, e = adjacency_list[b] & adjacency_list[c]

        a = d if a != d else e

        diagonals.append(a)

        if len(adjacency_list[a]) == 2: # if is corner
            break

        b, c = adjacency_list[a] - { b, c }

    return diagonals[len(diagonals) // 2]


if __name__ == '__main__':
    print(solve(parse(stdin.read())))