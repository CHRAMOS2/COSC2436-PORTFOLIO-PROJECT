# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your sorted lists and your ranked artist output.*

```text
user@e2b:~$ cd /home/user && python3 main.py
3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - *Sorting a hand of cards, or picking players for a team, both work.*\
   Selection sort is like organizing a hand of playing cards by repeatedly scanning all remaining cards to find the lowest one and moving it to the front of a new, sorted pile.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - *Answer from what your code does — how many passes, and how much each pass looks at.* 
   - doubling the input size doubles both the number of passes and the items scanned per pass O(n^2)

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
 - Arrays are typically more preferred because the privide instant random access O(1) by index to any element where as linked lists require slow O(n) 
