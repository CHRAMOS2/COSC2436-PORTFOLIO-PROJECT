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
   - Breadth first search checks everything one layer at a time, like asking your direct friends first before asking their friends. The queue acts like a waiting line in first in, first out order so you check closer connections before moving farther out. This layer by layer check helps find the shortest path by number of steps.

2. **Two people in your network each know the other. Walk through what happens without the searched set.**
If person A and person B both know each other and there is no searched set, person A adds person B to the queue and person B adds person A right back. They keep putting each other back into the line over and over again. Because nothing marks them as already visited, the program loops forever until it gets stuck or crashes.

3. **Where does this show up in real software?**
   - Social apps use breadth first search for features like friend suggestions by checking people who are one or two steps away in your network. It also shows up in map and routing tools when finding the fewest stops or hops between two places. Checking nearby connections first makes finding close matches much faster.