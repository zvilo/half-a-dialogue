# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The 15-Puzzle, BFS, and DFS  [graphs-15-puzzle-bfs-dfs], prompt 5
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-15-puzzle-bfs-dfs-p5
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from collections import deque

def grid(r, c, remove=()):
    V = [(i, j) for i in range(r) for j in range(c) if (i, j) not in remove]
    idx = {v: k for k, v in enumerate(V)}
    adj = [[] for _ in V]
    for (i, j), k in idx.items():
        for di, dj in [(1, 0), (0, 1)]:
            w = (i + di, j + dj)
            if w in idx:
                adj[k].append(idx[w]); adj[idx[w]].append(k)
    return V, adj

def bfs(adj, start, goal=None):
    """States are tuples of labels, 0 = empty. Returns distances (and a path to goal)."""
    dist, parent = {start: 0}, {start: None}
    q = deque([start])
    while q:
        s = q.popleft()
        if s == goal:
            break
        for v, t in enumerate(s):
            if t == 0:
                for u in adj[v]:
                    if s[u] != 0:
                        l = list(s); l[v], l[u] = l[u], 0; ns = tuple(l)
                        if ns not in dist:
                            dist[ns] = dist[s] + 1; parent[ns] = s; q.append(ns)
    path = None
    if goal in dist:
        path, s = [], goal
        while s is not None:
            path.append(s); s = parent[s]
        path.reverse()
    return dist, path

# Example 1: the 2x3 puzzle (5 tiles, one blank)
V, adj = grid(2, 3)
dist, path = bfs(adj, (1, 2, 3, 4, 5, 0))
print(len(dist), max(dist.values()))

# Example 2: 3x3 board with a corner removed, labels repeated
V, adj = grid(3, 3, remove={(2, 2)})
dist, _ = bfs(adj, (1, 1, 2, 2, 3, 3, 4, 0))
print(len(dist), max(dist.values()))
