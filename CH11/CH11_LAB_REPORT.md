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
   - Dynamic programming means saving answers to smaller subproblems in a table or grid so you do not solve the exact same thing over and over again. Imagine filling out a score sheet or lookup grid step by step where each box uses earlier boxes to build the final answer. Because you reuse saved work instead of repeating it, big problems finish much faster.

2. **What has to be true about a problem for the grid to work at all?**
   - *The bigger problem has to split into smaller subproblems that overlap and repeat, and each cell in the grid needs to depend cleanly on earlier cells. The best overall answer also has to be built from the best answers to those smaller pieces. If you cannot break the problem into smaller steps or reuse earlier results in order, the grid will not work properly.

3. **Where does this show up in real software?**
   - Tools like git diff compare two files line by line and highlight only what changed by matching up overlapping sections efficiently. Spell checkers and text editors also use similar grid methods to suggest close matches when you misspell a word. Saving and reusing smaller comparison steps makes checking large files or text fast.
