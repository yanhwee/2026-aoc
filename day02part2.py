from sys import stdin
from itertools import pairwise, starmap

def get_input() -> str:
    return stdin.read().strip()


def solve(seq: str) -> int:

    CHARS = ['r', 'o', 'y', 'g', 'b', 'v']
    chars = { c: i for i, c in enumerate(CHARS) }
    rotate_chars = [CHARS[0], *CHARS[:0:-1]]
    
    def distance(x: str, y: str):
        dist = chars[y] - chars[x]
        if dist <= 0:
            dist += 6
        return dist
    
    present = set(seq)
    present_rotate_chars = [c for c in rotate_chars if c in present]
    pairs = pairwise(present_rotate_chars)
    diff_cost = sum(starmap(distance, pairs))
    same_cost = (len(seq) - len(present)) * 6

    return diff_cost + same_cost + distance('r', present_rotate_chars[0])

if __name__ == '__main__':
    print(solve(get_input()))