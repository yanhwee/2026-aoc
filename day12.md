# Day 12: Unfathomable Workshop

## Part 1

Given a schematic of room definitions with recursive and mundane 2D grid templates, start with a single recursive instance of room `T`, perform 8 recursive expansions followed by a final mundane expansion, and find the minimum number of orthogonal steps required to travel from any empty cell in the leftmost column to any empty cell in the rightmost column of the resulting grid.

### Input Format

The input defines a set of room types. Each room type has a case-sensitive, single-character name (`Room "<char>":`) followed by two square grid diagrams:

1. **Recursive mode** (first diagram): a square grid of single-character room names indicating which room types occupy each position.
2. **Mundane mode** (second diagram): a square grid of walls (`#`) and empty space (`.`). Every mundane-mode diagram has a single opening (`.`) along each of its four outer walls.

### Expansion Rules

1. Start with the recursive-mode diagram of room `T` (`0` recursive expansions).
2. Perform **8 recursive expansions**. In each recursive expansion, simultaneously replace every room-name character in the current grid with a copy of that room's recursive-mode diagram.
3. After all 8 recursive expansions, deploy every room in **mundane mode**: replace every room-name character in the grid with that room's mundane-mode diagram (`#` and `.`).

### Pathfinding Rules

- Start on any `.` cell in the leftmost column of the final grid.
- End on any `.` cell in the rightmost column of the final grid.
- Move orthogonally (up, down, left, or right) onto `.` cells only (never `#`).

### Output

Return the minimum number of steps required to reach any `.` cell in the rightmost column from any `.` cell in the leftmost column after 8 recursive expansions and the final mundane deployment.

### Example

Input:

```text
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
```

- With `0` recursive expansions (mundane deployment of `T`'s `5x5` recursive diagram), the final grid is `25x25` and the shortest path takes `40` steps.
- With `1` recursive expansion, the room grid is `25x25` and the final grid is `125x125`.
- With `8` recursive expansions, the final grid is `9765625x9765625`, and the shortest path from the leftmost column to the rightmost column takes `19472200` steps.
