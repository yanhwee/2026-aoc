# Day 6: Obscured Airfield

## Part A

Given an adjacency list representing a **square grid** of nodes (lights), where each node is connected to its orthogonally (not diagonally) adjacent neighbors, find the **ID of the node that is exactly in the middle of the grid**.

### Input Format

- Each line has the form `A-B,C,...`, meaning node `A` is connected to nodes `B`, `C`, etc. (it does not imply connections among `B`, `C`, etc.).
- Connections are undirected (`1-2` means the same as `2-1`).

### Example

Given the input:

```text
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```

This unfolds into the following square grid:

```text
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
```

The ID of the node in the middle of the grid is `6`.

## Part B

Directly connected nodes are spaced 1 unit apart along the grid axes (forming unit squares). Orient and position the grid (via rotation, reflection, and translation) so that nodes `1`, `2`, and `3` lie at the following coordinates:

- Node `1`: `47,30`
- Node `2`: `29,59`
- Node `3`: `56,35`

Once positioned, find the **coordinates of node `2026`** (formatted as `x,y`).

### Example

Using the Part A example grid, if node `1` is placed at `11,20`, node `2` at `10,22`, and node `3` at `12,20`, then node `7` is located at `12,22`.
