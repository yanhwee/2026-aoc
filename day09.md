# Day 9: Peaceful Parlor

## Part 1

Given a 2D grid representing a circuit board with obstructions, known trace segments, and unknown (damaged) trace tiles, deduce the shape of as many unknown trace tiles as possible and compute the total print time of all known/deduced traces.

### Input Format

The input is a rectangular grid of characters:

- `#`: Obstruction (no trace can pass through this tile).
- `.`: Unknown trace (must be one of the 6 trace shapes below).
- `|`: Vertical trace (connects up and down).
- `-`: Horizontal trace (connects left and right).
- `F`: Corner trace (connects down and right).
- `7`: Corner trace (connects down and left).
- `L`: Corner trace (connects up and right).
- `J`: Corner trace (connects up and left).

### Deduction Rules

- Every non-obstruction tile (`.` or trace) is a trace that connects in **exactly two** orthogonal directions (up, down, left, right).
- A trace cannot connect out of the grid bounds or into an obstruction (`#`).
- Two orthogonally adjacent non-obstruction tiles either both connect to each other, or neither connects to the other.
- Iteratively deduce the shape of any `.` tile whose valid trace shapes are narrowed down to a single possibility.

### Print Time Calculation

Each known trace tile (both originally given and deduced) has a base print time in microseconds:

| Tile | Base Time (μs) |
| :--- | :--- |
| `\|` | 2 |
| `-` | 3 |
| `F` | 5 |
| `7` | 7 |
| `L` | 11 |
| `J` | 13 |

For a tile at 0-indexed row $r$ (distance from the top edge) and 0-indexed column $c$ (distance from the left edge), its position factor is:

$$\text{factor}(r, c) = 1 + r + 1000 \cdot c$$

- Top-left corner $(0, 0)$ has factor $1$.
- Bottom-right corner of a $26 \times 3$ grid $(25, 2)$ has factor $1 + 25 + 2000 = 2026$.

The total print time is the sum of $\text{base\_time} \times \text{factor}(r, c)$ over all known and deduced trace tiles. Obstructions (`#`) and remaining unknown tiles (`.`) add `0`.

### Examples

#### Example 1

Input:

```text
...#..
......
F...F.
L..7..
......
...#..
```

Deduced grid:

```text
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

Total print time: `290521`

#### Example 2

Input:

```text
F-7
|#|
L-J
```

Total print time: `50104`

#### Example 3

Input:

```text
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
```

Deduced grid:

```text
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
```

Total print time: `1853455`

## Part 2

Deduce the shape of **every** remaining unknown trace tile (`.`) so that all traces on the board form **a single connected circuit** (one giant closed loop), then compute the total print time of the fully repaired board using the same print time calculation as Part 1.

### Additional Constraint

- Every non-obstruction tile on the board must belong to the same single closed loop (no disconnected sub-loops).

### Examples

#### Example 1

Starting from where Part 1 left off:

```text
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

Repaired single closed loop:

```text
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ
```

Total print time: `662985`

#### Example 3

Repaired single closed loop:

```text
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J
```

Total print time: `2663193`
