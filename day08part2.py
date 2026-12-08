from math import ceil, sqrt
import re
from sys import stdin


def parse(s: str) -> tuple[str, int, int]:

    PATTERN = (
        r'Seed: (?P<seed>\w+)\n'
        r'Password start: (?P<start>\d+)\n'
        r'Password length: (?P<length>\d+)'
    )

    REGEX = re.compile(PATTERN)

    m = REGEX.fullmatch(s.strip())

    assert m is not None
    
    seed = m.group('seed')
    start = int(m.group('start'))
    end = int(m.group('length'))

    return seed, start, end


def solve(seed: str, start: int, length: int):

    def backtrace(pos: int) -> str:

        assert pos > 0

        if pos <= len(seed):
            return seed[pos-1]

        n = ceil((-1 + sqrt(1 + 8 * (pos - len(seed)))) / 2)
        p = (len(seed) + (n * (n + 1) // 2)) - pos

        return backtrace(n + p)

    ADD = 100000000000000
    positions = range(start + ADD, start + ADD + length)

    return ''.join(map(backtrace, positions))


if __name__ == '__main__':
    print(solve(*parse(stdin.read())))
    