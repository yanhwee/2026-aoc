# Day 7: Lava Flows

## Part A

Given a list of 2D location instructions, where each location is named by a unique sequence of capital letters, find the **coordinates of `SHOVEL`** (formatted as `x,y`).

Note: The input may contain extra unrelated instructions that are not needed to determine `SHOVEL`.

### Input Format

Each line describes a location in one of three ways:

- `X is at x,y`: Location `X` is at coordinates `x,y`.
- `Y is dx,dy from X`: Location `Y` is offset by `(dx, dy)` from `X` (e.g., if `X` is at `123,456` and `Y is -2,+8 from X`, then `Y` is at `121,464`).
- `Z is between X and Y`: Location `Z` is exactly halfway between `X` and `Y` (e.g., if `X` is at `123,456` and `Y` is at `121,464`, then `Z` is at `122,460`).

### Example

Given the input:

```text
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
```

Resolving dependencies:

- `B` is `+17,-161` from `A` (`10606,13707`) → `10623,13546`
- `D` is between `E` (`10379,13888`) and `B` (`10623,13546`) → `10501,13717`
- `C` is `-91,+60` from `D` (`10501,13717`) → `10410,13777`
- `SHOVEL` is between `F` (`9960,13817`) and `C` (`10410,13777`) → `10185,13797`

The coordinates of `SHOVEL` are `10185,13797`.

## Part B

Using the same location instructions, find the **coordinates of `X`** (formatted as `x,y`).
