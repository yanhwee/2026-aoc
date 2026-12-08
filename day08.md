# Day 8: Word Pass

## Part A

Given a starting `Seed` string and two integer parameters (`Password start` and `Password length`), extend the string using an iterative rule until it is long enough, then extract the password substring.

### Input Format

The input specifies three values:

- `Seed`: An initial string of letters.
- `Password start`: 1-based index of the first character of the password.
- `Password length`: Number of characters in the password.

### Extension Rule

Starting from the initial `Seed`, perform steps $N = 1, 2, 3, \dots$ until the string has length at least $\text{Password start} + \text{Password length} - 1$:

1. Take the $N$ characters starting at the $N$-th character (1-indexed) of the current string.
2. Reverse those $N$ characters.
3. Append the reversed substring to the end of the current string.

Once the string reaches the required length, output the substring of length `Password length` starting at the `Password start`-th character (1-indexed).

### Example

Given:

```text
Seed: abcde
Password start: 60
Password length: 8
```

First few extension steps:

- Step 1 ($N=1$): take `a` (index 1, length 1), reverse to `a` $\rightarrow$ `abcdea`
- Step 2 ($N=2$): take `bc` (index 2, length 2), reverse to `cb` $\rightarrow$ `abcdeacb`
- Step 3 ($N=3$): take `cde` (index 3, length 3), reverse to `edc` $\rightarrow$ `abcdeacbedc`
- Step 4 ($N=4$): take `deac` (index 4, length 4), reverse to `caed` $\rightarrow$ `abcdeacbedccaed`
- ...
- Step 11 ($N=11$): produces a 71-character string ending in `...acbedeaccdceacbedeacc`

Taking 8 characters starting at the 60th character (1-indexed) yields `dceacbed`.

## Part B

Add `100000000000000` ($10^{14}$) to the `Password start` value and find the new password of length `Password length` using the same extension rule.

### Example

With `Seed: abcde`, `Password start: 60 + 100000000000000 = 100000000000060`, and `Password length: 8`, the 8-character password starting at index `100000000000060` (1-indexed) is `edebcaac`.
