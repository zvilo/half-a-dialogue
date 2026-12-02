# Solving a Labyrinth

*Graph Algorithms — Solving a Labyrinth*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is a labyrinth?

**Claude:**

A **labyrinth** is a structure of paths and walls in which one must find a way, usually from an entrance to a goal or exit. Two meanings are worth distinguishing:
- In the classical sense, a labyrinth is **unicursal**: a single winding path with no branches, leading inevitably to the center (the Cretan labyrinth on ancient coins, the pavement labyrinth of Chartres Cathedral). It's a path for walking or meditation, not a puzzle.
- A **maze** is **multicursal**: it has branches, dead ends and possibly loops, and the challenge is to choose the right way. In everyday language "labyrinth" often means a maze, as in the myth of Theseus, who escaped Daedalus' labyrinth with Ariadne's thread.

**Mathematical model.** A maze is a graph: junctions and dead ends are vertices, corridors are edges. Solving it means finding a path from the start vertex to the goal. A maze drawn on a grid is a subgraph of the grid graph; a "perfect" maze (exactly one path between any two cells) is a spanning tree of the grid.


## Prompt 2

**Zvi:** I'd like to know more about constructing and solving labyrinths from an algorithmic perspective.

**Claude:**

Here's an overview of both sides.

**Generating mazes (spanning trees of a grid)**
- **Randomized depth-first search** ("recursive backtracker"): carve a path, backtrack at dead ends. Produces long, winding corridors with few branches.
- **Randomized Prim's / Kruskal's algorithms:** random minimum spanning trees. Produce many short dead ends.
- **Wilson's algorithm:** loop-erased random walks; generates a **uniformly random** spanning tree, i.e. every perfect maze is equally likely (Aldous–Broder does the same, more slowly).
- **Adding loops:** remove a few extra walls to get multiple solutions (braided mazes), which defeats some solving strategies.

**Solving mazes**
- **BFS:** shortest path in $O(V+E)$ time; needs a map of the maze.
- **DFS / backtracking:** finds a path with little memory, not necessarily the shortest.
- **A\***: BFS guided by a heuristic (Manhattan or Euclidean distance to the goal); much faster in practice for large open mazes.
- **Wall follower** (keep a hand on the wall): works for simply connected mazes (no loops around the goal), needs no memory or map.
- **Pledge algorithm:** a wall follower with a turn counter; escapes any maze from the inside, even with loops, as long as the exit is on the outer boundary.
- **Trémaux's algorithm (1882):** mark each passage when you enter it; never take a passage marked twice. It works for **every** maze, even with loops, using only local marks, and it's essentially DFS executed by a walker inside the maze.
- **Dead-end filling:** repeatedly fill in dead ends until only the solution remains (needs a map).

**A historical note.** Claude Shannon built "Theseus" (1950), a mechanical mouse that learned a maze by trial and error and then ran it directly, one of the first demonstrations of machine learning.


## Prompt 3

**Zvi:** This is great. I'm interested in the version where the labyrinth changes through time. Can you design a general labyrinth where the edges change through time? I'd like to have a simple mechanism that solves such a labyrinth.

**Claude:**

Yes. A clean general model is a **periodic temporal graph**, and a simple, exact solving mechanism is **search over (position, time) states**.

**The labyrinth.** A grid graph (or any graph) where each edge (door) $e$ has a schedule: it's open at time $t$ iff
$$
(t+\varphi_e)\bmod p_e\in O_e,
$$
with period $p_e$, phase $\varphi_e$, and a set $O_e$ of open phases. Rotating walls, doors that open every few seconds, bridges that rise and fall are all instances. Moving along an open edge takes one time unit; the walker may also **wait** in place (or, in a harder variant, may not).

**Solving: the time-expanded graph.** Let $L=\operatorname{lcm}_e(p_e)$; the whole maze repeats with period $L$. Define states $(v,\tau)$ with $\tau=t\bmod L$. From $(v,\tau)$:
- **wait:** go to $(v,\tau+1)$;
- **move:** go to $(w,\tau+1)$ if edge $vw$ is open at time $\tau$.

Run **BFS** from $(s,0)$ until reaching any $(\text{exit},\tau)$. The BFS depth is the earliest arrival time, and the path gives the route with its waiting times.

**Why it's correct and fast.** The state space has $|V|\cdot L$ states, and BFS explores each once: $O\big((|V|+|E|)\,L\big)$. Since the schedule is periodic, revisiting $(v,\tau)$ later can never help, which is why the search terminates. Without waiting, the same search works (just omit the wait move), but now the answer can be "no route at all," which BFS detects when the queue empties.

**Variants**
- Non-periodic schedules: use Dijkstra on (vertex, time) with the rule "earliest departure along each open edge"; with waiting allowed and FIFO edges, earliest-arrival paths are found in polynomial time (as in train timetables).
- Doors controlled by the walker (levers): add the lever states to the search state; the state space multiplies by $2^{\#\text{levers}}$, which is where these puzzles become hard.


## Prompt 4

**Zvi:** In this maze, we assume the graph is a subgraph of an @@M0@@ grid embedded in the plane, and distances are measured according to the Euclidean metric. Suppose there are bombs @@M1@@ in several nodes. Each bomb has a number @@M2@@ indicating its explosion radius and a timer @@M3@@ showing when it will explode after activation.

The solver can activate the bomb, but he needs to escape the radius of destruction. If the distance from the bomb is less than @@M4@@, the solver dies in the explosion. When the bomb explodes, it turns the maze structure into empty space, and therefore the solver may use the Euclidean shortest path. I'd like you to write a general algorithm for such a maze and then generate an algorithm to solve it. By solving, I mean finding the fastest route to escape the maze.

**Claude:**

Here's a general model and an exact algorithm, followed by an implementation and an example.

**Model**
- The maze is a subgraph $G$ of the $n\times n$ grid; moving along an edge takes one time unit.
- Bombs sit at nodes $b$, each with radius $r_b$ and timer $t_b$. The solver may **activate** a bomb when standing on its node (instantaneous). It explodes $t_b$ time units later.
- At the moment of the explosion, the solver must be at Euclidean distance $\ge r_b$ from $b$, or dies.
- After the explosion, the **disk of radius $r_b$ around $b$ becomes open space**: within it the solver can walk in straight lines, at Euclidean speed 1. (If you prefer the reading in which one explosion clears the whole maze, it's the special case $r_b=\infty$ for the open-space effect; then the best plan is "reach a bomb, survive, walk straight to the exit," and the algorithm below simplifies to one Dijkstra per bomb.)
- Goal: reach the exit as early as possible.

**State space.** A state is (position, set of exploded bombs); assume one active bomb at a time (the general case adds the active bomb and its deadline to the state). From a state:
1. **Walk** along an edge of $G$ (cost 1), or, inside an exploded disk, straight to any point of the same disk (cost = Euclidean distance; a disk is convex, so the segment stays in open space).
2. **Activate** the bomb at the current node (if not yet exploded): compute, with Dijkstra limited to time $t_b$, all positions reachable before the explosion; for each such position $p$ with $|p-b|\ge r_b$, go to the state $(p,\text{exploded}\cup\{b\})$ at cost $t_b$ (walk there and wait).

**Algorithm.** Dijkstra on this state space, from (start, $\varnothing$) until the exit is popped. The first time the exit is reached is optimal, since all costs are non-negative. Complexity: $O(2^{|B|}\cdot|V|\cdot\text{(work per state)})$ in the worst case, exponential only in the number of bombs; with few bombs it's fast.

```python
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
```

**Example (a $12\times12$ perfect maze, start $(0,0)$, exit $(11,11)$).** The maze path is 50 steps long. With bombs $\{(1,1):r=2.5,t=4;\ (5,4):r=5,t=7;\ (8,9):r=4,t=5\}$, the optimal plan takes **40.24** time units:
1. walk to the bomb at $(1,1)$ (6 steps) and activate it;
2. walk to $(0,4)$, at distance $\sqrt{10}\approx3.16\ge2.5$, and wait for the explosion at time 10;
3. step back into the cleared disk and cut straight across it from $(0,3)$ to $(3,0)$ (length $3\sqrt2\approx4.24$), reaching a part of the maze that was otherwise far away;
4. follow the maze to the exit.

In other configurations the bombs don't help (the solver would lose more time escaping the blast than the explosion saves), and the algorithm correctly ignores them: for bombs at $(2,1)$, $(6,6)$, $(9,3)$ with radii $3$, $4.5$, $2$ and timers $4$, $6$, $3$, the best time is the plain 50.

**Extensions**
- If explosions also open space **between** overlapping disks, connect points in the union of disks by straight segments that stay in the union (a visibility-graph computation).
- Several active bombs at once: add (bomb, deadline) pairs to the state.
- Bombs that destroy the exit, or chain reactions (a blast that triggers another bomb), fit the same framework as extra transitions.
