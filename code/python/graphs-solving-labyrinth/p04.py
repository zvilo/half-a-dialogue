# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Solving a Labyrinth  [graphs-solving-labyrinth], prompt 4
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-solving-labyrinth-p4
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import heapq, math, random, itertools

def make_maze(n, seed=0, extra=0.1):
    """Random spanning-tree maze on an n x n grid (randomized DFS) plus a few extra openings."""
    rng = random.Random(seed)
    V = [(x, y) for x in range(n) for y in range(n)]
    E = set(); seen = {(0, 0)}; stack = [(0, 0)]
    while stack:
        x, y = stack[-1]
        nb = [(x+dx, y+dy) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))
              if 0 <= x+dx < n and 0 <= y+dy < n and (x+dx, y+dy) not in seen]
        if nb:
            w = rng.choice(nb); E.add(frozenset(((x, y), w))); seen.add(w); stack.append(w)
        else:
            stack.pop()
    for (x, y) in V:
        for w in ((x+1, y), (x, y+1)):
            if w in seen and rng.random() < extra: E.add(frozenset(((x, y), w)))
    adj = {v: [] for v in V}
    for e in E:
        a, b = tuple(e); adj[a].append(b); adj[b].append(a)
    return V, adj

def dijkstra(adj_fn, src, limit=math.inf):
    dist = {src: 0.0}; pq = [(0.0, src)]
    while pq:
        d, v = heapq.heappop(pq)
        if d > dist[v] or d > limit: continue
        for w, c in adj_fn(v):
            nd = d + c
            if nd < dist.get(w, math.inf) and nd <= limit:
                dist[w] = nd; heapq.heappush(pq, (nd, w))
    return dist

def solve(V, adj, start, exit_, bombs):
    """bombs: dict node -> (radius, timer). After a bomb explodes, every node within its radius
    is 'open space': any two such nodes are joined by a straight segment of Euclidean length.
    State = (node, frozenset of exploded bombs); one bomb active at a time.
    Returns (best time, plan)."""
    def moves(node, exploded):
        for w in adj[node]: yield w, 1.0
        for b in exploded:
            r = bombs[b][0]
            if math.dist(node, b) <= r:
                for w in V:
                    if w != node and math.dist(w, b) <= r:
                        yield w, math.dist(node, w)
    start_state = (start, frozenset())
    dist = {start_state: 0.0}; prev = {start_state: None}; pq = [(0.0, start_state)]
    while pq:
        d, (v, ex) = heapq.heappop(pq)
        if d > dist[(v, ex)]: continue
        if v == exit_:
            plan = []; s = (v, ex)
            while s: plan.append((round(dist[s], 3), s[0], sorted(s[1]))); s = prev[s]
            return d, plan[::-1]
        succ = [((w, ex), c) for w, c in moves(v, ex)]
        if v in bombs and v not in ex:                     # activate the bomb here
            r, t = bombs[v]
            reach = dijkstra(lambda u: moves(u, ex), v, limit=t)
            for p, dp in reach.items():
                if math.dist(p, v) >= r:                    # safe when it explodes
                    succ.append(((p, ex | {v}), t))         # walk there, wait until explosion
        for s2, c in succ:
            nd = d + c
            if nd < dist.get(s2, math.inf):
                dist[s2] = nd; prev[s2] = (v, ex); heapq.heappush(pq, (nd, s2))
    return math.inf, None
