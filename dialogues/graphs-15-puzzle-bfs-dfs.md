# The 15-Puzzle, BFS, and DFS

*Graph Algorithms — The 15-Puzzle, BFS, and DFS*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Who invented the “15 Puzzle”?

**Claude:**

The 15 Puzzle was invented by **Noyes Palmer Chapman**, a postmaster in Canastota, New York, around 1874. Copies circulated locally, reached Hartford and Boston, and in early 1880 the puzzle became a sudden craze across the United States and Europe.

**Sam Loyd**, the famous American puzzle maker, claimed for decades (from the 1890s on) that he had invented it, and he popularized the story of a 1,000-dollar prize for solving the version with 14 and 15 swapped. Historians Jerry Slocum and Dic Sonneveld, in *The 15 Puzzle* (2006), showed that Loyd had nothing to do with its invention, and that the prize story is unsupported.

The mathematics was settled almost immediately: in 1879, **W. W. Johnson and W. E. Story** published in the *American Journal of Mathematics* a proof that exactly half of all arrangements can be solved, including a proof that the 14–15 swap can't.


## Prompt 2

**Zvi:** Can you describe the rules of the puzzle?

**Claude:**

**The board.** A $`4\times4`$ frame holding 15 square tiles numbered 1 to 15, with one empty cell.

**A move.** Slide a tile adjacent to the empty cell (horizontally or vertically) into it. Equivalently, the empty cell moves to a neighboring position.

**The goal.** From a scrambled arrangement, reach the ordered position:
```
 1  2  3  4
 5  6  7  8
 9 10 11 12
13 14 15  _
```

**The famous variant.** Start from the ordered position with 14 and 15 swapped. It looks one step away from solved, but it's impossible.

**Why (the invariant).** Number the cells and view an arrangement as a permutation, with the blank as a 16th tile. Each move is a transposition (blank with a tile), so it flips the permutation's parity, and it also moves the blank one step, which flips the color of its cell on a checkerboard coloring. So "parity of the permutation + color of the blank's cell" never changes. Swapping 14 and 15 with the blank in place changes the parity but not the blank's position, so it violates the invariant. Exactly half of the $`16!`$ arrangements are reachable from the solved one, and all of those are reachable.

![Two 4x4 sliding-tile boards; on the right tiles 14 and 15 are swapped and coloured orange.](fig/graphs-15-puzzle-bfs-dfs-p02-1.svg)

*Figure 1. The 15-puzzle's solved position and Sam Loyd's famous challenge with 14 and 15 swapped. Each move is a transposition with the blank, and the parity of the permutation together with the blank's row is invariant, so exactly half of the 16! arrangements are reachable and the 14–15 position is not.*


## Prompt 3

**Zvi:** Can you explain why it was impossible to write a patent for this game?

**Claude:**

The reason that's documented is ordinary patent law, not mathematics. Chapman applied for a patent in 1880 for a "Block Solitaire Puzzle," and it was rejected, most likely because it was too similar to an earlier patent: Ernest U. Kinsey's "Puzzle-Blocks" (US patent 207,124, granted in 1878), which already covered sliding numbered blocks in a frame. A patent requires novelty, and the idea wasn't new.

**Loyd's version of the story** is more colorful: he claimed that the patent office asked for a working model demonstrating a solution, and since the 14–15 version can't be solved, no model could be produced, so he couldn't get a patent. It's a good joke about the impossibility, but it's one of Loyd's tales, and he never applied for a patent on the puzzle as far as historians know.


## Prompt 4

**Zvi:** Don't you find it a little funny that Sam Loyd could not write a patent for his 14-15 Puzzle? Can you suggest a way to write a patent on it anyway?

**Claude:**

It is funny, especially since Loyd's claimed obstacle was the puzzle's most famous feature. Some ways one could have tried (this is playful, not legal advice, and today the basic puzzle is long in the public domain):

1. **Patent the mechanism, not the game.** Patents protect devices. A frame in which tiles are held by interlocking grooves, so they slide but can't be lifted out (preventing "solving" by picking tiles up), is a concrete mechanical invention. Later sliding puzzles were patented for exactly such mechanisms.
2. **Patent a variant with a new feature.** For example, a tile that can be flipped over, carrying "14" on one side and "15" on the other; flipping changes the parity, which makes the 14–15 position solvable. The novelty is the parity-switching tile, and it turns the impossibility into the selling point.
3. **Claim the puzzle with its starting arrangement and instructions.** Puzzle patents often claim the apparatus together with its intended use. Utility doesn't require the goal to be achievable: a puzzle is useful as a puzzle, so "unsolvable" isn't a legal obstacle, and the patent office doesn't demand that a model reach the solution.
4. **A design patent** protects the ornamental appearance of a specific product (shape, decoration), which needs only novelty of design, not of function.

What can't be patented is the mathematical fact itself: the parity theorem is a discovery about permutations, and abstract ideas and mathematical truths aren't patentable.


## Prompt 5

**Zvi:** I'd like to invent a puzzle in the spirit of the 15-Puzzle. There are several degrees of freedom. The first is the board itself: we can change the grid into a subgraph of the grid by deleting some vertices, or we can imagine that the board is a general graph. Second, we can change the rules by allowing repeated numbers, which makes the game easier. I would like you to solve the game using the Breadth-first search (BFS) strategy. A complete example should be rather small since the graph of all possibilities tends to be exponentially big.

**Claude:**

Let's set up the generalized puzzle and solve small cases with BFS.

**General setting.**
- A graph $`G`$ (the board). The grid with some vertices deleted, or any graph.
- Tiles with labels on some vertices, possibly with **repeated labels**; empty vertices elsewhere.
- A move: slide a tile along an edge into an adjacent empty vertex.
- The **state graph** has all arrangements as vertices and moves as edges. BFS from the start finds a shortest solution and the whole reachable set.

```python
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
```

**Results (I ran this)**
- **$`2\times3`$, tiles 1–5, one blank:** 360 reachable states out of $`6!=720`$, exactly half (the parity invariant), and the farthest positions need **21 moves**.
- **$`3\times3`$ minus a corner, labels $`1,1,2,2,3,3,4`$ and one blank:** all $`8!/(2!\,2!\,2!)=5040`$ distinguishable arrangements are reachable, with maximum distance **26**. Repeated labels destroy the parity obstruction: swapping two identical tiles costs nothing, so every arrangement has an even-parity representative. That's why repeated numbers make the game easier, as you said.
- For comparison, the classic $`3\times3`$ (8-puzzle): 181,440 reachable states (half of $`9!`$), maximum distance 31.

**DFS vs BFS.** DFS uses little memory but finds long, non-shortest solutions; BFS finds shortest solutions but stores the whole frontier. For larger boards (the 15-puzzle has $`16!/2\approx10^{13}`$ states), the standard compromise is **IDA\*** (iterative-deepening A\*) with a heuristic like the Manhattan distance (Korf, 1985). Finding a *shortest* solution for the general $`n\times n`$ puzzle is NP-hard (Ratner and Warmuth, 1990), although finding *some* solution is easy.


## Prompt 6

**Zvi:** In the original puzzle, there is only one empty space. I would like to have several empty spaces. For example, if we have two empty spaces, then the original 14-15 Puzzle becomes 13-14 puzzle, which is solvable. I'd like you to give an example where there are two empty spaces, but a game is still unsolvable.

**Claude:**

Here's one on a board that's a subgraph of the grid: the **ring**, a $`3\times3`$ grid with the center removed. Its 8 cells form a cycle. Put 6 tiles and 2 blanks on it.

**Why it's unsolvable for some targets.** On a cycle, a tile can only move along the cycle, and tiles can never pass each other: there's no room to overtake. So the **cyclic order** of the tiles is an invariant. Any target whose cyclic order differs from the start is unreachable, for example:
```
start:  1 2 3          target:  2 1 3
        6 . 4                   6 . 4
        5 _ _ (two blanks       5 _ _
               on the ring)
```
(with the center "." removed). Swapping 1 and 2 changes the cyclic order, so it can't be done, no matter how many blanks there are, as long as the board is a cycle.

**BFS check.** From one arrangement of 6 labeled tiles and 2 blanks on the ring, exactly 168 of the $`8!/2!=20{,}160`$ arrangements are reachable: choose the positions of the 2 blanks ($`\binom82=28`$ ways) and one of the 6 rotations of the cyclic order. So almost all targets are unsolvable.

**Contrast.** On the full $`3\times3`$ grid with 2 blanks, BFS shows that all $`9!/2!=181{,}440`$ arrangements are reachable (maximum distance 24), and similarly for the $`2\times3`$ board. The difference is that the full grid has cycles that cross each other, which lets tiles overtake.


## Prompt 7

**Zvi:** Can you write a simple criterion that determines if you can solve the puzzle with a single space on general graphs? If so, what about two empty spaces on a general graph, and so on?

**Claude:**

Yes for one blank, thanks to a beautiful theorem of **Richard Wilson (1974)**. For several blanks, there's an efficient algorithm and a simple criterion for the main case.

**One blank (Wilson's theorem).** Let $`G`$ be a **2-connected** graph (no single vertex whose removal disconnects it).
1. If $`G`$ is a **cycle**: tiles can only rotate; the reachable arrangements are the cyclic shifts.
2. If $`G`$ is the exceptional graph $`\theta_0`$ (7 vertices: a hexagon plus one extra vertex joined to two opposite corners, i.e. two vertices joined by three paths of lengths 2, 3 and 3): the reachable permutations of the 6 tiles form a group isomorphic to $`PGL(2,5)`$, of order 120.
3. Otherwise, if $`G`$ is **bipartite**: the reachable arrangements (with the blank at a given vertex) are exactly the **even** permutations, exactly as in the 15-puzzle (the grid is bipartite). In general, an arrangement is reachable iff the parity of the permutation equals the parity of the blank's distance from its starting vertex.
4. Otherwise (**non-bipartite**, i.e. containing an odd cycle): **every** arrangement is reachable.

So the criterion is: check 2-connectivity, cycle, $`\theta_0`$, and bipartiteness, and compute one permutation parity, all in linear time.

**If $`G`$ isn't 2-connected,** decompose it into its 2-connected blocks. Tiles can't freely cross cut vertices, which adds constraints on which tiles can reach which blocks. Kornhauser, Miller and Spirakis (1984) gave a polynomial-time algorithm for the general case ("pebble motion on graphs") and showed that when a solution exists, one with $`O(n^3)`$ moves exists.

**Two or more blanks.**
- On a **cycle**, the cyclic order of tiles is invariant, as in the previous example, regardless of the number of blanks (as long as at least one tile remains).
- On a **2-connected graph that isn't a cycle**, two blanks remove the parity obstruction, and every arrangement becomes reachable. My BFS checks agree on small grids ($`2\times3`$ and $`3\times3`$ with 2 blanks: everything reachable). As I understand Kornhauser, Miller and Spirakis's analysis, this holds in general, but if you need it as a theorem, check their paper for the exact statement.
- On general graphs with $`k`$ blanks, their algorithm decides solvability in polynomial time; the structure depends on how blanks can be brought into the blocks.

**Repeated labels** (your other variation) only make solvability easier: if two tiles share a label, every parity condition disappears, because swapping them changes the parity at no cost.
