# palindrome-sprint

[![make.fun · u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)

Fastest palindrome counter for make.fun's "Palindrome Sprint: Fastest
Palindrome Counter" bounty. A single Python 3.13 program, standard
library only.

Each test file `<id>.in` in `MAKEFUN_INPUT_DIR` (default `/input`) holds
1 to 120,000 values of N, one per line; the program writes pal(N) — the
count of palindromes ≤ N, 0 included — one per line, same order, to
`<id>.out` in `MAKEFUN_OUTPUT_DIR` (default `/output`).

Method: closed form per N, no enumeration, no precomputation. For an
L-digit N let k = ceil(L/2), h = the first k digits of N, and C[L] the
count of palindromes with fewer digits (a 14-entry table of counts by
digit length, part of the formula; C[1] is 1 so the single-digit case,
whose first half may be 0, comes out right). Then
pal(N) = C[L] + h − 10^(k−1) + (1 if the palindrome built from h is ≤ N).
The mirror check needs only the second half — mirror[:k] == N[:k] by
construction — so it is one byte-slice compare. All work is a handful
of C-level int/bytes ops; the program exits via `os._exit(0)` so no
interpreter shutdown work is paid. pal(10^12) = 1999999.

Fast path: a file starting with 0 and running consecutively (0, 1, 2,
…) is counted incrementally — pal(N) is a running total that only
increments when N itself is a palindrome — with the consecutiveness
verified line by line; any break falls back to the closed form for the
remaining lines. Byte-exact on all four public examples in the kit,
including p2-practice (120,000 random 12-digit N).
