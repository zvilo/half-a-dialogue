# The 15-Puzzle, BFS, and DFS

*Graph Algorithms · Dialogue 61 of 113*

**Learner:** Which search should solve the 15-puzzle?

**ChatGPT:** Breadth-first search finds the shortest path when every move costs one. Depth-first search uses a different exploration order and needs duplicate-state handling. A* with Manhattan distance can reduce the explored state space while preserving optimality.

**Learner:** What should I check before searching?

**ChatGPT:** Compare the board's inversion parity and the blank row parity with the goal. For the usual even-width board they give an invariant that can reject unreachable instances.

[All ChatGPT dialogues](README.md)
