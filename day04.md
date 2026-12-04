# Day 4: Perilous Pier

## Part A

Given a list of barcodes, one per line, each containing colors from `{r, o, y, g, b, v}` and unknown positions (`?`), find the shortest nonempty sequence of colors that can be repeated to reproduce each barcode. Repetition is cut off at the barcode's length, and any color may be printed at a `?` position. Return the sum of these minimum sequence lengths; instructions cannot be reused between barcodes.

For a candidate instruction length `k`, all known colors at positions with the same index modulo `k` must agree. The length need not divide the barcode's length.

Examples:
- `rgbrgbrgbr` -> `3` (instructions `rgb`)
- `?rv` -> `2` (instructions `vr`, producing `vrv`)
- `o??v???y` -> `5` (instructions `ovyvo`, producing `ovyvoovy`)
- `??bg?v??` -> `4` (instructions `bvbg`, producing `bvbgbvbg`)
- `??b?????` -> `1` (instructions `b`)
- `???` -> `1` (any single color)

The total for these examples is `16` (`3 + 2 + 5 + 4 + 1 + 1`).

## Part B

Remove all whitespace from the input and concatenate the lines into one giant barcode. Using the same repetition and unknown-color rules as Part A, return the minimum instruction sequence length for this single barcode (rather than summing lengths for separate lines).

Example input:
```
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
```

After concatenation:
```
rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
```

The minimum is `16` instructions, such as `rrovbrgogryybvro`.
