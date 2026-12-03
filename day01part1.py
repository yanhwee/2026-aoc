from sys import stdin
from collections import Counter

def get_input() -> list[int]:
    return [int(line.rstrip('\n')) for line in stdin]

def solve(numbers: list[int]) -> int:
    (a, _), (b, _), (c, _) = Counter(numbers).most_common(3)
    return a * b * c

if __name__ == '__main__':
    print(solve(get_input()))