# Solving a Labyrinth

*Graph Algorithms · Dialogue 68 of 113*

**Learner:** How can I solve a moving maze?

**ChatGPT:** Represent each state as $(v,t)$, with a transition for moving or waiting when the corresponding cell is available. Search this time-expanded graph from the initial state.

**Learner:** Can the graph remain finite?

**ChatGPT:** For a periodic maze, store only $t\bmod T$. The earliest arrival is then a shortest-path problem on at most $T$ copies of the spatial vertex set.

[All ChatGPT dialogues](README.md)
