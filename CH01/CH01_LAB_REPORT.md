# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your printed step counts and describe what your growth chart shows.*

```text
n=10: Linear steps = 10, Binary steps = 3
n=100: Linear steps = 100, Binary steps = 6
n=1000: Linear steps = 1000, Binary steps = 9
n=10000: Linear steps = 10000, Binary steps = 13
n=100000: Linear steps = 100000, Binary steps = 16
n=1000000: Linear steps = 1000000, Binary steps = 19

1024 names: 10 steps
2048 names: 11 steps
```
The growth chart shows the difference between linear search and binary search

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - *The book uses looking up a name in a phone book. Say what corresponds to what.*
   - *Binary search is like a number guessing game between 1 and 100.*

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - *Answer from what your code does each guess, not from a formula.*
   - *Doubling the list adds only one step because the very first middle guess cuts the double list exactly in half.*

3. **Where does binary search show up in real software?**
   - *It shows ups in rear software to locate record in large databses.*
