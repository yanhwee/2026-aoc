from dataclasses import dataclass
import re
from sys import stdin
import sys

@dataclass(frozen=True)
class Append:
    value: int

@dataclass(frozen=True)
class Multiply:
    value: int

@dataclass(frozen=True)
class Divide:
    value: int

@dataclass(frozen=True)
class Replace:
    src: int
    dest: int

@dataclass(frozen=True)
class Octal:
    pass

@dataclass(frozen=True)
class Backspace:
    pass

type Button = Append | Multiply | Divide | Replace | Octal | Backspace

BUTTON_PATTERNS = [
    r'(?P<Append>\[(?P<append_value>\d)\])',
    r'(?P<Multiply>\[\*(?P<multiply_value>\d)\])',
    r'(?P<Divide>\[/(?P<divide_value>\d)\])',
    r'(?P<Replace>\[(?P<replace_src>\d)->(?P<replace_dest>\d)\])',
    r'(?P<Octal>\[oct\])',
    r'(?P<Backspace>\[bksp\])',
]

BUTTON_REGEX = re.compile('|'.join(BUTTON_PATTERNS))

def parse_button(s: str) -> Button:

    m = BUTTON_REGEX.fullmatch(s)

    assert m is not None

    match m.lastgroup:
        case 'Append':
            return Append(int(m['append_value']))
        case 'Multiply':
            return Multiply(int(m['multiply_value']))
        case 'Divide':
            return Divide(int(m['divide_value']))
        case 'Replace':
            return Replace(int(m['replace_src']), int(m['replace_dest']))
        case 'Octal':
            return Octal()
        case 'Backspace':
            return Backspace()

    raise RuntimeError

def parse(s: str) -> list[Button]:
    return list(map(parse_button, s.strip().split(' ')))

def apply_button(button: Button, num: int) -> int:

    match button:
        case Append(value):
            return num * 10 + value
        case Multiply(value):
            return num * value
        case Divide(value):
            return num // value
        case Replace(src, dest):
            return int(str(num).replace(str(src), str(dest)))
        case Octal():
            return int(oct(num)[2:])
        case Backspace():
            return num // 10

def solve(buttons: list[Button]):

    reachable = set()

    def search(num: int):

        if num > 9999:
            return

        if num in reachable:
            return

        reachable.add(num)

        for button in buttons:
            search(apply_button(button, num))

    search(0)

    return sum(reachable)


if __name__ == '__main__':
    
    sys.setrecursionlimit(5000)

    print(solve(parse(stdin.read())))
