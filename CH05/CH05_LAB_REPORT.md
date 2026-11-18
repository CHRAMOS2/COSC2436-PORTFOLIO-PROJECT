# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your cache hit/miss output and your collision comparison.*

```text
10
20
None
0.6
6
3
8
4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - *Mailboxes in a lobby, or a coat check, both work. Say what the hash function corresponds to.*
   - Imagine you run a massive library with millions of books, and a reader walks in asking for a specific book. Libraries use a system to find that specific book in their data.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
- Lookups slow down dramatically when a poor hash function sends too many different keys to the exact same slot, forcing the computer to search through a long list of items one by one.


3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
- I experience caching every day when web browsers save website pictures
