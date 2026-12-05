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
   - Selection sort is like picking the smallest item from a pile and moving it to the front, one by one. You look through the unsorted items to find the smallest one, put it in the next sorted spot, and repeat that step until nothing is left. Eventually, every item sits in order from smallest to largest.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - It does more than twice the work about four times as much. Doubling the list doubles the number of passes and also doubles how many items each pass has to check. Because both go up at the same time, the work grows much faster than double.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
 - Arrays let you jump straight to any spot by its index number right away. Linked lists have to step through items one by one from the start to reach what they need. Because jumping directly to a spot is so much faster in practice, people usually pick arrays first.
