from dataclasses import dataclass
from functools import partial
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

def apply_condition(condition: Condition, x: int) -> bool:

    match condition:
        case GreaterThan(value):
            return x > value
        case LessThan(value):
            return x < value

def apply_operation_inverse(operation: Operation, y: int) -> int:

    match operation:
        case LeftAdd(value):
            return y - value
        case RightAdd(value):
            return y - value
        case LeftSub(value):
            # y = value - x -> x = value - y
            return value - y
        case RightSub(value):
            # y = x - value -> x = y + value
            return y + value

# def deduce_from_instruction(instruction: Instruction, y: int) -> frozenset[int]:

#     f_ = partial(apply_operation_inverse, instruction.operation)

#     if instruction.condition is None:
#         return frozenset([f_(y)])

#     p = partial(apply_condition, instruction.condition)

#     x = f_(y)

#     return ((frozenset([x]) if p(x) else frozenset()) |
#             (frozenset([y]) if not p(y) else frozenset()))

def solve(instructions: list[Instruction]) -> int:

    ys = set([2026])

    for i, instruction in enumerate(instructions[::-1]):

        print(i, len(ys))

        # ys = frozenset().union(*(deduce_from_instruction(instruction, y) for y in ys))
        # too slow, inlining it instead

        operation = instruction.operation
        condition = instruction.condition

        if condition is None:
            ys = { apply_operation_inverse(operation, y) for y in ys }
            continue

        xs = set()
        for y in ys:
            x = apply_operation_inverse(instruction.operation, y)
            if apply_condition(condition, x):
                xs.add(x)
            if not apply_condition(condition, y):
                xs.add(y)

        ys = xs

    return len(ys)

example = '''
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
'''

if __name__ == '__main__':

    print(solve(parse(example)))

'''
unfortunately it's still too slow to be solved.
gemini says to use an interval-based approach,
the idea is how i store the list of possible xs at each iteration (set[int])
is not optimal. by using a list of intervals, we can collapse multiple
contiguous points into a single interval, saving computation.

however still, in the theortical worst case, both approaches still grows
exponentially, because every condition can split 1 interval into 2.

so my solution is already optimal in terms of O(...) but not optimal in the code.

that's it for today.
'''