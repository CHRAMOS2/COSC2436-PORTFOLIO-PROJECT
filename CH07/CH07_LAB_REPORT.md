# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your BFS and DFS orders, your encode/decode round trip, and your bit counts.*

```text

Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css
Part 2: DFS vs BFS shortest path counterexample
DFS found target node:
<__main__.TreeNode object at 0x7fe5bf343e00>
BFS found target node:
<__main__.TreeNode object at 0x7fe5bf2b8640>
Part 3: Mini Huffman coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ': 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table:
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - A tree is like a family tree or a folder tree where items branch out from one top spot into smaller branches and leaves. BFS checks level by level across the tree, while DFS follows one branch all the way down before checking another. Huffman coding gives shorter bit codes to common letters and longer bit codes to rare letters so messages take up less space.

2. **Why do frequent letters get shorter codes? Use your own code table.** 
BFS is better when you want to find items close to the top or check things level by level, such as finding the shallowest match first. DFS is better when you want to explore a full branch right away, use less memory on wide trees, or handle nested structures like folders. Picking the right one depends on whether depth or closeness matters most for your task.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**

Huffman coding only changes how many bits each symbol uses while keeping a clear, prefix free code map so no code is the start of another code. Because each code is unique, the decoder can read the bit stream and rebuild the exact original text every single time. Nothing is thrown away or guessed, so the file shrinks with zero data loss.