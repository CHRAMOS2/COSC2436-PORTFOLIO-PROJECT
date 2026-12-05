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
   - Binary search is like looking up a name in a phone book by opening it right to the middle instead of flipping page by page from the start. The sorted list is like the phone book, your middle guess is the page you open to, and checking if your target comes before or after is like deciding which half to keep. If the name isn't on that page, you throw away the half that can't have it and repeat on the remaining half.

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - In the code, each guess checks the middle item and cuts the remaining search range in half. When you double the size of the list, the very first middle check already throws away the entire extra half you added. That leaves a list the same size as before, so it only takes one extra step to finish. 

3. **Where does binary search show up in real software?**
   - Binary search is used in databases and search tools to find sorted records quickly without checking every single item. It also shows up when apps look up sorted data like timestamps, usernames, or IDs in large lists. Anytime data is in order and you need fast lookups, splitting the search space in half saves a lot of time.