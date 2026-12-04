# Why Don't Snakes Have Legs?

*Energy, Climate, and Life — Why Don't Snakes Have Legs?*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** How can we model the kingdom as a grid graph? How do we represent the obstacles?

**Claude:**

**The grid graph.** Represent the kingdom as a graph $`G=(V,E)`$:
- **Vertices:** the cells $`(i,j)`$, $`1\le i,j\le n`$, so $`|V|=n^2`$.
- **Edges:** between cells that share a side, the 4-neighbourhood: $`(i,j)`$–$`(i\pm1,j)`$ and $`(i,j)`$–$`(i,j\pm1)`$. Each interior cell has 4 neighbours, so $`|E|\approx2n^2`$. If diagonal moves are allowed, use the 8-neighbourhood instead.

**Obstacles.** Two equivalent ways:
1. **Delete** the obstacle cells (and their edges) from the graph. The robot can only move through the remaining subgraph.
2. **Mark** them as blocked, for example a Boolean array `grid[i][j] = True` for an obstacle, and skip them during the search. This is how it's done in code: the graph is never built explicitly, because the neighbours of a cell are computed on the fly.

If the remaining graph is disconnected and the exit is not in the same component as the robot, there is no path.

**A modelling choice to make explicit.** The robot "consists of $`k`$ units occupying $`k`$ cells". There are two readings:
- **(a)** We need the shortest route from **any one** of the robot's cells to the exit, for example because any unit reaching the exit counts, or the units can move independently.
- **(b)** The robot is a **rigid** body that must move as a whole without overlapping obstacles. That is a harder problem: one searches in the robot's configuration space, the set of positions where the whole shape fits.

The question's intended solution (next questions) corresponds to reading (a). I'll follow it, but keep (b) in mind.


## Prompt 2

**Zvi:** The robot can start from any of $`k`$ cells. How do we find the shortest path from the robot to the exit at $`(n,n)`$?

**Claude:**

**Multi-source breadth-first search.** We want
```math
d^*=\min_{s\in S}\ d(s,(n,n)),
```
where $`S`$ is the set of $`k`$ robot cells and $`d`$ is the shortest-path distance in the grid graph.

**The naive approach** runs BFS from each of the $`k`$ cells and takes the minimum. That costs $`k`$ times the cost of one BFS.

**The better approach** runs **one** BFS that starts from **all** $`k`$ cells at once:
1. Put all $`k`$ cells in the queue with distance 0.
2. Repeat: take the next cell from the queue, and give each unvisited, unblocked neighbour distance $`+1`$, adding it to the queue.
3. Stop when the exit $`(n,n)`$ is reached. Its distance is $`d^*`$.
4. Record each cell's parent to reconstruct the path. It will start from the robot cell closest to the exit.

This is equivalent to the "super-vertex" trick in the next question. Alternatively, search **backwards** from the exit (a single source) until the first robot cell is reached. Distances in an undirected graph are symmetric.

![Grid heat map of BFS distances with obstacles in black, the robot's 3x3 block at top left, and an orange path to a star at bottom right.](fig/life-why-dont-snakes-have-p02-1.svg)

*Figure 1. Output of the dialogue's program on a 12 × 12 grid. Black cells are obstacles; each free cell shows its breadth-first distance from the nearest of the robot's nine cells (squares); the orange line is one shortest path to the exit (star).*


## Prompt 3

**Zvi:** Why does adding a single new vertex connected to all $`k`$ starting cells solve the problem?

**Claude:**

**The construction.** Add a new vertex $`s^*`$ (a "super-source") and connect it by an edge to each of the $`k`$ starting cells. Call the new graph $`G'`$.

**Why it works.** Every path from $`s^*`$ to the exit in $`G'`$ has the form
```math
s^*\to s\to\cdots\to(n,n)
```
for some start cell $`s\in S`$, because $`s^*`$'s only neighbours are the start cells. Its length is $`1+(\text{length of a path from }s\text{ to the exit in }G)`$. Therefore
```math
d_{G'}(s^*,(n,n))=1+\min_{s\in S}d_G(s,(n,n)).
```
A **single-source** shortest-path search from $`s^*`$ solves the **multi-source** problem. Subtract 1, or give the new edges weight 0, to get $`d^*`$.

**Why this is a good idea.** It reduces a new problem to a known one, with no new algorithm needed. The cost is one BFS on a graph with one more vertex and $`k`$ more edges, instead of $`k`$ separate searches. Starting BFS with all $`k`$ sources in the queue (Q2) is exactly what happens in the first step from $`s^*`$.

The same trick appears everywhere:
- the nearest hospital from any home (multi-source);
- distance transforms in image processing;
- flow networks with many sources and sinks (super-source and super-sink).

![A new orange vertex with arrows to three blue robot cells, and dashed paths from them to the exit.](fig/life-why-dont-snakes-have-p03-1.svg)

*Figure 2. The super-source trick. Joining a new vertex to all k starting cells turns "the shortest path from any of them" into a single-source shortest path, so one breadth-first search replaces k separate ones.*


## Prompt 4

**Zvi:** What is the time complexity of breadth-first search on an $`n\times n`$ grid?

**Claude:**

**$`O(n^2)`$**, linear in the size of the grid.

BFS on a graph with $`|V|`$ vertices and $`|E|`$ edges takes $`O(|V|+|E|)`$ time:
- each vertex enters the queue at most once;
- each edge is examined at most twice, once from each end.

On an $`n\times n`$ grid, $`|V|=n^2`$ and $`|E|\le2n^2`$ (4-neighbourhood) or $`\le4n^2`$ (8-neighbourhood). So BFS takes $`O(n^2)`$ time and $`O(n^2)`$ memory for the distance and parent arrays.

**With $`k`$ sources:**
- the super-source version: $`O(n^2+k)=O(n^2)`$, since $`k\le n^2`$;
- the naive version (one BFS per source): $`O(kn^2)`$, up to $`O(n^4)`$ if the robot is large.

This is optimal up to constants, since in the worst case every cell may have to be examined.


## Prompt 5

**Zvi:** What changes if moving in different directions has different costs?

**Claude:**

Then BFS is no longer correct. BFS finds paths with the **fewest edges**, which equal the shortest paths only when all edges have the same cost. With different costs, for example moving uphill or into the wind is more expensive, we need weighted shortest paths.

**The options:**
1. **Dijkstra's algorithm** (all costs non-negative). Use a priority queue instead of a FIFO queue, and always expand the cell with the smallest tentative distance. It runs in $`O(|E|\log|V|)=O(n^2\log n)`$ on the grid. The super-source trick still works: give the edges from $`s^*`$ cost 0.
2. **Small integer costs** (for example 1 or 2): use **0-1 BFS** or **Dial's algorithm** (bucket queues), which run in $`O(n^2)`$ time.
3. **A\* search**: Dijkstra plus a heuristic estimate of the remaining distance, for example the Manhattan distance to the exit times the minimum step cost. It explores far fewer cells in practice, and it is the standard choice for robot navigation and games.
4. **Negative costs** (a "tailwind" that gives energy back): use Bellman–Ford, unless there are negative cycles, in which case shortest paths are undefined.

**Effects on the shape of the path.**
- If horizontal moves cost $`a`$ and vertical moves cost $`b`$, the shortest path without obstacles still uses the minimum numbers of horizontal and vertical steps (any staircase). The total cost is $`a\,\Delta x+b\,\Delta y`$.
- If **turning** has a cost, as for a real snake or a car, the state must include the direction of motion. The graph then has $`4n^2`$ states (cell, heading), and the optimal paths have **fewer bends**.


## Prompt 6

**Zvi:** Why is the shortest path shaped like a broken line?

**Claude:**

**On a 4-neighbour grid without obstacles**, every shortest path from $`(x_1,y_1)`$ to $`(x_2,y_2)`$ uses exactly $`|\Delta x|`$ horizontal and $`|\Delta y|`$ vertical steps, in any order. These are the **monotone staircase paths**. Their length is the **Manhattan distance** $`|\Delta x|+|\Delta y|`$, and there are $`\binom{|\Delta x|+|\Delta y|}{|\Delta x|}`$ of them. Since the robot can move only horizontally or vertically, any path that is not a straight row or column must turn. **The path is a broken line of axis-parallel segments.**

**With obstacles**, the path also bends to go **around** them. A useful geometric fact holds even in continuous space: the shortest path between two points among polygonal obstacles is a polygonal line whose bends occur only at **corners of obstacles**. It's like a string pulled taut around pegs (the "visibility graph" method).

So the broken line has two causes:
- the **discreteness of the moves**, which gives staircase bends;
- the **geometry of the obstacles**, which gives bends at corners.

BFS returns one particular shortest path, which depends on the order in which neighbours are explored. Many others with the same length usually exist. A path with the fewest turns can be found by including the direction in the state (Q5).

That's the question's joke: the optimal path **looks like a snake**. But this is a resemblance of shape. A snake's body is not a shortest path, and as we'll see, snakes don't move along straight segments.

![Three different staircase paths from bottom-left to top-right corner of an 8x8 grid and a dashed diagonal.](fig/life-why-dont-snakes-have-p06-1.svg)

*Figure 3. With only horizontal and vertical moves, every monotone staircase between two corners has the same length (the Manhattan distance, 16 here), so a shortest path is a broken line and is far from unique; allowing diagonal moves or other costs changes which broken lines win.*


## Prompt 7

**Zvi:** How do real snakes move? Why did snakes lose their legs during evolution?

**Claude:**

**How snakes move.** Snakes use several distinct modes of locomotion (Gray 1946):
1. **Lateral undulation** (serpentine motion): waves of bending travel from head to tail. The body pushes sideways against irregularities in the ground (stones, plants). The whole body follows the same path, like a train on tracks. This is the most common mode.
2. **Concertina:** in narrow tunnels, the snake anchors some parts of the body by bunching them against the walls, and extends others forward.
3. **Rectilinear:** large heavy snakes (pythons, boas) move in a straight line by "walking" on their belly scales, using muscles that lift and pull the skin. They can creep almost silently.
4. **Sidewinding:** on loose sand, desert vipers lift parts of the body and place them sideways, touching the ground only at a few static points. This minimises slipping (Marvi et al. 2014, who also used it to design a snake robot that climbs sand slopes).

On flat smooth surfaces, the belly scales give **anisotropic friction**: it is easier to slide forward than sideways or backward. This lets snakes slither even without obstacles (Hu et al. 2009).

**Why snakes lost their legs.** This is an established evolutionary fact with competing explanations for the *reasons*.
- **The facts.**
  - Snakes evolved from lizards, probably more than 100 million years ago.
  - Fossil snakes with **hind limbs** are known from the Cretaceous. One example is *Najash rionegrina*, a terrestrial snake with robust hind legs and a sacrum (Apesteguía and Zaher 2006).
  - Pythons and boas still have **vestigial pelvic bones and small claw-like spurs**.
  - Snake-like, limb-reduced body forms evolved **independently more than 25 times** among lizards (Wiens et al. 2006). So the transition must be advantageous in some environments.
- **The two main hypotheses about the environment:**
  1. **Burrowing origin.** Legs are a hindrance in tunnels and dense leaf litter, where an elongated body moving by concertina is efficient. Evidence comes from the inner ear of early snakes, which resembles that of burrowing animals (Yi and Norell 2015), and from *Najash*.
  2. **Marine origin.** Elongated, limb-reduced bodies swim by undulation. Some Cretaceous marine snakes with hind limbs are known. Today the burrowing hypothesis is more widely supported, but the debate isn't closed.
- **The genetics.**
  - Hox genes extend "thoracic" (rib-bearing) identity along almost the whole body, which suppresses forelimb formation (Cohn and Tickle 1999).
  - For the hind limbs, a key enhancer of the *Sonic hedgehog* gene (the ZRS) has degenerated in snakes. Replacing the mouse ZRS with the python's version produces **mice with severely reduced limbs** (Kvon et al. 2016).

So the question's playful claim that "snakes move optimally through the labyrinth" should be taken as a metaphor. The biological reasons for leglessness are adaptation to burrowing (or swimming) and developmental genetics, not shortest paths.


## Prompt 8

**Zvi:** Write a Python program that finds the shortest path with breadth-first search and draws it on the grid.

**Claude:**

Here is a program that builds a random grid with obstacles, places a robot of $`k=9`$ cells, finds the shortest path to the exit with multi-source BFS, checks the answer against $`k`$ separate searches, and draws the result.

```python
"""Shortest path from a k-cell robot to the exit (n-1, n-1) on an n x n grid with
obstacles, by multi-source breadth-first search (equivalent to adding a super-source
joined to all k robot cells).  Draws the grid, the robot, and one shortest path."""
from collections import deque
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def bfs_multi(grid, sources, target):
    n = len(grid)
    dist = {s: 0 for s in sources}
    parent = {s: None for s in sources}
    q = deque(sources)
    while q:
        u = q.popleft()
        if u == target:
            break
        for dx, dy in MOVES:
            v = (u[0] + dx, u[1] + dy)
            if 0 <= v[0] < n and 0 <= v[1] < n and not grid[v[0]][v[1]] and v not in dist:
                dist[v] = dist[u] + 1
                parent[v] = u
                q.append(v)
    if target not in dist:
        return None, None
    path, u = [], target
    while u is not None:
        path.append(u); u = parent[u]
    return dist[target], path[::-1]

def random_instance(n=12, k=9, density=0.25, seed=4):
    rng = random.Random(seed)
    grid = [[rng.random() < density for _ in range(n)] for _ in range(n)]
    grid[n-1][n-1] = False
    # the robot: a 3x3 block of k = 9 cells near the top-left corner
    robot = [(i, j) for i in range(1, 4) for j in range(1, 4)][:k]
    for i, j in robot:
        grid[i][j] = False
    return grid, robot

if __name__ == "__main__":
    grid, robot = random_instance()
    n = len(grid)
    d, path = bfs_multi(grid, robot, (n - 1, n - 1))
    print("shortest distance from the robot to the exit:", d)
    # check: the super-source answer equals the minimum over single-source BFS runs
    single = [bfs_multi(grid, [s], (n - 1, n - 1))[0] for s in robot]
    print("min over the k single-source searches:", min(x for x in single if x is not None))
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow([[1 if c else 0 for c in row] for row in grid], cmap="Greys", origin="upper")
    ax.scatter([j for i, j in robot], [i for i, j in robot], s=120, c="tab:blue", label="robot")
    ax.plot([j for i, j in path], [i for i, j in path], "-o", c="tab:red", ms=4, label=f"path ({d} steps)")
    ax.scatter([n - 1], [n - 1], marker="*", s=300, c="gold", edgecolors="k", label="exit")
    ax.legend(loc="upper right", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout(); plt.savefig("snake_path.png", dpi=130)
```

**Output:**
```
shortest distance from the robot to the exit: 16
min over the k single-source searches: 16
```

In this instance (a 12 × 12 grid with 25% obstacles), the path starts from the robot's corner cell nearest the exit. It winds as a staircase around the obstacles to the exit in 16 steps, which equals the Manhattan distance from that cell (no detour was needed). The check confirms that one multi-source search gives the same answer as $`k`$ separate searches.

To experiment:
- change `density` (above about 40% the exit often becomes unreachable, a percolation effect);
- replace `MOVES` with the 8 diagonal moves;
- replace the queue with a priority queue (`heapq`) to handle weighted costs (Q5).


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** Two separate universes:
- **algorithmic:** grid graphs, BFS, the super-source reduction, $`O(n^2)`$ complexity, Dijkstra and A\* for weighted costs, and the geometry of shortest paths (staircases, taut strings around obstacle corners);
- **biological:** snake locomotion (undulation, concertina, rectilinear, sidewinding), fossil snakes with legs, and the developmental genetics of limb loss (Hox, the ZRS enhancer).

**Discourse $`\mathcal D`$.** The question's title and punchline ("snakes move optimally through the labyrinth") are playful discourse. A good answer enjoys the joke while separating the **resemblance of shape** (the broken-line path) from the **biological explanation** (adaptation to burrowing or swimming, and genetics). The question of why snakes lost their legs also exposes a typical feature of evolutionary discourse: established facts (fossils, genetics) coexist with competing adaptive stories (burrowing versus marine origin).

**Learner $`\mathcal L`$.** The algorithmic part followed a clean path:
- model (Q1);
- reduce (Q2–Q3);
- analyse (Q4);
- generalise (Q5);
- interpret (Q6);
- implement and verify (Q8).

The biological question (Q7) required a different mode of thinking: weighing evidence and hypotheses rather than proving correctness.

**Dynamics.** The central idea is the **super-source reduction** (Q3): turning a new problem into a known one by changing the graph rather than the algorithm. That is a transferable skill across many areas of computer science. The program then verified the reduction empirically, since one multi-source search matched $`k`$ single-source searches.

**What's missing.**
- The **rigid-robot** interpretation (Q1, reading b), which turns the problem into motion planning in configuration space and is closer to real robotics.
- Turning costs, which would make paths smoother and more snake-like.
- A biological question the learner could have asked: do snakes actually follow efficient paths? Studies of snake navigation and of snake-inspired robots exist, and would connect the two halves of the question with evidence rather than metaphor.
