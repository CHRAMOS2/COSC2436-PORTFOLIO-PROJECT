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
   - *Splitting a pile of papers by last name works. Say what the pivot corresponds to.*
   sorting a pile of books by thickness, from thinnest to thickest, but you don't have enough floor space to line them all up at once

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
it prevents the algorithm from getting trapped by predictable patterns in your data.
3. **Where does sorting show up in software you actually use?**
sorting a list of items from least expensive to most
