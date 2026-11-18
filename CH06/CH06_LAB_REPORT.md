# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output for all three searches — reachable, distance, and full path.*

```text
Part 3 (Is Order Valid): True
Part 3 (Computed Order): ['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']
Part 1 (Manufacturing): True
Part 1 (Python): True
Part 2 (Distance to Manufacturing): 2
Part 2 Bonus (Path to Python): ['you', 'claire', 'thom', 'diego']
Part 3 (Is Order Valid): True
Part 3 (Computed Order): ['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']
```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - *Asking your friends, then their friends, is exactly it. Say what the queue corresponds to.*
   - a strategy where you explore your surroundings layer by layer, spreading out evenly like ripples in a pond, rather than picking one path and running down to the very end of it.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
- the search falls into an infinite loop, causing the computer to crash or get stuck forever.

3. **Where does this show up in real software?**
   - *"People you may know," shortest routes, network hops — pick one and say how it maps.*
   -Apps like Google Maps and Apple Maps represent cities as massive networks where intersections are nodes and roads are connections.
