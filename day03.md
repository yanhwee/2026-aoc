# Day 3: Foggy Forest

## Part A

Given a 2D grid where each cell is either a tree (`#`) or ground (`.`), count the number of grid-aligned squares whose four corners are all trees (`#`). That is, count all tuples `(r, c, d)` with `d >= 1` such that `(r, c)`, `(r, c + d)`, `(r + d, c)`, and `(r + d, c + d)` are all `#`.

Examples:

Each of these maps contains `1` square:
```
#...#
.....
.....
.....
#...#
```
```
.#..#
.....
.....
.#..#
.....
```
```
.....
.....
.##..
.##..
.....
```
```
#.###
.##.#
##.##
.#.#.
.##.#
```

Each of these maps contains `2` squares:
```
#..#
.##.
.##.
#..#
```
```
#...#
.....
..#.#
.....
#.#.#
```
```
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
```
```
.##..
.##.#
.....
#.##.
..##.
```

This map contains `5` squares (four small and one large):
```
#.#.#
.....
#.#.#
.....
#.#.#
```

This map contains `30` squares:
```
#####
#####
#####
#####
#####
```

## Part B

Count all squares formed by four trees (`#`) at any rotation (not just grid-aligned). That is, any four `#` cells forming the vertices of a square with positive side length, regardless of orientation.

Examples:

Each of these maps contains `1` square:
```
#...#
.....
.....
.....
#...#
```
```
.#...
....#
.....
#....
...#.
```
```
..#..
.....
#...#
.....
..#..
```
```
....#..
.......
#......
.......
......#
.......
..#....
```

Each of these maps contains `6` squares (four small, one medium, and one large):
```
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
```
```
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
```

This map contains `5` squares:
```
#.###
.##.#
##.##
.#.#.
.##.#
```

This map contains `196` squares:
```
#######
#######
#######
#######
#######
#######
#######
```
