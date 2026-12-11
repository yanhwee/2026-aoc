# Day 10: Icy Expanse

## Part 1

Given a collection of isolated 2D grid regions containing robots and shelters, determine the minimum number of movement instructions required to place every robot in each region onto a distinct shelter, then multiply those minimums together.

### Input Format

The input consists of one or more 2D grids (regions) separated by blank lines. Each cell in a grid is one of:

- `.`: Open path.
- `#`: Obstacle (impassable).
- `@`: Robot starting position (starts on an open path tile).
- `S`: Shelter (destination tile).

### Movement Rules

- At each step, send a single instruction to **any one** robot to move one tile orthogonally: up (`U`), down (`D`), left (`L`), or right (`R`).
- Robots may only move onto open path tiles or shelters (never `#`).
- Two robots may **not** simultaneously occupy the same tile (path or shelter).
- For each region, all robots must end up on separate shelters (`S`).

### Output

For each region, find the minimum total number of instructions needed to move all robots in that region onto shelters. Return the **product** of these minimum instruction counts across all regions.

### Example

Input:

```text
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
```

- **Region 1** (3 robots, 3 shelters): minimum `28` instructions (e.g., leftmost robot `DDDDRRRR` = 8, middle robot `RRRRDDDD` = 8, rightmost robot `DDDDRRUURRDD` = 12).
- **Region 2** (4 robots, 4 shelters): minimum `36` instructions.
- **Region 3** (3 robots, 3 shelters): minimum `48` instructions.

Product: `28 * 36 * 48 = 48384`.
