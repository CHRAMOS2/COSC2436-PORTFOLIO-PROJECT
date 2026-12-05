# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```text
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
  -> entering: /root/music
    -> entering: /root/music/song1.mp3
    <- exiting: /root/music/song1.mp3
    -> entering: /root/music/song2.mp3
    <- exiting: /root/music/song2.mp3
    -> entering: /root/music/playlists
      -> entering: /root/music/playlists/workout.m3u
      <- exiting: /root/music/playlists/workout.m3u
    <- exiting: /root/music/playlists
  <- exiting: /root/music
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
None
----- Task 2: count_files -----
9
----- Task 3: total_size -----
374
----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
      workout.m3u
  empty_folder
```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   - Recursion is when a function solves a big problem by calling itself on a smaller version of the same problem until it hits a stopping point, called the base case. In the box inside a box example, opening a box to find another box is the recursive step, and finding a box with no smaller boxes inside is the base case. Once you hit that base case, you stop opening new boxes and work your way back out.

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
An empty folder is a normal part of almost every file system, so hitting one just means there are no more items to check in that branch. If the program treats an empty folder as an error, it crashes or stops early instead of returning an empty result and moving on. That keeps the search from finishing other folders that might actually have matching files.


3. **A folder nested 10,000 levels deep would crash your code. Why?**
Every time a recursive function calls itself, Python adds a new frame onto the call stack to remember where it left off. A folder nested 10,000 levels deep stacks up way more calls than Python's recursion limit and call stack memory can handle. Because that stack fills up, the program crashes with a recursion or stack overflow error.