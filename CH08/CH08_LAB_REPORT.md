# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```text
text=== PART 1: Basic BST operations ===[20, 30, 40, 50, 70]3True3=== PART 2: Same values, different insertion order ===Tree A height: 4Tree B height: 12Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]Tree A search comparisons for largest value: 3Tree B search comparisons for largest value: 12=== PART 3: AVL rotations fix the shape ===AVL tree height after sorted insertion: 4=== REFLECTION ===See comments above for the reflection table.
```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - A binary search tree organizes items like a guessing game where each node is a spot that holds a value and points left to smaller values or right to bigger values. Just like picking a middle number and hearing higher or lower, you compare what you want against the current node and pick one side to keep searching. That lets you skip whole branches of items instead of checking every single one.


2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
- When you insert items in sorted order into a plain binary search tree like Tree B, every new item goes down the same side and makes a tall line of height 12. That took 12 search comparisons for the largest value, which is no faster than checking a plain list one by one. Tree A had height 4 and only needed 3 comparisons because its values branched out instead of piling onto one side.


3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
- A balanced tree keeps branches short even when data is inserted in order, like how the AVL tree stayed at height 4 instead of stretching out. Short paths mean lookups stay fast while keeping values in sorted order for range checks. That combination makes balanced trees great for finding records quickly in large databases.