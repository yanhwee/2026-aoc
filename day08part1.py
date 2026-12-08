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

    password = list(seed)

    i = 1

    while len(password) < start + length - 1:

        password.extend(password[i-1:i-1+i][::-1])

        i += 1

    return ''.join(password[start-1:start-1+length])


if __name__ == '__main__':
    print(solve(*parse(stdin.read())))
    