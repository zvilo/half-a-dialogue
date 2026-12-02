# Algorithms and Graphs

*Mathematical Background Using AI Prompts · Dialogue 112 of 113*

**Learner:** When should I store a graph as an adjacency list?

**ChatGPT:** Lists store sparse graphs in $O(n+m)$ space and iterate neighbors directly. A matrix uses $O(n^2)$ space and checks any given edge in constant time.

**Learner:** How do I choose a shortest-path algorithm?

**ChatGPT:** Use BFS for unit weights and Dijkstra's algorithm for nonnegative weights. With negative edges use an algorithm that allows them and detect reachable negative cycles where relevant.

[All ChatGPT dialogues](README.md)
