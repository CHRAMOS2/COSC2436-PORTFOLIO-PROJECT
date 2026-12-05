# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your benchmark table — all six rows, including any `RecursionError`.*

```text
Part 1: Divide & Conquer warm-ups
recursive_sum: 52
recursive_count: 12
recursive_max: 10
binary_search_recursive (target=8): 9
binary_search_recursive (target=99): -1

Part 2: Quicksort
first pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
middle pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Part 3: Benchmark
Input Shape      | Pivot Strategy | Time/Result     
----------------------------------------------------
unsorted         | first          | 0.001494 s      
unsorted         | random         | 0.001871 s      
sorted           | first          | RecursionError  
sorted           | random         | 0.001661 s      
reverse sorted   | first          | RecursionError  
reverse sorted   | random         | 0.001613 s      
user@e2b:~$ 

```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - Quicksort picks one item as a pivot, puts smaller items on one side and bigger items on the other, and repeats that on each smaller group. Imagine sorting a stack of numbered cards by picking a middle card, putting lower numbers in one pile and higher numbers in another, and sorting each pile the same way. Once every smaller group is sorted, the whole list ends up in order.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
When the list is already sorted or reverse sorted, picking the first item as the pivot leaves almost all elements on one side and none on the other. That creates many deep recursive calls in a row and hits Python's recursion limit, causing a RecursionError. A random pivot usually splits the list into smaller parts on both sides, so the recursion stays much shallower and finishes cleanly.

3. **Where does sorting show up in software you actually use?**
On average, quicksort splits the list into two smaller pieces each time, so it only needs about log n levels of work instead of checking everything one by one. Even though bad pivot choices can make it slow in the worst case, good splits happen far more often in practice. Because of that, it runs very fast on most real data.