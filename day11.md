# Day 11: Sprawling Warehouse

## Part 1

Given a program of instructions operating on a single accumulator register (`acc`), initialize `acc` to `2026`, execute the instructions sequentially from top to bottom, and determine the final value of `acc`.

### Instruction Set

Each line is an instruction with an optional trailing condition:

- `acc = acc + X`: Add integer `X` to `acc` and store the result in `acc`.
- `acc = X - acc`: Subtract `acc` from integer `X` and store the result in `acc`.

Optional conditions (appended after an instruction):

- `... if acc < Y`: Execute the instruction only if `acc` is strictly less than `Y`.
- `... if acc > Y`: Execute the instruction only if `acc` is strictly greater than `Y`.

### Execution Rules

1. Initialize `acc = 2026`.
2. Process each instruction in order from top to bottom.
3. If an instruction has a condition, evaluate it against the current `acc`; if false, skip the instruction.

### Output

Return the final integer value of `acc` after all instructions have been executed.

### Example

Input:

```text
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
```

Starting with `acc = 2026`, executing the program produces `3545`.

## Part 2

Instead of starting with `acc = 2026`, treat the initial value of `acc` as an unconstrained integer input (positive, zero, or negative). Count how many distinct initial integer values of `acc` produce a final value of `2026` after executing the program.

### Rules

- Initial `acc` can be any integer (including negative numbers).
- Execution rules and instruction semantics remain identical to Part 1.

### Output

Return the total number of distinct initial integer values of `acc` that result in `acc == 2026` at the end of the program.

### Example

In the Part 1 example, `40` initial values produce `2026`:

```text
412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
```
