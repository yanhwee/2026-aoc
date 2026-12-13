
from dataclasses import dataclass
from enum import Enum, StrEnum, auto
from functools import reduce
from itertools import accumulate, chain, combinations, repeat
import re
from typing import Annotated


type RoomName = str

class Cell(StrEnum):
    WALL = '#'
    EMPTY = '.'

type RecursiveRoom = list[list[RoomName]]
type MundaneRoom = list[list[Cell]]

@dataclass(frozen=True)
class Room:
    name: RoomName
    recursive: RecursiveRoom
    mundane: MundaneRoom

class Side(Enum):
    TOP = auto()
    BOTTOM = auto()
    LEFT = auto()
    RIGHT = auto()

@dataclass(frozen=True, order=True)
class Opening:
    side: Side
    pos: int # Left To Right, Top to Bottom

type UnorderedPair[T] = Annotated[frozenset[T], "Must contain exactly 2 elements"]

@dataclass(frozen=True)
class RoomOpenings:
    openings: frozendict[Side, frozenset[Opening]]
    distances: frozendict[UnorderedPair[Opening], int | float]

def parse(s: str) -> list[Room]:

    def parse_room(s: str) -> Room:
        
        a, b, c = s.split('\n\n')

        m_name = re.fullmatch(r'Room "(\w)":', a)
        assert m_name is not None
        name = m_name.group(1)

        recursive_room = list(map(list, b.split('\n')))

        mundane_room = [list(map(Cell, line)) for line in c.split('\n')]

        return Room(name, recursive_room, mundane_room)

    return list(map(parse_room, s.strip().split('\n\n\n')))

def translate_opening_horizontally(opening: Opening, width: int) -> Opening:

    match opening.side:
        case Side.TOP | Side.BOTTOM as side:
            return Opening(side, opening.pos + width)

    return opening

def translate_opening_vertically(opening: Opening, width: int) -> Opening:

    match opening.side:
        case Side.LEFT | Side.RIGHT as side:
            return Opening(side, opening.pos + width)

    return opening

def translate_opening_pair_horizontally(pair: UnorderedPair[Opening], width: int) -> UnorderedPair[Opening]:

    a, b = pair
    a1 = translate_opening_horizontally(a, width)
    b1 = translate_opening_horizontally(b, width)
    return frozenset((a1, b1))

def translate_opening_pair_vertically(pair: UnorderedPair[Opening], width: int) -> UnorderedPair[Opening]:

    a, b = pair
    a1 = translate_opening_vertically(a, width)
    b1 = translate_opening_vertically(b, width)
    return frozenset((a1, b1))

def translate_room_opening_horizontally(room: RoomOpenings, width: int) -> RoomOpenings:

    distances = frozendict(
        (translate_opening_pair_horizontally(pair, width), distance)
        for pair, distance in room.distances.items()) # pyright: ignore[reportCallIssue]

    top_openings = frozenset(
        translate_opening_horizontally(opening, width)
        for opening in room.openings[Side.TOP])

    bottom_openings = frozenset(
        translate_opening_horizontally(opening, width)
        for opening in room.openings[Side.BOTTOM])

    openings = frozendict((
        (Side.LEFT, room.openings[Side.LEFT]),
        (Side.RIGHT, room.openings[Side.RIGHT]),
        (Side.TOP, top_openings),
        (Side.BOTTOM, bottom_openings))) # pyright: ignore[reportCallIssue]

    return RoomOpenings(openings, distances)

def translate_room_opening_vertically(room: RoomOpenings, width: int) -> RoomOpenings:

    distances = frozendict(
        (translate_opening_pair_vertically(pair, width), distance)
        for pair, distance in room.distances.items()) # pyright: ignore[reportCallIssue]

    left_openings = frozenset(
        translate_opening_vertically(opening, width)
        for opening in room.openings[Side.LEFT])

    right_openings = frozenset(
        translate_opening_vertically(opening, width)
        for opening in room.openings[Side.RIGHT])

    openings = frozendict((
        (Side.LEFT, left_openings),
        (Side.RIGHT, right_openings),
        (Side.TOP, room.openings[Side.TOP]),
        (Side.BOTTOM, room.openings[Side.BOTTOM]))) # pyright: ignore[reportCallIssue]

    return RoomOpenings(openings, distances)

def translate_room_openings_horizontally(rooms: list[RoomOpenings], width: int) -> list[RoomOpenings]:

    widths = accumulate(repeat(width, len(rooms) - 1), initial=0)

    return list(map(translate_room_opening_horizontally, rooms, widths))

def translate_room_openings_vertically(rooms: list[RoomOpenings], width: int) -> list[RoomOpenings]:

    widths = accumulate(repeat(width, len(rooms) - 1), initial=0)

    return list(map(translate_room_opening_vertically, rooms, widths))

def _merge_two_room_openings_horizontally(room1: RoomOpenings, room2: RoomOpenings, flip_orientation: bool = False) -> RoomOpenings:

    LEFT = Side.LEFT
    RIGHT = Side.RIGHT
    TOP = Side.TOP
    BOTTOM = Side.BOTTOM

    if flip_orientation: # vertical instead

        LEFT = Side.TOP
        RIGHT = Side.BOTTOM
        TOP = Side.LEFT
        BOTTOM = Side.RIGHT

    closings = sorted(room1.openings[RIGHT] & room2.openings[LEFT])

    def get_min_distance(opening1: Opening, opening2: Opening, 
                         distances1: frozendict[UnorderedPair[Opening], int | float], 
                         distances2: frozendict[UnorderedPair[Opening], int | float]) -> int | float:
        return min(
            (distances2[frozenset((closing1, closing2))] + min(
                distances1[frozenset((opening1, closing1))] + distances1[frozenset((opening2, closing2))],
                distances1[frozenset((opening1, closing2))] + distances1[frozenset((opening2, closing1))]
            ) for closing1, closing2 in combinations(closings, 2)),
            default=distances1[frozenset((opening1, opening2))])
    
    left_room_distances = frozendict(
        (frozenset((opening1, opening2)), 
         get_min_distance(opening1, opening2, room1.distances, room2.distances))
        for opening1, opening2 in room1.distances) # pyright: ignore[reportCallIssue]

    right_room_distances = frozendict(
        (frozenset((opening1, opening2)), 
         get_min_distance(opening1, opening2, room2.distances, room1.distances))
        for opening1, opening2 in room2.distances) # pyright: ignore[reportCallIssue]

    left_room_openings = chain(
        room1.openings[TOP], room1.openings[BOTTOM], room1.openings[LEFT])
    right_room_openings = chain(
        room2.openings[TOP], room2.openings[BOTTOM], room2.openings[RIGHT])

    join_room_distances = frozendict(
        (frozenset((left_room_opening, right_room_opening)), min(
            ((room1.distances[frozenset((left_room_opening, closing))] +
              room2.distances[frozenset((right_room_opening, closing))])
             for closing in closings),
            default=float('inf')
        ))
        for left_room_opening in left_room_openings
        for right_room_opening in right_room_openings) # pyright: ignore[reportCallIssue]

    distances = left_room_distances | right_room_distances | join_room_distances

    top_openings = room1.openings[TOP] | room2.openings[TOP]
    bottom_openings = room1.openings[BOTTOM] | room2.openings[BOTTOM]
    left_openings = room1.openings[LEFT]
    right_openings = room2.openings[RIGHT]

    openings = frozendict((
        (LEFT, left_openings),
        (RIGHT, right_openings),
        (TOP, top_openings),
        (BOTTOM, bottom_openings)
    )) # pyright: ignore[reportCallIssue]

    return RoomOpenings(openings, distances)

def merge_two_room_openings_horizontally(room1: RoomOpenings, room2: RoomOpenings) -> RoomOpenings:

    return _merge_two_room_openings_horizontally(room1, room2, False)

def merge_two_room_openings_vertically(room1: RoomOpenings, room2: RoomOpenings) -> RoomOpenings:

    return _merge_two_room_openings_horizontally(room1, room2, True)

def merge_room_openings_horizontally(rooms: list[RoomOpenings]) -> RoomOpenings:

    return reduce(merge_two_room_openings_horizontally, rooms)

def merge_room_openings_vertically(rooms: list[RoomOpenings]) -> RoomOpenings:

    return reduce(merge_two_room_openings_vertically, rooms)

def merge_room_openings(grid: list[list[RoomOpenings]], room_width: int) -> RoomOpenings:

    rows_of_rooms = [
        merge_room_openings_horizontally(
            translate_room_openings_horizontally(row_of_rooms, room_width))
        for row_of_rooms in grid
    ]

    return merge_room_openings_vertically(
        translate_room_openings_vertically(rows_of_rooms, room_width))

def get_room_openings_of_cell(cell: Cell) -> RoomOpenings:

    match cell:

        case Cell.EMPTY:

            left_opening = Opening(Side.LEFT, 0)
            right_opening = Opening(Side.RIGHT, 0)
            top_opening = Opening(Side.TOP, 0)
            bottom_opening = Opening(Side.BOTTOM, 0)

            openings = frozendict((
                (Side.LEFT, frozenset([left_opening])),
                (Side.RIGHT, frozenset([right_opening])),
                (Side.TOP, frozenset([top_opening])),
                (Side.BOTTOM, frozenset([bottom_opening])),
            )) # pyright: ignore[reportCallIssue]

            distances: frozendict[frozenset[Opening], int | float] = frozendict(
                (frozenset(pair), int(1)) for pair in combinations(
                    [left_opening, right_opening, top_opening, bottom_opening], 2)) # pyright: ignore[reportCallIssue]

            return RoomOpenings(openings, distances)

        case Cell.WALL:

            openings = frozendict((
                (Side.LEFT, frozenset()),
                (Side.RIGHT, frozenset()),
                (Side.TOP, frozenset()),
                (Side.BOTTOM, frozenset()),
            )) # pyright: ignore[reportCallIssue]

            return RoomOpenings(openings, frozendict())

def generate_room_openings(mundane_room: MundaneRoom) -> RoomOpenings:

    grid = [list(map(get_room_openings_of_cell, row)) for row in mundane_room]

    return merge_room_openings(grid, 1)

def solve(rooms: list[Room]):

    assert all(
        (len(room.mundane) == len(room.recursive) and
         len(room.mundane[0]) == len(room.recursive[0]))
        for room in rooms)

    room_width = len(rooms[0].mundane)

    rooms_by_name = { room.name: room for room in rooms }

    # to memoize later
    def compute_room_openings(room_name: str, depth: int) -> RoomOpenings:

        assert depth >= 0

        if depth == 0:

            return generate_room_openings(rooms_by_name[room_name].mundane)

        grid = [
            [compute_room_openings(name, depth - 1) for name in row]
            for row in rooms_by_name[room_name].recursive]

        return merge_room_openings(grid, room_width ** depth)

    room = compute_room_openings('T', 0)

    min_distance = min(
        room.distances[frozenset((left_opening, right_opening))]
        for left_opening in room.openings[Side.LEFT]
        for right_opening in room.openings[Side.RIGHT]
    )

    return min_distance

example = '''
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##

'''

if __name__ == '__main__':

    print(solve(parse(example)))
