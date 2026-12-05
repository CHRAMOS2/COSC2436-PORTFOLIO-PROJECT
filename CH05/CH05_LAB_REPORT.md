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
   - *A hash table stores items in numbered slots so you can find them fast using a key like a name or ID. The hash function is like a rule that turns that key into a slot number, kind of like how a coat check tag or library call system points straight to the right spot. Because you jump right to the slot instead of checking everything one by one, lookups are usually super quick.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
- Lookups slow down when too many keys land in the same slot, which is called a collision. A weak hash function or a table that is too full can pack lots of items into one bucket or chain. When that happens, the program has to search through those extra items one by one instead of getting an instant answer.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
Web browsers use caching when they save images or page files on your device so pages load faster next time. Apps and streaming services also cache recent data or media so they do not have to download the same thing over and over. Saving recent results ahead of time helps apps feel smoother and use less data.