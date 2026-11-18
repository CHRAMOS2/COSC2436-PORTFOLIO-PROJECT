# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```text
text=== PART 1: Basic BST operations ===[20, 30, 40, 50, 70]3True3=== PART 2: Same values, different insertion order ===Tree A height: 4Tree B height: 12Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]Tree A search comparisons for largest value: 3Tree B search comparisons for largest value: 12=== PART 3: AVL rotations fix the shape ===AVL tree height after sorted insertion: 4=== REFLECTION ===See comments above for the reflection table.
```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - *A "guess higher / guess lower" game works. Say what a node corresponds to.*
   - Imagine you are looking up a contact in a massive, physical phone book. Instead of flipping through every single page from the beginning, you open it right to the middle. You check the name

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
- When you build a binary search tree from already sorted data, the tree loses its branches and flattens out into a single, straight line. This defeats the entire purpose of the structure. Because it cannot split the data into halves, searching through it requires checking every single item one by one

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
- Based on the structures we just built, a balanced tree is a perfect fit for a database index because it guarantees incredibly fast data retrieval while keeping the data perfectly organized for range queries.