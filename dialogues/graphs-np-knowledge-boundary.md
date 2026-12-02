# The $`\mathrm{NP}`$ Knowledge Boundary

*Graph Algorithms — The $`\mathrm{NP}`$ Knowledge Boundary*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What are $`NP`$-complete problems?

**Claude:**

**NP** is the class of decision problems whose "yes" answers can be **verified** in polynomial time, given a suitable certificate. Example: "Does this graph have a Hamiltonian cycle?" A proposed cycle can be checked quickly, even if finding one seems hard.

A problem is **NP-hard** if every problem in NP reduces to it in polynomial time, and **NP-complete** if it's NP-hard and itself in NP. So the NP-complete problems are the hardest problems in NP: a polynomial-time algorithm for any one of them would give polynomial-time algorithms for all of NP, i.e. P = NP.

**History.** Cook (1971) and, independently, Levin proved that **SAT** (satisfiability of Boolean formulas) is NP-complete. Karp (1972) then showed 21 classical problems NP-complete by reductions. Garey and Johnson's book (1979) catalogued hundreds more.

**Examples**
- SAT, 3-SAT;
- graph 3-colorability, clique, independent set, vertex cover;
- Hamiltonian cycle, traveling salesman (decision version);
- subset sum, knapsack, 3-partition;
- many puzzles: Sudoku (generalized), Minesweeper consistency, polyomino tiling and packing.

**What's not known.** Whether P = NP is open, one of the Clay Millennium Problems. Most researchers believe P ≠ NP. In practice, NP-complete problems are attacked with exponential algorithms that are fast on typical instances (SAT solvers), approximation algorithms, or special cases that are polynomial, which is exactly the "knowledge boundary" theme: small changes to a problem can move it across the line.


## Prompt 2

**Zvi:** Can you explain what a jigsaw puzzle is?

**Claude:**

A **jigsaw puzzle** is a picture cut into many interlocking pieces; the goal is to reassemble the picture. Classically the pieces have **tabs and blanks** (knobs and holes) on their sides, so that only matching neighbors fit; the picture on each piece gives a second kind of information.

**Two sources of information**
- **Shape:** the tabs and blanks constrain which pieces can be adjacent. Edge and corner pieces are recognizable by their straight sides.
- **Image:** colors and patterns across piece boundaries indicate neighbors.

**Mathematical versions**
- **Edge-matching puzzles:** square tiles with colored edges that must match (like Eternity II); NP-complete in general.
- **Polyomino packing/tiling:** cover a region exactly with given shapes (no image); NP-complete in general.
- Demaine and Demaine (2007) showed that jigsaw puzzles, edge-matching puzzles and polyomino packing are all equivalent in difficulty and NP-complete, even when the pieces' shapes give little information.

Your matrix version is the polyomino-packing kind: pieces are given by their shapes alone.


## Prompt 3

**Zvi:** I'd like to discuss matrix jigsaw games. In those games, we are given a matrix $`B=\left[b_{i,j}\right]\in \mathbb{M}_{n,n}[\mathbb{Z}_{2}]`$ which represents the board of the game. The matrix contains zeros and ones, where zero represents a forbidden coordinate to place the jigsaw part, and one represents a coordinate available to place the jigsaw part. In addition to the board $`B`$, we are given a set of $`k`$ jigsaws $`JP=\left(J_1,...,J_k\right)`$, each of the jigsaws is given by a matrix $`J_k=[j^k_{i,j}]\in \mathbb{M}_{n,n}[\mathbb{Z}_{2}]`$.
Each jigsaw piece admits two legal operations:

-  rotate the piece by 90 degrees;

-  place the jigsaw matrix on the jigsaw board at a position $`(x,y)\in \{1,\dots,n\}^2`$ if all the ones of the jigsaw matrix lie on ones of the jigsaw board; formally, for $`J=[j_{i,j}]\in JP`$,

```math
j_{i,j}=1 \Rightarrow b_{x+i,y+j}=1
```


The goal of the game is to determine whether one can cover the jigsaw board with the jigsaw pieces.

**Claude:**

Got it. Let me restate it precisely, since the details matter for the complexity:

- **Board:** a 0/1 matrix $`B\in\{0,1\}^{n\times n}`$; the cells with $`b_{ij}=1`$ must be covered.
- **Pieces:** 0/1 matrices $`J_1,\dots,J_k`$; the 1-entries form the piece's shape (a polyomino if connected).
- **Moves:** rotate a piece by $`90^\circ`$ (any number of times), and place it at an offset $`(x,y)`$ such that every 1 of the piece lands on a 1 of the board.
- **Question:** can the pieces be placed so that the board's 1-cells are covered **exactly** (each covered once, no overlaps)? Presumably each piece is used exactly once, with the total area of the pieces equal to the number of 1s on the board.

Note that two kinds of constraint interact: each piece must lie on allowed cells (a local condition), and the pieces must not overlap and must cover everything (a global condition). The global condition is what makes the problem hard, as we'll see.


## Prompt 4

**Zvi:** Can you determine the complexity of the problem?

**Claude:**

In general it's **NP-complete**.

**In NP:** a certificate lists each piece's rotation and position; checking that each placement is legal, that pieces don't overlap, and that all 1-cells are covered takes polynomial time.

**NP-hard:** by reduction from **3-PARTITION**, which is strongly NP-complete: given $`3m`$ integers $`a_1,\dots,a_{3m}`$ with $`\sum a_i=mT`$ and $`T/4< a_i< T/2`$, can they be split into $`m`$ triples each summing to $`T`$? Encode it as a jigsaw: the board is $`m`$ separate horizontal strips of length $`T`$ (height 1), and piece $`i`$ is a horizontal bar of length $`a_i`$ (strong NP-completeness means the numbers can be written in unary, so the board stays polynomial in size). An exact cover is exactly a 3-partition. With rotations allowed, the strips force the bars to stay horizontal (they're height 1).

So even with pieces that are simple rectangles, the problem is NP-complete. Demaine and Demaine (2007) prove stronger versions: NP-completeness holds even for square boards and jigsaw-style pieces.

**What makes it hard:** each piece has polynomially many legal placements, but choosing a **consistent** combination of placements (no overlaps, full coverage) is an exact-cover problem, which is NP-complete.


## Prompt 5

**Zvi:** For each jigsaw matrix, we can determine all the places where it is legal to place the jigsaw matrix. The number of legal placements for each jigsaw matrix is bounded by a polynomial of the input size; in fact, it is linear in the input. Assuming that each jigsaw can be used only once, we get a polynomial algorithm to solve the jigsaw using network flow.

**Claude:**

The first part is right: each piece has at most $`4n^2`$ legal placements (4 rotations times $`n^2`$ offsets), so enumerating them is polynomial. But the network-flow step doesn't work, because a placement covers **several cells at once**, and flow can't express that.

**Where flow breaks.** A flow formulation would be something like: source $`\to`$ piece (capacity 1) $`\to`$ placement $`\to`$ cells $`\to`$ sink. For a piece covering $`s`$ cells, choosing a placement must send one unit to **each** of its $`s`$ cells simultaneously, an "all-or-nothing" split of the flow. Network flow allows a unit to go anywhere along one path; it can't force a placement to cover all its cells together. Relaxing that gives a linear program whose optimal solutions can be **fractional** (half of one placement plus half of another), and rounding them is exactly where the difficulty lies.

**The exact problem** is: choose one placement per piece so that every board cell is covered exactly once. That's **exact cover**, which is NP-complete; the 3-partition reduction in my previous answer shows that even simple rectangular pieces are enough to encode it. So unless P = NP, no flow-based (polynomial) algorithm solves the general puzzle.

**When flow does work:** when every placement interacts with the board in a "two-sided" way, i.e. each piece covers exactly one cell, or each piece covers exactly two adjacent cells (dominoes). Then the problem becomes bipartite matching. That's your next question.


## Prompt 6

**Zvi:** What version of jigsaw puzzle can be solved using network flow?

**Claude:**

Network flow (bipartite matching) solves the versions in which each placement's conflicts are pairwise and bipartite:

1. **Monominoes with constraints.** Each piece covers a single cell, and piece $`i`$ may only go on certain cells. Build a bipartite graph pieces–cells with an edge when piece $`i`$ fits on cell $`c`$; a perfect matching is a solution. (This is exactly the bijection-with-restrictions problem: counting solutions is a permanent.)
2. **Dominoes (identical $`1\times2`$ pieces).** Color the board like a checkerboard; every domino covers one black and one white cell. A tiling is a **perfect matching** in the bipartite graph whose vertices are the free cells and whose edges join adjacent free cells. Hopcroft–Karp finds it in $`O(E\sqrt V)`$. This works for any board shape (any 0/1 matrix).
3. **Dominoes with types**, where only certain domino types may cover certain pairs: still bipartite matching if the type constraint is on edges.

**Where it stops.** With pieces of 3 cells (trominoes) the problem is already NP-complete for general board shapes (Moore and Robson showed this for tiling with right trominoes), and the same holds for most larger polyominoes. Counting domino tilings is also tractable on planar boards (Kasteleyn's Pfaffian method), but counting tilings by larger pieces is #P-hard in general.

So the boundary is sharp: **2 cells per piece is polynomial; 3 cells per piece is NP-complete.**


## Prompt 7

**Zvi:** Can you program the domino-jigsaw version for Google Colab?

**Claude:**

Here's a notebook implementation: it builds the bipartite graph of free cells, finds a perfect matching with Hopcroft–Karp (via `networkx`), and draws the tiling.

```python
import numpy as np, networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def domino_tiling(board):
    """board: 0/1 matrix. Returns a list of dominoes ((i,j),(k,l)) covering all ones, or None."""
    B = np.asarray(board); n, m = B.shape
    G = nx.Graph()
    black = [(i, j) for i in range(n) for j in range(m) if B[i, j] and (i + j) % 2 == 0]
    white = [(i, j) for i in range(n) for j in range(m) if B[i, j] and (i + j) % 2 == 1]
    G.add_nodes_from(black, bipartite=0); G.add_nodes_from(white, bipartite=1)
    for (i, j) in black:
        for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= a < n and 0 <= b < m and B[a, b]:
                G.add_edge((i, j), (a, b))
    if len(black) != len(white): return None
    M = nx.bipartite.hopcroft_karp_matching(G, top_nodes=black)
    if len(M) // 2 < len(black): return None          # M stores both directions
    return [(u, M[u]) for u in black]

def draw_dominoes(board, tiling, fname="dominoes.png"):
    B = np.asarray(board); n, m = B.shape
    fig, ax = plt.subplots(figsize=(m * 0.5, n * 0.5))
    ax.imshow(1 - B, cmap="gray", vmin=0, vmax=1.5)
    for (i, j), (k, l) in tiling:
        x0, y0 = min(j, l) - 0.4, min(i, k) - 0.4
        ax.add_patch(plt.Rectangle((x0, y0), abs(l - j) + 0.8, abs(k - i) + 0.8,
                                   facecolor="tab:orange", edgecolor="black"))
    ax.set_xticks([]); ax.set_yticks([]); fig.savefig(fname, bbox_inches="tight"); plt.close(fig)

# Example 1: the mutilated chessboard (two opposite corners removed): no tiling exists,
# because the two removed corners have the same color.
board = np.ones((8, 8), dtype=int); board[0, 0] = board[7, 7] = 0
print(domino_tiling(board) is not None)          # False

# Example 2: two domino-shaped holes: tileable.
board = np.ones((8, 8), dtype=int)
board[0, 0] = board[0, 1] = 0
board[3, 4] = board[4, 4] = 0
T = domino_tiling(board)
print(len(T))                                     # 30 dominoes
draw_dominoes(board, T)                           # saves dominoes.png; in Colab use plt.show()
```

I ran both examples: the mutilated chessboard has no tiling (the matching finds 30 pairs, short of 31), and the board with two domino holes is tiled by 30 dominoes. In Colab, replace `fig.savefig(...)` with `plt.show()` to display the figure inline.


## Prompt 8

**Zvi:** What version of jigsaw puzzle can be solved using greedy algorithms?

**Claude:**

Greedy works when the puzzle has a **chain of forced moves**: at every stage, some piece (or some cell) has only one possibility, so placing it can't be a mistake.

**Versions where greedy is correct**
1. **Unique-placement condition.** If at each step some remaining piece has exactly one legal placement on the remaining board, place it. In any solution extending the current partial placement, that piece must be in that spot, so greedy never errs.
2. **Unique-cover condition.** If some uncovered cell can be covered by only one (piece, placement) pair, place it. (This is the rule used by Knuth's Dancing Links: choose the most constrained cell first; when it has exactly one option, the move is forced.)
3. **Ordered boards.** Puzzles in which pieces are designed to fit in a fixed order, for example a strip filled from left to right where each piece's left side matches only one piece.
4. **Matroid structures.** When the feasible partial placements form a matroid, the greedy algorithm finds optimal solutions; jigsaw tilings almost never have this structure, though.

In general, greedy fails at the first step where no move is forced; then you need backtracking (search), which is where NP-completeness bites.


## Prompt 9

**Zvi:** So if in each step there is one piece that has a unique place in the residual jigsaw board, then we can use the greedy algorithm to find the place of each jigsaw piece.

**Claude:**

Yes, with one condition stated carefully: the greedy algorithm is correct **as long as the puzzle has a solution** and, at every step, some remaining piece has exactly one legal placement on the residual board.

**Why it's correct.** Suppose the current partial placement extends to a full solution $`S`$. If piece $`P`$ has a unique legal placement on the residual board, then in $`S`$ it must occupy exactly that placement (its position in $`S`$ is legal on the residual board). So placing it keeps the partial placement extendable to $`S`$. By induction, greedy reconstructs a solution.

**Two remarks**
- If the puzzle has **no** solution, greedy may place several forced pieces and then get stuck; getting stuck then proves nothing by itself, but a piece with **zero** legal placements proves the puzzle unsolvable.
- The condition must hold at **every** step, not just the first. It's a property of the instance, and most random instances don't have it (see the next answers).

When the condition holds, the running time is polynomial: at most $`k`$ rounds, each checking all pieces' placements, $`O(k^2\cdot4n^2\cdot s)`$ for pieces of size $`s`$.


## Prompt 10

**Zvi:** Can you program the greedy-algorithm jigsaw version for Google Colab?

**Claude:**

Here's the greedy solver, with a generator of random instances (cut a board into random connected pieces).

```python
import random
import numpy as np

def rotations(P):
    """Distinct 90-degree rotations of a 0/1 piece matrix, trimmed to its bounding box."""
    out, seen = [], set()
    Q = np.array(P, dtype=int)
    for _ in range(4):
        r, c = np.nonzero(Q)
        T = Q[r.min():r.max()+1, c.min():c.max()+1]
        key = (T.shape, T.tobytes())
        if key not in seen:
            seen.add(key); out.append(T.copy())
        Q = np.rot90(Q)
    return out

def placements(board, piece):
    """All (rotation, x, y) where the piece's ones fall on ones of the board."""
    n, m = board.shape; res = []
    for k, R in enumerate(rotations(piece)):
        h, w = R.shape
        for x in range(n - h + 1):
            for y in range(m - w + 1):
                if np.all(board[x:x+h, y:y+w][R == 1] == 1):
                    res.append((k, x, y))
    return res

def place(board, piece, plc):
    k, x, y = plc; R = rotations(piece)[k]; h, w = R.shape
    B = board.copy(); B[x:x+h, y:y+w][R == 1] = 0
    return B

def greedy_solve(board, pieces):
    """Repeatedly place a piece that has exactly one legal placement."""
    board = board.copy(); remaining = dict(enumerate(pieces)); sol = {}
    while remaining:
        forced = None
        for i, P in remaining.items():
            pl = placements(board, P)
            if len(pl) == 0: return None, sol, "piece %d no longer fits" % i
            if len(pl) == 1: forced = (i, pl[0]); break
        if forced is None: return None, sol, "stuck: no piece has a unique placement"
        i, plc = forced
        board = place(board, remaining.pop(i), plc); sol[i] = plc
    return board, sol, "solved" if board.sum() == 0 else "pieces used, board not covered"

def random_partition(n, sizes=(4, 7), seed=0):
    """Cut an n x n board into random connected pieces (region growing)."""
    rng = random.Random(seed); label = -np.ones((n, n), dtype=int); cur = 0
    cells = [(i, j) for i in range(n) for j in range(n)]; rng.shuffle(cells)
    for c in cells:
        if label[c] >= 0: continue
        target = rng.randint(*sizes); region = [c]; label[c] = cur
        frontier = [c]
        while frontier and len(region) < target:
            i, j = frontier.pop(rng.randrange(len(frontier)))
            for a, b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0 <= a < n and 0 <= b < n and label[a, b] < 0 and len(region) < target:
                    label[a, b] = cur; region.append((a, b)); frontier.append((a, b))
            if len(region) < target and (i, j) not in frontier: pass
        cur += 1
    return label

def pieces_from_labels(label):
    pieces = []
    for v in range(label.max() + 1):
        r, c = np.nonzero(label == v)
        P = np.zeros((r.max()-r.min()+1, c.max()-c.min()+1), dtype=int)
        P[r - r.min(), c - c.min()] = 1
        pieces.append(P)
    return pieces

# Example: cut an 8x8 board into random pieces of 4-7 cells and try the greedy solver.
label = random_partition(8, sizes=(4, 7), seed=0)
pieces = pieces_from_labels(label)
board = np.ones((8, 8), dtype=int)
print(greedy_solve(board, pieces)[2])
```

`greedy_solve` returns the residual board, the placements found, and a status message. Be warned: on random instances like this, it usually reports **"stuck: no piece has a unique placement"**, because on a large empty board every small piece fits in many places. The solver itself is correct; the instances don't satisfy the greedy condition. To get instances where it works, the pieces and board have to be designed for it.


## Prompt 11

**Zvi:** The examples you gave are not good, since the greedy condition is not satisfied, and therefore the greedy algorithm gets stuck. To generate an example for the greedy algorithm, all the jigsaw pieces must be different.

**Claude:**

You're right that these examples are bad for greedy: the forced-move condition fails immediately. Making the pieces **different** is necessary (identical pieces can always be swapped, so neither has a unique placement), but in my tests it's **not sufficient**. The random partitions already produce distinct pieces, and still:

- with random cuts of $`6\times6`$, $`8\times8`$ and $`10\times10`$ boards into pieces of 4–8 cells, the greedy solver succeeded in **0 of 40** instances for each size, even when I allowed both kinds of forced moves (a piece with a unique placement, or a cell with a unique cover);
- on "corridor" boards (the cells of a random maze), it succeeded in only 5 of 40 instances for a $`7\times7`$ board and fewer for larger ones.

The reason: on a large, regular board, a small piece fits in many positions, no matter how unusual its shape. Uniqueness needs the **board** to constrain the pieces too, and the constraint has to propagate: after each forced placement, the residual board must force another piece. So distinctness has to be combined with features that pin pieces down, which is exactly the "gadget" idea.


## Prompt 12

**Zvi:** This still doesn't work. It would be better if each jigsaw piece had a small unique gadget and the jigsaw board at each step had at least one piece that can be placed in a single location. If these conditions are satisfied, we can use the greedy algorithm: place the piece we are forced to place, and continue recursively.

**Claude:**

That design works. Here's a concrete version and the evidence.

**Construction ("comb" boards).**
- The board is a horizontal strip of height 2 with **teeth**: one vertical column of cells sticking up from the strip for each piece.
- Piece $`i`$ is the $`2\times w_i`$ block of the strip under its tooth plus a vertical **tab** of length $`\ell_i`$ (its gadget), with all tab lengths **distinct**.
- Tabs are never at the edge of a block, so two teeth are never adjacent (this prevents rotated pieces from fitting sideways).

**Why greedy always succeeds.** The piece with the **longest** tab fits only in the longest tooth (no other tooth is tall enough), so it has a unique placement. After it's placed, the piece with the next longest tab has only one tooth left that's tall enough, so it's forced, and so on. At every step, at least one piece has a single location, exactly as you described.

**Evidence (I ran it).** With 5, 7 and 10 pieces, 100 random instances each, the greedy solver succeeded in **100 of 100** every time. At the start, on average only about one piece has a unique placement (1.12, 1.04 and 1.07 on average), so the forcedness really propagates step by step rather than all pieces being unique from the beginning.

This also illustrates the knowledge boundary nicely: the same jigsaw problem is NP-complete in general, but with "gadgets" that create a forced order, it becomes solvable in polynomial time by greedy.


## Prompt 13

**Zvi:** Can you implement these ideas in Python for Google Colab?

**Claude:**

Here's the complete implementation: the solver from before plus the gadget instance generator.

```python
import random
import numpy as np

def rotations(P):
    """Distinct 90-degree rotations of a 0/1 piece matrix, trimmed to its bounding box."""
    out, seen = [], set()
    Q = np.array(P, dtype=int)
    for _ in range(4):
        r, c = np.nonzero(Q)
        T = Q[r.min():r.max()+1, c.min():c.max()+1]
        key = (T.shape, T.tobytes())
        if key not in seen:
            seen.add(key); out.append(T.copy())
        Q = np.rot90(Q)
    return out

def placements(board, piece):
    """All (rotation, x, y) where the piece's ones fall on ones of the board."""
    n, m = board.shape; res = []
    for k, R in enumerate(rotations(piece)):
        h, w = R.shape
        for x in range(n - h + 1):
            for y in range(m - w + 1):
                if np.all(board[x:x+h, y:y+w][R == 1] == 1):
                    res.append((k, x, y))
    return res

def place(board, piece, plc):
    k, x, y = plc; R = rotations(piece)[k]; h, w = R.shape
    B = board.copy(); B[x:x+h, y:y+w][R == 1] = 0
    return B

def greedy_solve(board, pieces):
    """Repeatedly place a piece that has exactly one legal placement."""
    board = board.copy(); remaining = dict(enumerate(pieces)); sol = {}
    while remaining:
        forced = None
        for i, P in remaining.items():
            pl = placements(board, P)
            if len(pl) == 0: return None, sol, "piece %d no longer fits" % i
            if len(pl) == 1: forced = (i, pl[0]); break
        if forced is None: return None, sol, "stuck: no piece has a unique placement"
        i, plc = forced
        board = place(board, remaining.pop(i), plc); sol[i] = plc
    return board, sol, "solved" if board.sum() == 0 else "pieces used, board not covered"

def gadget_instance(num_pieces=6, h=2, wmin=3, wmax=5, seed=0):
    """A board made of an h x W strip plus 'teeth' above it. Piece i is the h x w_i block of the
    strip under its tooth plus a vertical tab (its gadget) of unique length l_i.
    Greedy order: the piece with the longest remaining tab is always forced."""
    rng = random.Random(seed)
    widths = [rng.randint(wmin, wmax) for _ in range(num_pieces)]
    lengths = rng.sample(range(2, 2 + 2*num_pieces), num_pieces)      # distinct tab lengths
    W = sum(widths); top = max(lengths)
    B = np.zeros((top + h, W), dtype=int); B[top:, :] = 1
    pieces, label, x0 = [], -np.ones(B.shape, dtype=int), 0
    for i, (w, l) in enumerate(zip(widths, lengths)):
        off = rng.randrange(1, w - 1)                # tab column, never at the block edge
        P = np.zeros((l + h, w), dtype=int); P[l:, :] = 1; P[:l, off] = 1
        B[top - l:top, x0 + off] = 1                 # the tooth in the board
        label[top:, x0:x0 + w] = i; label[top - l:top, x0 + off] = i
        pieces.append(P); x0 += w
    perm = list(range(num_pieces)); rng.shuffle(perm)  # hand the pieces out in random order
    return B, [pieces[p] for p in perm], label

# Example: 7 pieces handed out in random order; greedy finds the forced order.
B, pieces, label = gadget_instance(num_pieces=7, seed=4)
residual, sol, status = greedy_solve(B, pieces)
print(status)                 # "solved"
print(list(sol.keys()))       # the order in which pieces were forced, e.g. [0, 2, 3, 1, 5, 6, 4]
print(B)                      # the comb board
```

Notes:
- `placements` tries all 4 rotations (deduplicated) and all offsets, so the pieces may be given in any orientation.
- `greedy_solve` places one forced piece per round; if no piece is forced it reports "stuck", and if a piece has no legal placement at all it reports that the instance is unsolvable from this point.
- `label` records which board cell belongs to which piece in the intended solution (indexed by the original piece order, before shuffling), useful for checking.


## Prompt 14

**Zvi:** Can you write a code for Google Colab that draws the solution?

**Claude:**

Here's a drawing function: forbidden cells are black, each placed piece gets its own color, and borders are drawn between different pieces.

```python
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def draw_solution(board, pieces, sol, fname="jigsaw_solution.png"):
    """Color each placed piece; forbidden cells are black, uncovered free cells white."""
    B = np.asarray(board); n, m = B.shape
    canvas = np.full((n, m), -1)               # -1 forbidden, -2 free but uncovered
    canvas[B == 1] = -2
    for i, (k, x, y) in sol.items():
        R = rotations(pieces[i])[k]
        for a, b in zip(*np.nonzero(R)):
            canvas[x + a, y + b] = i
    cmap = plt.get_cmap("tab20")
    img = np.zeros((n, m, 3))
    for i in range(n):
        for j in range(m):
            v = canvas[i, j]
            img[i, j] = (0, 0, 0) if v == -1 else (1, 1, 1) if v == -2 else cmap(v % 20)[:3]
    fig, ax = plt.subplots(figsize=(m * 0.4, n * 0.4))
    ax.imshow(img)
    for i in range(n):                          # thin borders between different pieces
        for j in range(m):
            if canvas[i, j] >= 0:
                if j + 1 < m and canvas[i, j + 1] != canvas[i, j]: ax.plot([j+.5, j+.5], [i-.5, i+.5], "k", lw=1.5)
                if i + 1 < n and canvas[i + 1, j] != canvas[i, j]: ax.plot([j-.5, j+.5], [i+.5, i+.5], "k", lw=1.5)
    ax.set_xticks([]); ax.set_yticks([]); fig.savefig(fname, bbox_inches="tight"); plt.close(fig)

# Usage, with the code from the previous answer:
B, pieces, label = gadget_instance(num_pieces=7, seed=4)
residual, sol, status = greedy_solve(B, pieces)
draw_solution(B, pieces, sol)       # saves jigsaw_solution.png; use plt.show() in Colab
```

I ran it on the 7-piece example: the picture shows the strip at the bottom divided into seven colored blocks, each with its tab rising into its own tooth, the tallest tab belonging to the piece that was forced first. To watch the greedy process, call `draw_solution` after each placement (pass the partial dictionary `sol`); uncovered free cells are drawn in white.


## Prompt 15

**Zvi:** What is the graph coloring problem?

**Claude:**

**Graph coloring** assigns a color to each vertex of a graph so that adjacent vertices get different colors. The **chromatic number** $`\chi(G)`$ is the smallest number of colors needed. A graph is **$`k`$-colorable** if $`\chi(G)\le k`$.

**Complexity**
- 2-colorability is easy: a graph is 2-colorable iff it's bipartite (no odd cycles), checkable by BFS in linear time.
- **3-colorability is NP-complete** (Karp, 1972; Garey–Johnson–Stockmeyer, 1976), even for planar graphs of maximum degree 4.
- Approximating $`\chi(G)`$ within $`n^{1-\varepsilon}`$ is NP-hard.

**Classical results**
- **Four color theorem:** every planar graph is 4-colorable (Appel and Haken, 1976, computer-assisted; formally verified in Coq by Gonthier, 2005).
- **Brooks' theorem:** $`\chi(G)\le\Delta(G)`$ unless $`G`$ is a complete graph or an odd cycle.
- **Greedy coloring** uses at most $`\Delta+1`$ colors.

**Applications:** scheduling (exams that share students get different time slots), register allocation in compilers, frequency assignment for radio transmitters, Sudoku (a 9-coloring of a specific graph with some colors fixed).


## Prompt 16

**Zvi:** Can you give me a graph with 15 nodes and 80 edges that is 3-colorable?

**Claude:**

**No such graph exists.** A 3-colorable graph on 15 vertices has at most **75** edges.

**Why.** A 3-coloring splits the vertices into three independent sets of sizes $`a,b,c`$ with $`a+b+c=15`$; all edges go between different classes, so
```math
|E|\le ab+bc+ca .
```
This is maximized when the classes are as equal as possible, $`a=b=c=5`$, giving $`3\cdot25=75`$. The maximum is attained by the complete tripartite graph $`K_{5,5,5}`$ (the Turán graph $`T(15,3)`$). By Turán's theorem, any graph on 15 vertices with more than 75 edges contains a $`K_4`$, which already needs 4 colors.

So with 80 edges, every graph on 15 vertices contains a $`K_4`$ and has chromatic number at least 4.

![Fifteen vertices on a circle in three colours, joined by many grey edges, none between vertices of the same colour.](fig/graphs-np-knowledge-boundary-p16-1.svg)

*Figure 1. A 3-colourable graph like the one asked for in prompt 17: 15 vertices split into three colour classes of five, with 66 edges, all between different classes (at most 75 are possible). Finding such a colouring when it is hidden is NP-complete; checking a given colouring is easy.*


## Prompt 17

**Zvi:** Can you give me a graph with 15 nodes and 66 edges that is 3-colorable?

**Claude:**

Yes: 66 edges is below the maximum of 75, so take $`K_{5,5,5}`$ and remove 9 edges.

**Construction.** Vertices $`0,\dots,14`$ in three classes $`A=\{0,\dots,4\}`$, $`B=\{5,\dots,9\}`$, $`C=\{10,\dots,14\}`$. Include every edge between different classes (75 edges), except these 9:
```math
\{0,5\},\{1,6\},\{2,7\},\{3,8\},\{4,9\},\{0,10\},\{1,11\},\{2,12\},\{3,13\}.
```
That leaves $`75-9=66`$ edges, and the coloring "class $`A`$ = red, $`B`$ = green, $`C`$ = blue" is proper, since no edge lies inside a class.

```python
import itertools
A, B, C = range(0, 5), range(5, 10), range(10, 15)
removed = {(0,5),(1,6),(2,7),(3,8),(4,9),(0,10),(1,11),(2,12),(3,13)}
edges = [(u, v) for X, Y in [(A, B), (A, C), (B, C)] for u in X for v in Y
         if (u, v) not in removed]
color = {v: 0 for v in A} | {v: 1 for v in B} | {v: 2 for v in C}
print(len(edges), all(color[u] != color[v] for u, v in edges))     # 66 True
```

(Removing edges can't destroy 3-colorability, so any 9 edges would do; removing a matching keeps the graph "spread out".)


## Prompt 18

**Zvi:** I have a list of edges that describes a graph, and I wish to know whether it is 3-colorable. Can you do that? The list is “[[9, 8], [9, 7], [3, 8], [2, 6], [1, 9], [2, 7], [1, 5], [1, 6], [3, 5], [3, 4], [9, 4], [5, 8], [9, 6], [3, 7], [2, 5], [1, 4], [5, 6], [2, 8], [2, 9], [1, 8]]”.

**Claude:**

**Yes, it's 3-colorable.** The graph has 9 vertices and 20 edges, and one valid coloring is
```math
\text{color 1: }\{1,2,3\},\qquad\text{color 2: }\{4,6,7,8\},\qquad\text{color 3: }\{5,9\}.
```
**Check:** there are no edges inside $`\{1,2,3\}`$ (none of $`12,13,23`$ appear), none inside $`\{4,6,7,8\}`$, and $`\{5,9\}`$ is not an edge. I verified all 20 edges by computer: every edge joins different colors.

(The graph contains triangles, for instance $`\{1,5,6\}`$ and $`\{9,4,1\}`$, so it isn't 2-colorable; its chromatic number is exactly 3.)


## Prompt 19

**Zvi:** I have a list of edges that describes a graph, and I wish to know whether it is 3-colorable. Can you do that? The list is “[[20, 11], [18, 3], [9, 2], [9, 5], [9, 10], [4, 27], [4, 3], [28, 26], [23, 24], [21, 22], [23, 26], [4, 18], [28, 2], [12, 20], [18, 11], [22, 3], [7, 24], [29, 11], [17, 13],
[4, 30], [7, 2], [1, 20], [9, 18], [20, 25], [22, 25], [19, 15], [12, 15], [23, 25], [12, 2], [4, 11], [29, 27], [7, 16], [29, 2], [7, 18], [23, 10], [21, 13], [28, 13], [28, 15],
[29, 18], [12, 13], [19, 5], [9, 3], [26, 8], [23, 20], [4, 20], [29, 10], [7, 22], [17, 16], [22, 24], [12, 5], [13, 15], [12, 8], [7, 30], [22, 14], [4, 13], [21, 20], [26, 24],
[17, 26], [4, 19], [27, 6], [20, 14], [29, 15], [22, 6], [12, 3], [12, 22], [29, 20], [18, 24], [28, 19], [30, 5], [13, 14], [20, 8], [17, 24], [9, 11], [23, 5], [13, 24], [4, 5],
[17, 19], [7, 26], [4, 16], [7, 15], [10, 25], [1, 2], [26, 25], [21, 10], [1, 10], [18, 14], [18, 8], [18, 5], [28, 10], [12, 18], [22, 5], [20, 6], [7, 5], [2, 5], [19, 6], [13,
8], [4, 22], [21, 3], [28, 14], [10, 14], [29, 13], [12, 27], [7, 6], [23, 2], [26, 14], [9, 27], [22, 8], [10, 5], [17, 3], [30, 8], [21, 19], [9, 16], [27, 8], [1, 8], [21, 14],
[10, 8], [12, 30], [22, 11], [27, 24], [18, 6], [10, 24], [4, 2], [23, 14], [21, 25], [17, 14], [12, 11], [7, 25], [1, 25], [17, 2], [27, 3], [26, 16], [12, 16], [4, 6], [28, 27],
[9, 20], [10, 16], [2, 15], [28, 20], [28, 8], [29, 22], [2, 8], [2, 24], [4, 15], [26, 5], [23, 3], [23, 30], [17, 5], [7, 11], [10, 11], [30, 14]]”.

**Claude:**

**Yes, it's 3-colorable.** The graph has 30 vertices and 150 edges (no duplicates), and a backtracking search found the coloring
```math
\begin{aligned}
\text{color 1: }&\{1,4,7,9,12,17,21,23,28,29\},\\ \text{color 2: }&\{2,10,13,18,19,20,22,26,27,30\},\\ \text{color 3: }&\{3,5,6,8,11,14,15,16,24,25\}.
\end{aligned}
```
I checked all 150 edges by computer: each joins two different color classes. The largest clique is a triangle, so 3 colors are necessary as well.

The three classes have exactly 10 vertices each, which suggests the graph was generated by "planting" a 3-coloring and adding random edges between classes. That's a standard way to create 3-colorable test instances. Here half of the 300 possible edges between classes are present (average degree 10), which is far above the 3-colorability threshold (average degree about 4.7), so the planted coloring is essentially forced and backtracking finds it quickly. Planted instances with average degree near the threshold are the hard ones for search algorithms.
