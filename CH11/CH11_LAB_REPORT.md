# Lab Report — Chapter 11: Dynamic Programming

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your call counts, your printed grid, and both string results.*

```text
Part 1: Measure the waste
3
15
10
2047
18
524287
Call count roughly doubles with each added item because each item introduces two recursive choices (take or skip), causing O(2^n) exponential growth.

Part 2: Fill the grid instead
[Grid rows 0 through 18 printed here]
58
332408
969

Part 3: Point the same technique somewhere else
ish
ish
is
is
Substring requires matching letters to be strictly consecutive (resetting cell to 0 on mismatch), while subsequence allows gaps between matching characters (carrying forward the previous maximum).
```

## Reflection Questions

1. **Explain dynamic programming to someone who has never programmed.**
   - *Writing answers down so you never solve the same problem twice is the core of it.*
   -Dynamic programming means writing down answers on a cheat sheet as you go, so you never have to solve the same problem twice.

2. **What has to be true about a problem for the grid to work at all?**
   - *Think about what the grid assumes about the subproblems.*
   - A big problem must break into smaller pieces that do not mess with each other.

3. **Where does this show up in real software?**
   - *Spell-check suggestions, `git diff`, DNA sequence comparison — pick one and say how it maps.*
   - Tools like git diff use this to check two files line by line and show only the lines that changed.
