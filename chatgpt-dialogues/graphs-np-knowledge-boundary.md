# The $\mathrm{NP}$ Knowledge Boundary

*Graph Algorithms — The  Knowledge Boundary*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What are $NP$-complete problems?

**ChatGPT:**

Imagine I hand you a box of puzzle pieces and ask whether they fit a particular board. If I also give you a photograph of a proposed assembly, you can check the fit without discovering the arrangement yourself. Complexity theory makes that distinction precise.

A yes-or-no problem belongs to **NP** if every yes instance has a certificate of length polynomial in the input size that a deterministic algorithm can verify in polynomial time. No certificate can pass for a no instance. NP stands for nondeterministic polynomial time.

A problem is **NP-hard** if every problem in NP can be translated into it by a polynomial-time reduction preserving yes and no answers. It is **NP-complete** if it is both NP-hard and in NP. In practice, to prove hardness we translate just one already NP-complete problem into our new problem. Earlier reductions then compose with ours.

The direction matters. Encoding your puzzle as a Boolean formula tells us how a SAT solver can help solve the puzzle. To prove hardness by way of SAT, we would need to translate arbitrary SAT instances into puzzles. An efficient algorithm for any NP-complete problem would imply P equals NP. Whether such an algorithm exists remains open.

## Prompt 2

**Zvi:** Can you explain what a jigsaw puzzle is?

**ChatGPT:**

A physical jigsaw asks you to assemble pieces into a prescribed region, usually using each piece once, with no overlaps or gaps. Shape, printed image and the way neighboring edges interlock can all supply clues.

Consider a blank two-by-three rectangle and three identical dominoes. Three vertical dominoes work. So does a vertical domino at the left with two horizontal ones on the right. Reflect the second arrangement and you get a third. Those are all the geometric tilings. To see why, look at the upper-left cell. A horizontal domino there forces another below it. A vertical domino leaves a two-by-two square with two solutions.

If we number the dominoes, each of those three tilings has six assignments of labels. The question “Is there a solution?” stays the same, but “How many solutions?” now has two answers. Your matrix formulation will let us specify exactly what the solver sees.

## Prompt 3

**Zvi:** I'd like to discuss matrix jigsaw games. In those games, we are given a matrix $B=\left[b_{i,j}\right]\in \mathbb{M}_{n,n}[\mathbb{Z}_{2}]$ which represents the board of the game. The matrix contains zeros and ones, where zero represents a forbidden coordinate to place the jigsaw part, and one represents a coordinate available to place the jigsaw part. In addition to the board $B$, we are given a set of $k$ jigsaws $JP=\left(J_1,...,J_k\right)$, each of the jigsaws is given by a matrix $J_k=[j^k_{i,j}]\in \mathbb{M}_{n,n}[\mathbb{Z}_{2}]$.
Each jigsaw piece admits two legal operations: 
 
 
 rotate the piece by 90 degrees; 
 
 
 place the jigsaw matrix on the jigsaw board at a position $(x,y)\in \{1,\dots,n\}^2$ if all the ones of the jigsaw matrix lie on ones of the jigsaw board; formally, for $J=[j_{i,j}]\in JP$,

$$

            j_{i,j}=1 \Rightarrow b_{x+i,y+j}=1
        
$$
 
 
 
 The goal of the game is to determine whether one can cover the jigsaw board with the jigsaw pieces.

**ChatGPT:**

I'd interpret each matrix as a set of occupied cells. Padding zeros disappear. After a rotation, subtract the minimum row and column from all occupied coordinates so the bounding box starts at zero. This resolves a small indexing ambiguity in the displayed formula. With a one-based board anchor $(x,y)$, the offsets $(i,j)$ start at zero. A piece can then reach the first row and column. Only occupied cells must lie on the board.

Let $U$ be the set of available cells. For piece $p$, let $\mathcal P_p$ contain all distinct translated, rotated footprints contained in $U$. Four right-angle rotations suffice. We allow no reflections. I'll assume that each nonempty piece is compulsory and each available cell must be covered exactly once.

Introduce a binary variable $z_{p,S}$ for selecting footprint $S$ of piece $p$. The equations are

$$
\sum_{S\in\mathcal P_p}z_{p,S}=1\quad\text{for each }p,
\qquad
\sum_p\sum_{S\in\mathcal P_p:\,u\in S}z_{p,S}=1
\quad\text{for each }u\in U.
$$

These are equations over the integers. Although the matrices use binary entries, adding coverage modulo two would allow three pieces to occupy the same cell. If unused pieces are permitted, replace the first equality by an upper bound of one. If overlaps are permitted, replace the second equality by a lower bound of one. Those choices define different games.

## Prompt 4

**Zvi:** Can you determine the complexity of the problem?

**ChatGPT:**

The exact tiling version is NP-complete. We can prove it using only straight bars. A certificate gives each piece's rotation and anchor. Mark the cells, rejecting forbidden cells, overlaps, missing pieces and uncovered cells. This takes polynomial time.

For hardness take an instance of **3-Partition** with $3m$ positive integers $a_i$ summing to $mB$, each strictly between $B/4$ and $B/2$. The question is whether the numbers split into $m$ triples of sum $B$. Multiply all lengths and the target by two if necessary to make every bar at least two cells long.

Make $m$ horizontal strips of length $B$ separated by forbidden rows. Pad the board to a square of side $\max(B,2m-1)$. Supply one bar of length $a_i$ per item, with the same square padding. No vertical bar fits. Each horizontal bar must stay in one strip.

A partition tiles the strips by laying each triple end to end. Conversely, a tiling puts bars totaling $B$ in each strip. Two bars are too short and four are too long, so every strip contains exactly three. Reading them back gives the partition.

The size argument is essential. Writing a board of width $B$ could be exponential in the number of binary digits of $B$. We use the strong NP-completeness of 3-Partition, which retains hardness for polynomially bounded numbers. On those instances even the fully padded matrices have polynomial size. Since total piece area equals board area, this reduction also works for coverage with optional single-use pieces and overlaps allowed. Neither skipping nor overlapping can attain the required area.

## Prompt 5

**Zvi:** For each jigsaw matrix, we can determine all the places where it is legal to place the jigsaw matrix. The number of legal placements for each jigsaw matrix is bounded by a polynomial of the input size; in fact, it is linear in the input. Assuming that each jigsaw can be used only once, we get a polynomial algorithm to solve the jigsaw using network flow.

**ChatGPT:**

Your placement bound is right. With $k$ explicit matrices there are at most $4kn^2$ anchored rotations to test. The difficulty is keeping the cells of **one** placement together.

Take a board consisting of two disconnected three-cell strips and supply three dominoes. Each strip has two possible domino locations. A matching from the three pieces to the four location names succeeds. Yet no tiling exists. Each strip has odd length, and the two locations in a strip overlap in the middle cell.

What if a piece sends two units of flow to cells instead? A feasible flow could send one unit into each strip. That describes a broken domino. Even requiring each cell to be reachable through some legal placement does not force both units to use the same placement.

This example refutes those two flow constructions. The stronger reason to doubt a general polynomial-size, polynomial-time flow reduction is the bar proof above. Such a reduction would give a polynomial algorithm for 3-Partition and therefore imply P equals NP.

## Prompt 6

**Zvi:** What version of jigsaw puzzle can be solved using network flow?

**ChatGPT:**

Use interchangeable dominoes covering orthogonally adjacent cells. Color cell $(r,c)$ black when $r+c$ is even and white otherwise. Each placement now corresponds to a **single edge** joining opposite colors.

Give each black cell a unit-capacity arc from a source. Add a unit arc from each black cell to every adjacent white cell, then a unit arc from each white cell to the sink. If the color classes have unequal sizes, reject. Otherwise ask for flow equal to the number of black cells.

Integer capacities admit an integral maximum flow. Every selected middle arc uses one black and one white cell. The endpoint capacities prevent overlap, and full flow covers all cells. Reading the dominoes back gives a tiling. Conversely, route a unit through each domino of any tiling to obtain that flow.

This also explains the two odd strips. Even when their color imbalances cancel globally, no flow can move between components. With $v$ available cells the grid has at most $2v$ adjacency edges. Hopcroft–Karp solves the equivalent bipartite matching problem in $O(v^{3/2})$ time after the board is read.

## Prompt 7

**Zvi:** Can you program the domino-jigsaw version for Google Colab?

**ChatGPT:**

Paste this into a Colab cell. It implements the simpler augmenting-path algorithm. A search may reassign earlier dominoes, so an unlucky first choice cannot trap it. Use one for an available cell and zero for a hole.

~~~python
def cells(B):
    return {(r,c) for r,row in enumerate(B)
                  for c,x in enumerate(row) if x}

def domino(B):
    U = cells(B)
    black = sorted(p for p in U if sum(p) % 2 == 0)
    if 2*len(black) != len(U):
        return None
    owner = {}  # white cell -> black partner
    for root in black:
        queue = [root]
        prev = {root: None}
        end = None
        for u in queue:
            r,c = u
            for w in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if w not in U or w in prev:
                    continue
                prev[w] = u
                if w not in owner:
                    end = w
                    break
                v = owner[w]
                if v not in prev:
                    prev[v] = w
                    queue.append(v)
            if end is not None:
                break
        if end is None:
            return None
        while end is not None:
            u = prev[end]
            owner[end] = u
            end = prev[u]
    return [(u,w) for w,u in owner.items()]

print(domino([[1,1,1],[1,1,1]]))
print(domino([[1,1,1,0,1,1,1]]))
~~~

The first call returns three pairs of zero-based coordinates. The second returns None. The empty board returns an empty list, which is a successful tiling. Each successful search finds an alternating path to a free white cell. Reversing the choices on that path increases the matching size by one. With at most $v/2$ searches this implementation takes $O(v^2)$ time on the grid.

## Prompt 8

**Zvi:** What version of jigsaw puzzle can be solved using greedy algorithms?

**ChatGPT:**

Consider puzzles for which the following promise holds. Whenever the board is unfinished and still solvable, some compulsory remaining piece has exactly one legal footprint. Place such a piece, erase its cells and repeat. A second safe rule works from the board side. If exactly one remaining placement covers a particular required cell, that placement is forced too.

These rules are deductions. Their safety follows because every solution has to satisfy the corresponding piece or cell constraint. There is no need to decide which of two forced placements looks more promising. If they conflict, no solution exists.

Without the promise we need three outcomes. A completed cover is a solution. A required piece with no location is a contradiction. A board with no forced placement and no contradiction is **stuck**. The two-by-two square with two dominoes is stuck for these rules and still has two geometric solutions.

## Prompt 9

**Zvi:** So if in each step there is one piece that has a unique place in the residual jigsaw board, then we can use the greedy algorithm to find the place of each jigsaw piece.

**ChatGPT:**

Yes, provided we count unique occupied footprints. A square rotated four ways can have four descriptions of the same placement. Counting those as alternatives would hide a forced move.

Suppose $p$ has the sole footprint $S$. Every complete assembly contains it. Removing $p$ and $S$ maps solutions of the original board to solutions of the residual board. Adding them back is the inverse map. That proves a bijection, which is stronger than merely preserving existence.

Apply the argument inductively. If all pieces are consumed and no uncovered cells remain, the sequence gives a unique assembly of the indexed pieces up to equivalent descriptions. If the total areas disagree, reject before starting. If no piece is forced midway, the rule alone has reached its limit. Even uniqueness of a global solution would need a separate argument to guarantee a locally forced piece.

## Prompt 10

**Zvi:** Can you program the greedy-algorithm jigsaw version for Google Colab?

**ChatGPT:**

Here is a second Colab cell. It reuses **cells** from the domino example. The solver records the number of remaining options before each decision so we can check the promise instead of trusting the appearance of the drawing.

~~~python
def normalize(S):
    a = min(r for r,c in S)
    b = min(c for r,c in S)
    return frozenset((r-a,c-b) for r,c in S)

def placements(piece, U):
    S = cells(piece)
    if not S:
        raise ValueError("Pieces must be nonempty")
    out = set()
    for _ in range(4):
        S = normalize(S)
        i,j = min(S)
        for x,y in U:
            T = frozenset((x+r-i,y+c-j) for r,c in S)
            if T <= U:
                out.add(T)
        S = {(c,-r) for r,c in S}
    return out

def forced(B, pieces):
    U = cells(B)
    trace = []
    if sum(len(cells(p)) for p in pieces) != len(U):
        return "impossible", trace
    opts = {i: placements(p,U) for i,p in enumerate(pieces)}
    while opts:
        counts = {i: len(L) for i,L in opts.items()}
        i = min(counts, key=counts.get)
        if counts[i] == 0:
            return "impossible", trace
        if counts[i] > 1:
            return "stuck", trace
        T = next(iter(opts.pop(i)))
        trace.append((i,T,counts))
        U -= T
        for j in opts:
            opts[j] = {S for S in opts[j] if S.isdisjoint(T)}
    return ("solved" if not U else "impossible"), trace
~~~

The anchor is an occupied cell of the piece. That matters for an L-shaped piece whose bounding box has an empty upper-left corner. Every legal translation carries the chosen occupied cell somewhere in $U$, so the loop misses none. Once we place a piece, deleting cells can only destroy options. We can filter the old sets without repeating the rotations.

## Prompt 11

**Zvi:** The examples you gave are not good, since the greedy condition is not satisfied, and therefore the greedy algorithm gets stuck. To generate an example for the greedy algorithm, all the jigsaw pieces must be different.

**ChatGPT:**

Different pieces help, but they do not suffice. Try the rectangle from our first example, this time with one square tetromino and one domino.

~~~python
B = [[1,1,1],[1,1,1]]
pieces = [[[1,1],[1,1]], [[1,1]]]
print([len(placements(p,cells(B))) for p in pieces])
print(forced(B,pieces)[0])
~~~

The square has two possible locations. The domino has four horizontal and three vertical locations. The output is therefore [2, 7] followed by “stuck.” Yet putting the square against either end leaves a vertical domino slot. Even the stronger cell rule stalls initially, since every cell belongs to several candidate placements.

Your objection identifies a defect in the example design. To demonstrate the greedy algorithm we should certify the number of placements at every stage. Distinctness is useful for identifying pieces, but it does not supply that certificate.

## Prompt 12

**Zvi:** This still doesn't work. It would be better if each jigsaw piece had a small unique gadget and the jigsaw board at each step had at least one piece that can be placed in a single location. If these conditions are satisfied, we can use the greedy algorithm: place the piece we are forced to place, and continue recursively.

**ChatGPT:**

Let's give every piece a seven-cell spine and a different pattern of teeth. Number the spine positions 1 through 7. Piece A has teeth at 2, 4 and 6. Piece B has teeth at 2 and 4. Piece C has just the tooth at 4. Put each tooth one cell above its spine. Make three separate board regions by copying those silhouettes and separating them by forbidden rows.

![Three seven-cell spines with three, two and one teeth. The allowed placement counts fall from one, two and three to one and two, then one.](figures/jigsaw-teeth.svg)

*Each row of the diagram is a separate region. The teal teeth determine which pieces fit. The spines all have the same length.*

No region is tall enough for a vertical spine. An upside-down piece would need a full seven-cell row above its teeth, which no region supplies. Thus every spine must align with a region's bottom row. The teeth now give an inclusion test. A fits only the first region, B fits the first two and C fits all three.

After A is placed, B loses its extra option. After B is placed, C is forced. This is more informative than making all three pieces immediately forced. We can see exactly how the first deduction creates the second.

## Prompt 13

**Zvi:** Can you implement these ideas in Python for Google Colab?

**ChatGPT:**

Run this cell after the two solver cells. It constructs the board and verifies the entire sequence. The displayed matrices are cropped to save space. Padding to square matrices with zeros leaves all occupied footprints unchanged.

~~~python
def comb(teeth):
    return [[int(i in teeth) for i in range(1,8)], [1]*7]

pieces = [comb({2,4,6}), comb({2,4}), comb({4})]
B = pieces[0] + [[0]*7] + pieces[1] + [[0]*7] + pieces[2]
status, trace = forced(B,pieces)
assert status == "solved"
assert [counts for _,_,counts in trace] == [
    {0:1, 1:2, 2:3}, {1:1, 2:2}, {2:1}]
for i,T,counts in trace:
    print("Place", "ABC"[i], "options before placement", counts)
assert set().union(*(T for _,T,_ in trace)) == cells(B)
assert sum(len(T) for _,T,_ in trace) == len(cells(B))
~~~

The last two assertions check different things. The union certifies coverage. The sum of sizes, together with coverage, certifies that no cell has been used twice. Try exchanging the order of the three input pieces. The indices change, but the first physical piece placed still has three teeth.

## Prompt 14

**Zvi:** Can you write a code for Google Colab that draws the solution?

**ChatGPT:**

This cell draws the actual footprints recorded by the solver. The board on the left shows available cells in gray. On the right each color and letter identifies a placed piece. It uses Colab's built-in HTML display support and needs no plotting package.

~~~python
from IPython.display import HTML, display

def draw(B, trace):
    labels = {p:i for i,T,_ in trace for p in T}
    colors = ["#a4dfd3", "#ffd79b", "#becff9"]
    def panel(solved):
        rows = []
        for r,row in enumerate(B):
            cells_html = []
            for c,x in enumerate(row):
                i = labels.get((r,c)) if solved else None
                bg = colors[i%3] if i is not None else (
                    "#e1e6ed" if x else "#26384a")
                label = chr(65+i) if i is not None else ""
                cells_html.append(
                    f'<td style="background:{bg};color:#152d45;'
                    f'width:28px;height:28px;text-align:center">{label}</td>')
            rows.append("<tr>"+"".join(cells_html)+"</tr>")
        return "<table>"+"".join(rows)+"</table>"
    return HTML('<div style="display:flex;gap:24px;flex-wrap:wrap">'
                +panel(False)+panel(True)+'</div>')

display(draw(B,trace))
~~~

To watch the deductions, replace the final call by a loop over prefixes of the trace. A prefix leaves the unfilled cells gray. That gives a useful debugging view if a new board gets stuck.

## Prompt 15

**Zvi:** What is the graph coloring problem?

**ChatGPT:**

Give each vertex a color so that adjacent vertices receive different colors. The least number of colors that suffices is the **chromatic number** $\chi(G)$. Asking whether $\chi(G)\le3$ is a decision problem. Supplying a color for every vertex is a certificate.

Think of a color class as a group of students who can sit the same exam slot because no two have a conflict. Each class must be an independent set. Edges between different classes are allowed, but they need not all be present.

A triangle forces three distinct colors. A four-cycle can alternate two. On an odd cycle the alternating pattern fails at the closing edge, so a third color is needed. For an arbitrary graph, testing a proposed coloring takes one pass over the vertices and edges. Finding one is a different matter. Three-colorability for general simple graphs is NP-complete.

## Prompt 16

**Zvi:** Can you give me a graph with 15 nodes and 80 edges that is 3-colorable?

**ChatGPT:**

No, assuming a simple undirected graph. Let the three class sizes be $a,b,c$, with $a+b+c=15$. All edges run between classes, so

$$
|E|\le ab+bc+ca=\frac{225-(a^2+b^2+c^2)}2.
$$

By the sum-of-squares inequality, $a^2+b^2+c^2\ge225/3=75$. Hence $|E|\le75$. Equality occurs for three classes of five with every cross edge present. Your proposed 80 exceeds the maximum by five.

This is a quick certificate of impossibility. We don't have to inspect any particular edge list. The simplicity assumption is essential because parallel copies of a legal edge would increase the edge count without imposing a new color constraint.

## Prompt 17

**Zvi:** Can you give me a graph with 15 nodes and 66 edges that is 3-colorable?

**ChatGPT:**

Yes. Take the complete tripartite graph $K_{2,5,8}$. Give vertices 1 and 2 red, vertices 3 through 7 blue, and vertices 8 through 15 green. Join every pair of different colors and no pair of equal colors. That instruction specifies the entire edge list.

There are $2\cdot5+2\cdot8+5\cdot8=10+16+40=66$ edges. The three classes use 15 vertices. Vertices 1, 3 and 8 form a triangle, so the chromatic number is exactly three.

This construction also shows why a count below 75 cannot settle the question for an unknown graph. One could instead start with a four-clique and add 60 other distinct edges on the same fifteen vertices. That graph would also have 66 edges and would need at least four colors.

## Prompt 18

**Zvi:** I have a list of edges that describes a graph, and I wish to know whether it is 3-colorable. Can you do that? The list is “[[9, 8], [9, 7], [3, 8], [2, 6], [1, 9], [2, 7], [1, 5], [1, 6], [3, 5], [3, 4], [9, 4], [5, 8], [9, 6], [3, 7], [2, 5], [1, 4], [5, 6], [2, 8], [2, 9], [1, 8]]”.

**ChatGPT:**

Yes. Here is a certificate for your twenty edges.

| Color | Vertices |
|---|---|
| Red | 5, 9 |
| Blue | 1, 2, 3 |
| Green | 4, 6, 7, 8 |

One way to discover it is to start with the triangle $1,5,6$. Assign blue, red and green respectively. Vertex 9 touches 1 and 6, so it must be red. Vertex 8 touches 1 and 5, forcing green. Vertices 2 and 3 each touch 5 and 8, forcing blue. Vertex 4 touches 1 and 9, and vertex 7 touches 2 and 9, forcing both green.

That accounts for all nine vertices. Checking every edge confirms that the endpoints differ. The initial triangle rules out two colors, and the forced steps show something stronger. Up to renaming the colors, this coloring is unique.

## Prompt 19

**Zvi:** I have a list of edges that describes a graph, and I wish to know whether it is 3-colorable. Can you do that? The list is “[[20, 11], [18, 3], [9, 2], [9, 5], [9, 10], [4, 27], [4, 3], [28, 26], [23, 24], [21, 22], [23, 26], [4, 18], [28, 2], [12, 20], [18, 11], [22, 3], [7, 24], [29, 11], [17, 13],
[4, 30], [7, 2], [1, 20], [9, 18], [20, 25], [22, 25], [19, 15], [12, 15], [23, 25], [12, 2], [4, 11], [29, 27], [7, 16], [29, 2], [7, 18], [23, 10], [21, 13], [28, 13], [28, 15],
[29, 18], [12, 13], [19, 5], [9, 3], [26, 8], [23, 20], [4, 20], [29, 10], [7, 22], [17, 16], [22, 24], [12, 5], [13, 15], [12, 8], [7, 30], [22, 14], [4, 13], [21, 20], [26, 24],
[17, 26], [4, 19], [27, 6], [20, 14], [29, 15], [22, 6], [12, 3], [12, 22], [29, 20], [18, 24], [28, 19], [30, 5], [13, 14], [20, 8], [17, 24], [9, 11], [23, 5], [13, 24], [4, 5],
[17, 19], [7, 26], [4, 16], [7, 15], [10, 25], [1, 2], [26, 25], [21, 10], [1, 10], [18, 14], [18, 8], [18, 5], [28, 10], [12, 18], [22, 5], [20, 6], [7, 5], [2, 5], [19, 6], [13,
8], [4, 22], [21, 3], [28, 14], [10, 14], [29, 13], [12, 27], [7, 6], [23, 2], [26, 14], [9, 27], [22, 8], [10, 5], [17, 3], [30, 8], [21, 19], [9, 16], [27, 8], [1, 8], [21, 14],
[10, 8], [12, 30], [22, 11], [27, 24], [18, 6], [10, 24], [4, 2], [23, 14], [21, 25], [17, 14], [12, 11], [7, 25], [1, 25], [17, 2], [27, 3], [26, 16], [12, 16], [4, 6], [28, 27],
[9, 20], [10, 16], [2, 15], [28, 20], [28, 8], [29, 22], [2, 8], [2, 24], [4, 15], [26, 5], [23, 3], [23, 30], [17, 5], [7, 11], [10, 11], [30, 14]]”.

**ChatGPT:**

Yes. I found the following partition of all thirty vertices and checked all 150 edges.

| Color | Vertices |
|---|---|
| Red | 1, 4, 7, 9, 12, 17, 21, 23, 28, 29 |
| Blue | 2, 10, 13, 18, 19, 20, 22, 26, 27, 30 |
| Green | 3, 5, 6, 8, 11, 14, 15, 16, 24, 25 |

For a short lower bound, vertices 2, 5 and 9 form a triangle. Thus the chromatic number is exactly three. To check the upper bound yourself, paste your list into a Python variable named edges and run this cell.

~~~python
groups = [[1,4,7,9,12,17,21,23,28,29],
          [2,10,13,18,19,20,22,26,27,30],
          [3,5,6,8,11,14,15,16,24,25]]
color = {v:i for i,group in enumerate(groups) for v in group}
assert sum(map(len,groups)) == len(color) == 30
assert set(color) == set(range(1,31))
assert len(edges) == len({tuple(sorted(e)) for e in edges}) == 150
print([(u,v) for u,v in edges if color[u] == color[v]])
~~~

The output is an empty list. To find the partition I repeatedly selected an uncolored vertex seeing the most distinct neighbor colors, breaking ties by higher degree and then smaller label. I tried each permissible color and allowed backtracking on failure. That search can branch exponentially. Checking the result needs only the small loop above. This is the distinction we began with, now visible in your own data.

[Dialogue index](README.md)
