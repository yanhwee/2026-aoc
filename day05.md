# Day 5: Rhythmic Factory

## Part A

Starting from `0`, find the sum of every distinct number reachable in **at most three button presses** using the buttons in your puzzle input.

Available button types (where `A` and `B` are numbers):

- `[A]`: Appends `A` to the displayed value (or replaces `0` with `A`).
- `[*A]`: Multiplies the displayed value by `A`.
- `[/A]`: Divides the displayed value by `A`, rounded down.
- `[A->B]`: Replaces all instances of `A` in the displayed value with `B`.
- `[oct]`: Replaces the displayed value with the digits of its octal representation.
- `[bksp]`: Removes the rightmost digit of the displayed value (or becomes `0` if it only had one digit).

### Example

Given buttons: `[9] [*9] [/2] [1->9] [oct] [bksp]`

Reachable numbers in at most three presses:

```text
0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
```

The sum of these distinct numbers is `4268`.

## Part B

Starting from `0`, find the sum of every distinct number reachable in **any number of button presses**.

- The screen can display **at most four digits** (values `0` to `9999`).
- If pressing a button would cause the displayed value to exceed four digits, that button does nothing and the value remains unchanged (e.g., `4096` with `[*2]` becomes `8192`, while `8192` with `[*2]` stays `8192`).

### Example

Using the same buttons from Part A (`[9] [*9] [/2] [1->9] [oct] [bksp]`), the sum of every distinct reachable number is `35332647`.
