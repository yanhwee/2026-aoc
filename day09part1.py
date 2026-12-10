from dataclasses import dataclass
from enum import Enum, StrEnum, auto
from itertools import product, starmap
from operator import contains
from sys import stdin


class Tile(StrEnum):
    OBSTRUCTION = '#'
    UNKNOWN     = '.'
    VERTICAL    = '|'
    HORIZONTAL  = '-'
    DOWN_RIGHT  = 'F'
    DOWN_LEFT   = '7'
    UP_RIGHT    = 'L'
    UP_LEFT     = 'J'

type Grid = list[list[Tile]]

class Axis(Enum):
    HORIZONTAL  = auto()
    VERTICAL    = auto()

@dataclass(frozen=True)
class SquarePosition:
    row: int
    col: int

@dataclass(frozen=True)
class BorderPosition:
    axis: Axis
    row: int
    col: int

type Variable = BorderPosition
type Domain = frozenset[bool]

@dataclass(frozen=True)
class Table:
    max_rows: int
    max_cols: int
    state: dict[Variable, Domain]

T, F = frozenset([True]), frozenset([False])

# top, left, bottom, right
BORDERS_BY_TILE = {
    Tile.VERTICAL:    (T, F, T, F),
    Tile.HORIZONTAL:  (F, T, F, T),
    Tile.DOWN_RIGHT:  (F, F, T, T),
    Tile.DOWN_LEFT:   (F, T, T, F),
    Tile.UP_RIGHT:    (T, F, F, T),
    Tile.UP_LEFT:     (T, T, F, F),
    Tile.OBSTRUCTION: (F, F, F, F),
}
TILE_BY_BORDERS = {v: k for k, v in BORDERS_BY_TILE.items()}

def get_adjacent_borders(pos: SquarePosition):

    top_border = BorderPosition(Axis.HORIZONTAL, pos.row, pos.col)
    left_border = BorderPosition(Axis.VERTICAL, pos.row, pos.col)
    bottom_border = BorderPosition(Axis.HORIZONTAL, pos.row + 1, pos.col)
    right_border = BorderPosition(Axis.VERTICAL, pos.row, pos.col + 1)

    return top_border, left_border, bottom_border, right_border

def get_adjacent_squares(pos: SquarePosition, max_rows: int, max_cols: int):

    top_square = SquarePosition(pos.row - 1, pos.col) if pos.row > 0 else None
    left_square = SquarePosition(pos.row, pos.col - 1) if pos.col > 0 else None
    bottom_square = SquarePosition(pos.row + 1, pos.col) if pos.row < max_rows - 1 else None
    right_square = SquarePosition(pos.row, pos.col + 1) if pos.col < max_cols - 1 else None

    return top_square, left_square, bottom_square, right_square

VALID_2_OF_4 = {
    (False, False, True, True),
    (False, True, False, True),
    (False, True, True, False),
    (True, False, False, True),
    (True, False, True, False),
    (True, True, False, False)
}

def constraint_square(table: Table, position: SquarePosition) -> frozenset[SquarePosition]:

    borders = get_adjacent_borders(position)
    squares = get_adjacent_squares(position, table.max_rows, table.max_cols)

    values = [table.state[border] for border in borders]

    matches = [pattern for pattern in VALID_2_OF_4
               if all(map(contains, values, pattern))]

    new_values = list(map(frozenset, zip(*matches)))

    update = [
        (border, square, val2)
        for border, square, val1, val2
        in zip(borders, squares, values, new_values)
        if val1 != val2
    ]

    for border, _, val in update:
        table.state[border] = val

    return frozenset(square for _, square, _ in update if square is not None)

def generate_table(grid: Grid) -> Table:

    max_rows = len(grid)
    max_cols = len(grid[0])

    table = {
        border: frozenset([True, False])
        for border in starmap(
            BorderPosition,
            product(Axis, range(max_rows+1), range(max_cols+1))
        )
    }

    for row in range(max_rows):
    
        leftmost_border = BorderPosition(Axis.VERTICAL, row, 0)
        table[leftmost_border] = frozenset([False])

        rightmost_border = BorderPosition(Axis.VERTICAL, row, max_cols)
        table[rightmost_border] = frozenset([False])

    for col in range(max_cols):
    
        topmost_border = BorderPosition(Axis.HORIZONTAL, 0, col)
        table[topmost_border] = frozenset([False])

        bottommost_border = BorderPosition(Axis.HORIZONTAL, max_rows, col)
        table[bottommost_border] = frozenset([False])
    
    for row, col in product(range(max_rows), range(max_cols)):
    
        pos = SquarePosition(row, col)
        tile = grid[row][col]
    
        borders = get_adjacent_borders(pos)

        if tile in BORDERS_BY_TILE:
            for border, domain in zip(borders, BORDERS_BY_TILE[tile]):
                table[border] = domain

    return Table(max_rows, max_cols, table)

def get_square_tile(table: Table, pos: SquarePosition) -> Tile:

    key = tuple(table.state[b] for b in get_adjacent_borders(pos))
    assert len(key) == 4
    return TILE_BY_BORDERS.get(key, Tile.UNKNOWN)

def generate_grid(table: Table) -> Grid:

    return [
        [
            get_square_tile(table, SquarePosition(row, col))
            for col in range(table.max_cols)
        ]
        for row in range(table.max_rows)
    ]

BASE_TIMINGS = {
    Tile.OBSTRUCTION: 0,
    Tile.UNKNOWN: 0,
    Tile.VERTICAL: 2,
    Tile.HORIZONTAL: 3,
    Tile.DOWN_RIGHT: 5,
    Tile.DOWN_LEFT: 7,
    Tile.UP_RIGHT: 11,
    Tile.UP_LEFT: 13
}

def get_square_print_time(tile: Tile, pos: SquarePosition) -> int:

    factor = 1 + pos.row + 1000 * pos.col

    return BASE_TIMINGS[tile] * factor

def calculate_print_time(grid: Grid):

    max_rows = len(grid)
    max_cols = len(grid[0])

    return sum(
        get_square_print_time(grid[row][col], SquarePosition(row, col))
        for row, col in product(range(max_rows), range(max_cols)))

def print_grid(grid: Grid):

    for line in grid:
        print(''.join(line))

def solve(grid: list[list[Tile]]):

    # 1. Initialise

    table = generate_table(grid)

    print('init grid')
    print_grid(generate_grid(table))

    to_check = set(
        SquarePosition(row, col)
        for row in range(table.max_rows)
        for col in range(table.max_cols)
        if grid[row][col] == Tile.UNKNOWN)

    # 2. Propagate Constraints

    while to_check:
        
        pos = to_check.pop()

        more_pos = constraint_square(table, pos)

        to_check.update(more_pos)

    # 3. Calculate Print Time

    deduced_grid = generate_grid(table)

    print('deduced grid:')
    print_grid(deduced_grid)

    return calculate_print_time(deduced_grid)

def parse(s: str) -> Grid:

    return [[Tile(c) for c in line]
            for line in s.strip().splitlines()]


if __name__ == '__main__':

    print(solve(parse(stdin.read())))
