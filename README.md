# COSC2436-PORTFOLIO-PROJECT
# COSC 2436 - Algorithms Portfolio

A semester-long collection of 12 chapter labs covering data structures and
algorithms in Python. Each chapter folder contains the working program files
plus a written lab report.

## Author

Christian Ramos - COSC 2436, Fall 2026

## Description

This portfolio brings together 12 foundational data structure and algorithm implementations completed across the semester, ranging from basic search and sorting routines to graph traversals and machine learning classification. The primary objective was gaining hands-on experience evaluating time complexity, recursive problem solving, and practical algorithmic trade offs.

## Repository Structure

| Folder | Topic                                              |
|--------|----------------------------------------------------|
| CH01   | Binary Search vs Simple Search                     |
| CH02   | Selection Sort                                     |
| CH03   | Recursion                                          |
| CH04   | Quicksort                                          |
| CH05   | Hash Tables                                        |
| CH06   | Breadth-First Search (BFS)                         |
| CH07   | Trees and Huffman Coding                           |
| CH08   | Balanced Trees (AVL)                               |
| CH09   | Dijkstra's Algorithm                               |
| CH10   | Greedy Algorithms and Approximation                |
| CH11   | Dynamic Programming                                |
| CH12   | K-Nearest Neighbors                                |

Each folder contains the program files from that lab plus a `CHxx_LAB_REPORT.md`
documenting the test results and reflections.

## How to Run a Lab

Each lab is a standalone Python program. Navigate into the chapter folder
and run the main file:

    cd CH01
    python3 main.py

## Requirements

- Python 3.10 or newer
- CH01 additionally requires matplotlib for its growth chart:
  `pip install matplotlib`
- All other chapters use only the Python standard library.

## Course

COSC 2436 - Programming Fundamentals III (Data Structures and Algorithms),
Fall 2026, based on *Grokking Algorithms* by Aditya Bhargava.