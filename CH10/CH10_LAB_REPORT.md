# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your scheduling result, both knapsack answers side by side, your set cover, and your subset counts.*

```text

Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376
Reflection
Huffman tree construction is a greedy algorithm that builds prefix codes by repeatedly merging the two lowest-frequency nodes, and it produces an exactly optimal prefix code.
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - *Packing a suitcase, or filling a schedule, both work.*
   - A greedy strategy means always picking the choice that looks best right now without worrying about what happens later.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
   - Scheduling only looks at one thing at a time (end times), while the knapsack problem forces you to balance both weight and value together.

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
- Building a Huffman tree is an exactly optimal algorithm, not an approximation.
