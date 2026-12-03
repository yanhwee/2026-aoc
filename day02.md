# Day 2: Fulminating Farmland

## Part A

Given a repeating sequence `roygbvroygbv...` and starting at the initial `r` position, process a string of target characters from `{r, o, y, g, b, v}`. For each character, move strictly forward to the next occurrence of that character in the sequence (e.g., `r` to `o` is distance `1`; `r` to the next `r` is distance `6`), and return the total distance traveled.

Examples:
- `obbvb` -> `16` (`1 + 3 + 6 + 1 + 5`)
- `roygbv` -> `11`
- `vbgyor` -> `30`
- `vvvvvv` -> `35`

## Part B

Rearrange the characters of the input string (preserving character counts) using a greedy strategy: starting at `r`, at each step choose the remaining character that produces the maximum forward distance from the current position (preferring `6`, then `5`, `4`, `3`, `2`, `1`). Return the total distance traveled for the rearranged string.

Examples:
- `rybryb` -> `rrbbyy` -> `32`
- `vrvbvg` -> `rvvvbg` -> `33`
- `groovyyoyo` -> `55`
- `roygbvroygbvroygbv` -> `103`

