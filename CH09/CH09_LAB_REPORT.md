# Lab Report — Chapter 9: Dijkstra's Algorithm


## Test Results



```=== Part 1: Book's Start/A/B/Finish graph ===
{'start': 0, 'a': 5, 'b': 2, 'finish': 6}
{'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
['start', 'b', 'a', 'finish']
=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS path (fewest hops):
['twin_peaks', 'a', 'b', 'golden_gate']
Dijkstra path (lowest cost):
['twin_peaks', 'c', 'd', 'e', 'golden_gate']
Dijkstra total cost:
12
=== Part 3: Negative-weight edge breaks Dijkstra ===
{'start': 0, 'a': 2, 'b': -8, 'finish': 6}
{'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
['start', 'a', 'b', 'finish']

```

## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**
   - Dijkstra's algorithm finds the lowest cost path from a starting spot to every other spot on a map or network. At each step, you look at all reachable spots you have not finished yet, pick the one with the lowest total cost so far, and check if going through it gives a cheaper way to reach its neighbors. Repeating that until you visit every spot leaves you with the cheapest route and total cost to each place.

2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**
   - Picking the cheapest unprocessed spot next guarantees that once you lock in a spot, no other path can sneak in later with a smaller total cost, since edge costs are non negative. If you went in name or list order instead, you could process a longer or pricier route first and miss a faster shortcut through a cheaper spot. Always taking the lowest cost option next keeps your shortest path guarantees intact.

3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**
   - In real routing software, edge costs can come from travel time, distance, current traffic, fuel use, or network delay. If you change the weights from distance to current drive time, the exact same algorithm can pick a different route that avoids heavy traffic even if it is a few miles longer. You do not have to rewrite the algorithm itself, you just feed in the new numbers you care about most.