from sys import stdin
from collections import Counter
import heapq
from operator import itemgetter

def get_input() -> list[int]:
    return [int(line.rstrip('\n')) for line in stdin]

def solve(numbers: list[int]) -> int:
    counter = Counter(numbers).items()
    (a, _), (b, _), (c, _) = heapq.nsmallest(3, counter, key=itemgetter(1))
    return a * b * c

if __name__ == '__main__':
    print(solve(get_input()))