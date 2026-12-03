from sys import stdin
from itertools import pairwise, starmap

def get_input() -> str:
    return stdin.read().strip()

def solve(str):

    CHARS = ['r', 'o', 'y', 'g', 'b', 'v']
    chars = { c: i for i, c in enumerate(CHARS) }

    def distance(x: str, y: str):
        dist = chars[y] - chars[x]
        if dist <= 0:
            dist += 6
        return dist

    return sum(starmap(distance, pairwise(str)), start=chars[str[0]])

if __name__ == '__main__':
    print(solve(get_input()))