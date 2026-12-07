from dataclasses import dataclass
from functools import cache
import re
from sys import stdin


@dataclass(frozen=True)
class IsAt:
    name: str
    x: int
    y: int

@dataclass(frozen=True)
class IsFrom:
    name: str
    origin: str
    dx: int
    dy: int

@dataclass(frozen=True)
class IsBetween:
    name: str
    loc1: str
    loc2: str

type IsLocated = IsAt | IsFrom | IsBetween


def parse_line(s: str) -> IsLocated:

    PATTERNS = [
        r'(?P<IsAt>(?P<name>\w+) is at (?P<x>\d+),(?P<y>\d+))',
        r'(?P<IsFrom>(?P<dest>\w+) is (?P<dx>[+-]?\d+),(?P<dy>[+-]?\d+) from (?P<src>\w+))',
        r'(?P<IsBetween>(?P<target>\w+) is between (?P<left>\w+) and (?P<right>\w+))'
    ]

    REGEX = re.compile('|'.join(PATTERNS))

    m = REGEX.fullmatch(s)

    assert m is not None

    match m.lastgroup:
        case 'IsAt':
            name = m.group('name')
            x = int(m.group('x'))
            y = int(m.group('y'))
            return IsAt(name, x, y)
        case 'IsFrom':
            name = m.group('dest')
            origin = m.group('src')
            dx = int(m.group('dx'))
            dy = int(m.group('dy'))
            return IsFrom(name, origin, dx, dy)
        case 'IsBetween':
            name = m.group('target')
            loc1 = m.group('left')
            loc2 = m.group('right')
            return IsBetween(name, loc1, loc2)

    raise RuntimeError


def parse(s: str) -> list[IsLocated]:

    return list(map(parse_line, s.strip().splitlines()))


def solve(instructions: list[IsLocated]) -> tuple[int, int]:

    lookup = { x.name: x for x in instructions }

    @cache
    def get_coords(location: str) -> tuple[int, int]:

        instruction = lookup[location]

        match instruction:

            case IsAt(_, x, y):

                return x, y
            
            case IsFrom(_, origin, dx, dy):

                x, y = get_coords(origin)

                return x + dx, y + dy

            case IsBetween(_, loc1, loc2):

                x1, y1 = get_coords(loc1)
                x2, y2 = get_coords(loc2)

                return (x1 + x2) // 2, (y1 + y2) // 2

    return get_coords('SHOVEL')


if __name__ == '__main__':

    print(solve(parse(stdin.read())))