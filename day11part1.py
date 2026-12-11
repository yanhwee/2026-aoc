from dataclasses import dataclass
import re
from sys import stdin
from typing import Optional


@dataclass(frozen=True)
class LeftAdd:
    value: int

@dataclass(frozen=True)
class RightAdd:
    value: int

@dataclass(frozen=True)
class LeftSub:
    value: int

@dataclass(frozen=True)
class RightSub:
    value: int

@dataclass(frozen=True)
class GreaterThan:
    value: int

@dataclass(frozen=True)
class LessThan:
    value: int

type Operation = LeftAdd | RightAdd | LeftSub | RightSub
type Condition = GreaterThan | LessThan

@dataclass(frozen=True)
class Instruction:
    operation: Operation
    condition: Optional[Condition]

OPERATION_PATTERNS = [
    r'(?P<left_add>(?P<left_add_value>-?\d+) \+ acc)',
    r'(?P<right_add>acc \+ (?P<right_add_value>-?\d+))',
    r'(?P<left_sub>(?P<left_sub_value>-?\d+) - acc)',
    r'(?P<right_sub>acc - (?P<right_sub_value>-?\d+))',
]

CONDITION_PATTERNS = [
    r'(?P<greater_than>acc > (?P<greater_than_value>-?\d+))',
    r'(?P<less_than>acc < (?P<less_than_value>-?\d+))',
]

REGEX = re.compile(
    'acc = '
    '(' + '|'.join(OPERATION_PATTERNS) + ')'
    '( if (' + '|'.join(CONDITION_PATTERNS) + '))?'
)

def parse_line(s: str) -> Instruction:

    m = REGEX.fullmatch(s)
    assert m is not None

    operation = (
        LeftAdd(int(m.group('left_add_value'))) if m.group('left_add_value') else
        RightAdd(int(m.group('right_add_value'))) if m.group('right_add_value') else
        LeftSub(int(m.group('left_sub_value'))) if m.group('left_sub_value') else
        RightSub(int(m.group('right_sub_value'))) if m.group('right_sub_value') else
        None)
    assert operation is not None

    condition = (
        GreaterThan(int(m.group('greater_than_value'))) if m.group('greater_than_value') else
        LessThan(int(m.group('less_than_value'))) if m.group('less_than_value') else
        None
    )

    return Instruction(operation, condition)

def parse(s: str) -> list[Instruction]:

    return list(map(parse_line, s.strip().splitlines()))

def apply_instruction(instruction: Instruction, acc: int) -> int:

    match instruction.condition:
        case GreaterThan(value):
            if not acc > value:
                return acc
        case LessThan(value):
            if not acc < value:
                return acc

    match instruction.operation:
        case LeftAdd(value):
            return value + acc
        case RightAdd(value):
            return acc + value
        case LeftSub(value):
            return value - acc
        case RightSub(value):
            return acc - value

def solve(instructions: list[Instruction]) -> int:

    acc = 2026
    for instruction in instructions:
        acc = apply_instruction(instruction, acc)

    return acc

if __name__ == '__main__':

    print(solve(parse(stdin.read())))
