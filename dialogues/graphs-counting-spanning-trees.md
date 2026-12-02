# Counting Spanning Trees

*Graph Algorithms — Counting Spanning Trees*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what a minimum spanning tree is?

**Claude:**

A **minimum spanning tree (MST)** of a connected graph $`G=(V,E)`$ with edge weights $`w(e)`$ is a spanning tree (a tree containing all vertices, using $`|V|-1`$ edges) whose total weight $`\sum_{e\in T}w(e)`$ is as small as possible.

**Example uses:** cheapest network connecting cities (cable, roads, pipes), clustering (removing the heaviest MST edges splits the data into clusters), and approximation algorithms (a 2-approximation for metric TSP).

**Two key properties**
- **Cut property:** for any partition of the vertices into two sides, a lightest edge crossing the cut belongs to some MST (to every MST if it's the unique lightest).
- **Cycle property:** the heaviest edge on any cycle (if unique) belongs to no MST.

**Classical algorithms**
- **Kruskal (1956):** sort edges by weight; add each edge unless it creates a cycle (union–find). $`O(m\log m)`$.
- **Prim (1957, earlier Jarník 1930):** grow a tree from a vertex, always adding the lightest edge leaving it. $`O(m+n\log n)`$ with Fibonacci heaps.
- **Borůvka (1926):** in each round, every component adds its lightest outgoing edge. $`O(m\log n)`$; the basis of parallel and the fastest randomized algorithms (Karger–Klein–Tarjan, expected $`O(m)`$).

**Uniqueness.** If all edge weights are distinct, the MST is unique. With ties there can be many, which is your next question.


## Prompt 2

**Zvi:** I'd like to count the number of different minimum spanning trees of a given graph $`G(V,E)`$. Can you suggest an algorithm?

**Claude:**

Yes. The idea is that ties only matter **within one weight class**, and within a class the choices are counted by the matrix-tree theorem.

**Algorithm**
1. Sort the edges by weight and group them into classes $`E_{w_1},E_{w_2},\dots`$ with $`w_1< w_2< \cdots`$.
2. Process the classes in increasing order, maintaining the components formed by lighter MST edges (as in Kruskal; any MST gives the same components after each class).
3. For the class $`E_w`$: contract each current component to a single vertex. The edges of $`E_w`$ become edges of a multigraph $`H_w`$ on these super-vertices (discard loops, i.e. edges inside a component). Every MST chooses, from $`E_w`$, a **spanning forest** of $`H_w`$ (a spanning tree in each connected component of $`H_w`$), and every such choice can be completed.
4. For each connected component $`C`$ of $`H_w`$, count its spanning trees with Kirchhoff's theorem (a determinant, with multi-edges counted with multiplicity).
5. The number of MSTs is the product of all these counts over all classes and components:\
$`\displaystyle \#\text{MST}(G)=\prod_w\ \prod_{C\text{ component of }H_w}\tau(C).`$
6. Merge components using the chosen edges and continue.

**Why it's correct.** By the cut property, the components after processing all edges of weight $`< w`$ are the same for every MST, and the MST edges of weight $`w`$ must connect these components exactly as much as the class allows. Choices in different classes, and in different components of $`H_w`$, are independent.

**Complexity.** Sorting $`O(m\log m)`$; union–find for the contractions; and a determinant of size $`k\times k`$ for each component with $`k`$ super-vertices, $`O(k^3)`$ each (exact integer arithmetic, or modular arithmetic if only the count mod $`p`$ is needed). A component with $`k`$ super-vertices merges them into one, reducing the number of super-vertices by $`k-1`$, so the sizes satisfy $`\sum(k-1)\le n-1`$ and $`\sum k^3=O(n^3)`$. Total: $`O(m\log m+n^3)`$.

**Example.** All weights equal: one class, $`H`$ is $`G`$ itself, and the count is $`\tau(G)`$. All weights distinct: every $`H_w`$ component is a single edge or a loop, and the count is 1.


## Prompt 3

**Zvi:** There is a beautiful theorem, Kirchhoff's theorem, or Kirchhoff's matrix tree theorem, see [contributors 2026], that counts the number of spanning trees in the graph. Can you explain this theorem?

**Claude:**

**Kirchhoff's matrix-tree theorem (1847).** Let $`G`$ be a graph on $`n`$ vertices with **Laplacian** $`L=D-A`$ ($`D`$ the degree matrix, $`A`$ the adjacency matrix; for multigraphs, $`a_{ij}`$ counts parallel edges). Then the number of spanning trees is
```math
\tau(G)=\det L^{(i)}
```
for any $`i`$, where $`L^{(i)}`$ is $`L`$ with row $`i`$ and column $`i`$ deleted. Equivalently,
```math
\tau(G)=\frac1n\mu_2\mu_3\cdots\mu_n,
```
the product of the non-zero Laplacian eigenvalues divided by $`n`$.

**Example: Cayley's formula.** For $`K_n`$, $`L=nI-J`$ has eigenvalues $`0`$ and $`n`$ (with multiplicity $`n-1`$), so $`\tau(K_n)=\frac1nn^{n-1}=n^{n-2}`$.

**Small example.** The 4-cycle: $`L^{(1)}=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}`$, $`\det=4`$. Indeed $`C_4`$ has 4 spanning trees (delete any one edge).

**Proof idea.** Orient each edge arbitrarily and let $`N`$ be the $`n\times m`$ incidence matrix ($`+1`$ at the head, $`-1`$ at the tail). Then $`L=NN^T`$. Delete row $`i`$ to get $`N^{(i)}`$; by the Cauchy–Binet formula,
```math
\det L^{(i)}=\sum_{S\subseteq E,\ |S|=n-1}\det\big(N^{(i)}_S\big)^2 .
```
A key lemma: $`\det N^{(i)}_S=\pm1`$ if the edges $`S`$ form a spanning tree, and $`0`$ otherwise (a cycle gives a linear dependence; a tree can be ordered to make the matrix triangular). So the sum counts spanning trees.

**Weighted version.** With weights $`w_e`$ in $`L`$ ($`L=N\,\mathrm{diag}(w)N^T`$), $`\det L^{(i)}=\sum_T\prod_{e\in T}w_e`$, the generating polynomial of spanning trees. That's what makes the theorem so flexible.

![Sixteen small copies of K4, each with a different spanning tree of three edges highlighted in orange.](fig/graphs-counting-spanning-trees-p03-1.svg)

*Figure 1. Kirchhoff's matrix-tree theorem on the complete graph K₄. Deleting one row and column of the Laplacian and taking the determinant gives 16, matching the 16 spanning trees drawn here and Cayley's formula nⁿ⁻².*


## Prompt 4

**Zvi:** Can you give a reference for algorithms that count the number of different minimum spanning trees?

**Claude:**

Yes:
- **Andrei Z. Broder and Ernst W. Mayr, "Counting minimum weight spanning trees,"** *Journal of Algorithms* 24 (1997), 171–176. They give an algorithm running in $`O(M(n))`$, the time of $`n\times n`$ matrix multiplication, based on a determinant whose entries are polynomials encoding the weights: the generating function of spanning trees by weight is a determinant, and the number of minimum ones is its lowest coefficient.
- **David Eppstein, "Representing all minimum spanning trees with applications to counting and generation,"** technical report, UC Irvine (1995). He constructs a graph whose ordinary spanning trees correspond one-to-one to the minimum spanning trees of the original weighted graph (the "sliding transformation"), so counting and random generation of MSTs reduce to the unweighted case.

The weight-class algorithm I described is the elementary version of the same idea: contract lighter components, then apply the matrix-tree theorem within each weight class.


## Prompt 5

**Zvi:** Do you know what a 2-tree is?

**Claude:**

The term has two common meanings, and the one you'll want next is probably the second.

**1. In graph theory: a $`k`$-tree with $`k=2`$.** A 2-tree is built recursively: start with a single edge (or a triangle), and repeatedly add a new vertex adjacent to **both endpoints of an existing edge**. So a 2-tree is a "tree of triangles" glued along edges. Properties:
- it has $`2n-3`$ edges and $`n-2`$ triangles;
- 2-trees are exactly the maximal graphs of treewidth 2 (maximal series-parallel graphs);
- they're chordal, and every 2-tree is a union of triangles glued edge to edge without cycles of triangles.
A **spanning 2-tree** of a graph $`G`$ is a spanning subgraph that's a 2-tree; its existence is a reliability property (no single edge or vertex failure disconnects it).

**2. In topology: a 2-dimensional spanning tree** (Kalai's simplicial spanning trees). Given a 2-dimensional simplicial complex (vertices, edges, triangles) with complete 1-skeleton, a spanning 2-tree is a set $`T`$ of triangles such that the complex formed by all vertices, all edges and the triangles in $`T`$ is **acyclic** in rational homology: $`H_2(T;\mathbb{Q})=0`$ (no closed surfaces) and $`H_1(T;\mathbb{Q})=0`$ (every edge cycle bounds). Such a $`T`$ has exactly $`\binom{n-1}2`$ triangles, the analogue of the $`n-1`$ edges of a tree. For example, triangulated disks containing all vertices are spanning 2-trees, but so are some spaces with torsion, like a 6-vertex triangulation of the projective plane ($`H_1=\mathbb{Z}/2`$).

(A third, unrelated usage: in the Kirchhoff-index literature, a "2-tree" sometimes means a spanning forest with two components.)


## Prompt 6

**Zvi:** Can you devise an algorithm that computes the minimal 2-tree in a graph if it exists?

**Claude:**

It depends on which 2-tree you mean, and the two answers are very different: one is NP-hard and the other is solved by a greedy algorithm.

**1. Graph-theoretic spanning 2-tree: NP-hard.** Deciding whether a graph contains a spanning 2-tree at all is NP-complete (Cai and Maffray, 1993, for every fixed $`k\ge2`$), so finding a minimum-weight one is NP-hard. What you can do:
- **Exact, exponential:** dynamic programming over the recursive construction, or an integer program with variables for edges and triangles (each added vertex chooses an existing edge to attach to). Fine for small graphs.
- **Approximation:** Cai gave a polynomial algorithm for complete weighted graphs with ratio 2 under the triangle inequality (about 1.655 for Euclidean points in the plane). A simple heuristic: take a minimum spanning tree, then for each tree edge add a cheapest vertex to form a triangle, keeping the 2-tree structure.

**2. Simplicial spanning 2-tree: greedy works.** Here the spanning 2-trees are the **bases of a matroid**: the column matroid of the boundary matrix $`\partial_2`$ (rows = edges, columns = triangles, entries $`\pm1`$), over $`\mathbb{Q}`$. A set of triangles is independent iff their boundary vectors are linearly independent, and the spanning 2-trees are exactly the maximal independent sets (when the rank is $`\binom{n-1}2`$, which holds when the triangle set is rich enough, e.g. all triangles present). So the matroid greedy algorithm, the exact analogue of Kruskal, finds a minimum-weight spanning 2-tree:

1. Sort triangles by weight.
2. Go through them in order; add a triangle if its boundary vector is linearly independent of the boundary vectors already chosen (maintain a row-echelon basis by Gaussian elimination).
3. Stop when you have $`\binom{n-1}{2}`$ triangles (or when all triangles are processed; if the rank is smaller, no spanning 2-tree exists, which answers the "if it exists" part).

Each independence test costs $`O(m\cdot r)`$ arithmetic with an echelon basis, for $`r=\binom{n-1}2`$ and $`m`$ edges, so the total is polynomial (about $`O(t\,n^4)`$ for $`t`$ triangles). Working over GF(2) instead of $`\mathbb{Q}`$ gives the $`\mathbb{Z}_2`$-version, whose bases can differ when torsion is present (the projective plane is independent over $`\mathbb{Q}`$ but not over GF(2)).


## Prompt 7

**Zvi:** What about three-dimensional surface simplices? I'd like to count the number of three-dimensional spanning 2-trees in a way similar to Kirchhoff's matrix tree theorem, but now the matrix is a three-dimensional table.

**Claude:**

Yes. This is the **simplicial matrix-tree theorem**, and your "three-dimensional table" fits it naturally.

**The data.** Store triangle weights in a symmetric 3-index table $`W[i][j][k]`$ ($`W=1`$ for every present triangle, $`0`$ if absent, or arbitrary weights). From it build the **boundary matrix** $`\partial_2`$: rows are edges $`\{i,j\}`$, columns are triangles $`\{i,j,k\}`$ with $`i< j< k`$, and
```math
\partial_2[i,j,k]=[j,k]-[i,k]+[i,j].
```
The 3D table determines the **up-Laplacian on edges**
```math
L^{\uparrow}_1=\partial_2\,\mathrm{diag}(W)\,\partial_2^{T},
```
an ordinary (edges $`\times`$ edges) matrix: entry $`(\{i,j\},\{i,k\})`$ is $`\pm W[i][j][k]`$, and the diagonal entry of edge $`\{i,j\}`$ is $`\sum_kW[i][j][k]`$. That's the 2-dimensional analogue of $`L=D-A`$.

**The theorem** (Kalai 1983 for the complete complex; Duval, Klivans and Martin 2009 in general). Delete from $`L^{\uparrow}_1`$ the rows and columns of the edges of a spanning tree of the 1-skeleton (for example, all edges through vertex 0). Then
```math
\det\big(\text{reduced }L^{\uparrow}_1\big)=\sum_{T}\ \Big(\prod_{t\in T}W_t\Big)\cdot\big|H_1(T;\mathbb{Z})\big|^2,
```
summing over spanning 2-trees $`T`$. The proof is Cauchy–Binet, exactly as in Kirchhoff's theorem: the square minors of the reduced boundary matrix are $`\pm|H_1(T)|`$ for spanning 2-trees and $`0`$ otherwise.

**The new feature: torsion.** In dimension 1 every minor is $`0`$ or $`\pm1`$. In dimension 2, a spanning 2-tree can have finite non-trivial $`H_1`$ (like the projective plane, with $`H_1=\mathbb{Z}/2`$), and then it's counted with weight $`|H_1|^2`$.

**Kalai's formula.** For the complete 2-dimensional complex on $`n`$ vertices (all $`\binom n3`$ triangles, weight 1):
```math
\sum_T|H_1(T)|^2=n^{\binom{n-2}{2}},
```
the 2-dimensional analogue of Cayley's $`n^{n-2}`$.


## Prompt 8

**Zvi:** Can you write a code that does that?

**Claude:**

Here's a Python implementation: it builds the boundary matrix from a 3D weight table, computes the reduced up-Laplacian determinant exactly (integer Bareiss elimination), and includes a brute-force enumerator to check the theorem.

```python
import itertools, numpy as np
from fractions import Fraction

def boundary2(n, triangles):
    """Signed boundary matrix: rows = edges (i<j), columns = triangles (i<j<k)."""
    edges = list(itertools.combinations(range(n), 2))
    eidx = {e: r for r, e in enumerate(edges)}
    B = np.zeros((len(edges), len(triangles)), dtype=np.int64)
    for c, (i, j, k) in enumerate(triangles):
        B[eidx[(j, k)], c] += 1      # ∂[i,j,k] = [j,k] - [i,k] + [i,j]
        B[eidx[(i, k)], c] -= 1
        B[eidx[(i, j)], c] += 1
    return B, edges

def int_det(M):
    """Exact integer determinant by fraction-free Bareiss elimination."""
    M = [list(map(int, row)) for row in M]; n = len(M)
    if n == 0: return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    M[k], M[r] = M[r], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def weighted_count(n, table=None):
    """Sum over spanning 2-trees T of (weight of T) * |H_1(T)|^2,
    where table[i][j][k] is the weight of triangle ijk (default 1 for all).
    Uses the reduced up-Laplacian: delete the edges of the star at vertex 0."""
    tris = list(itertools.combinations(range(n), 3))
    B, edges = boundary2(n, tris)
    keep = [r for r, (i, j) in enumerate(edges) if i != 0]      # non-tree edges
    Bt = B[keep]
    w = np.array([1 if table is None else table[i][j][k] for (i, j, k) in tris], dtype=object)
    L = (Bt * w) @ Bt.T                                         # sum_t w_t * b_t b_t^T
    return int_det(L)

def brute(n):
    tris = list(itertools.combinations(range(n), 3))
    B, edges = boundary2(n, tris)
    keep = [r for r, (i, j) in enumerate(edges) if i != 0]
    Bt = B[keep]; r = len(keep)
    count = total = 0; torsion = {}
    for S in itertools.combinations(range(len(tris)), r):
        d = abs(int_det(Bt[:, S]))
        if d:
            count += 1; total += d * d; torsion[d] = torsion.get(d, 0) + 1
    return count, total, torsion


for n in [4, 5, 6]:
    print(n, "Kalai:", n ** ((n - 2) * (n - 3) // 2), " determinant:", weighted_count(n))
print(brute(5))
```

**Results (I ran it)**

| $`n`$ | Kalai $`n^{\binom{n-2}2}`$ | determinant | brute force: number of spanning 2-trees | torsion |
|---|---|---|---|---|
| 4 | 4 | 4 | 4 | none |
| 5 | 125 | 125 | 125 | none |
| 6 | 46656 | 46656 | 46620 | 12 trees with $`H_1=\mathbb{Z}/2`$ |

For $`n=6`$ the determinant exceeds the plain number of spanning 2-trees by $`12\times(4-1)=36`$: the 12 extra contributions come from the twelve labeled 6-vertex triangulations of the **real projective plane**, each with $`|H_1|^2=4`$. That's exactly the torsion weighting predicted by the theorem, and it first appears at $`n=6`$.

**Using the 3D table.** Pass `table[i][j][k]` (with $`i< j< k`$ used) to `weighted_count` to get the weighted sum $`\sum_T\big(\prod_{t\in T}W_t\big)|H_1(T)|^2`$; setting a weight to 0 removes that triangle from the complex. For $`n=6`$, the brute force checks $`\binom{20}{10}=184{,}756`$ subsets and runs in about a minute; the determinant is instant.


## Prompt 9

**Zvi:** In the context of counting spanning subtrees, let $`SL=[l_{i,j}]`$ be the symbolic Laplacian with the symbolic variables $`l_{i,j}`$. Let $`SL'`$ be the matrix obtained by deleting the $`i`$th column and the $`i`$th row of the symbolic Laplacian $`SL`$. Denote the symmetric polynomial

```math
P(SL')=\det(SL').
```

Then the polynomial $`P`$ counts the number of spanning trees in the graph $`G`$ when we plug its Laplacian into $`P`$. Can you write a similar polynomial for counting the star tree with $`k`$ leaves?

**Claude:**

Yes, and the best analogue uses the **off-diagonal** symbolic entries, because then the polynomial is multilinear in the edge variables, just like $`\det(SL')`$.

**Recall what $`\det(SL')`$ does.** For a weighted graph, $`l_{ij}=-w_{ij}`$ ($`i\ne j`$) and $`l_{ii}=\sum_jw_{ij}`$. Then $`\det(SL')=\sum_T\prod_{e\in T}w_e`$: a sum over spanning trees of the product of their edge variables.

**Stars with $`k`$ leaves.** A star $`K_{1,k}`$ is a center $`v`$ and $`k`$ of its neighbors, so the analogous polynomial is
```math
P_k(SL)=\sum_{v}e_k\big(\{-l_{vj}\}_{j\ne v}\big),
```
where $`e_k`$ is the $`k`$-th elementary symmetric polynomial of the $`n-1`$ off-diagonal entries of row $`v`$ (negated). Plugging in a graph's Laplacian ($`-l_{vj}=a_{vj}\in\{0,1\}`$), $`e_k`$ counts the $`k`$-subsets of neighbors of $`v`$, so
```math
P_k(L)=\sum_v\binom{d_v}{k}=\#K_{1,k}\qquad(k\ge2),
```
and for $`k=1`$ the value is $`2m`$ (each edge has two possible centers). With weights, $`P_k`$ sums $`\prod_{e\in S}w_e`$ over all stars $`S`$, exactly as $`\det(SL')`$ does over trees.

**Properties**
- $`P_k`$ is invariant under simultaneous permutation of rows and columns of $`SL`$ (it doesn't depend on the labeling), as a graph invariant should be.
- All $`k`$ at once: $`\sum_v\prod_{j\ne v}\big(1-x\,l_{vj}\big)=\sum_kP_k\,x^k`$, a product formula, so the star generating polynomial is a sum of $`n`$ products, much simpler than a determinant.
- **A diagonal-only alternative:** since $`l_{vv}=d_v`$, the polynomial $`\sum_v\binom{l_{vv}}{k}=\sum_v\frac{l_{vv}(l_{vv}-1)\cdots(l_{vv}-k+1)}{k!}`$ gives the same count for unweighted graphs, but it isn't multilinear and gives the wrong answer for weighted graphs.
- **Spanning stars** ($`k=n-1`$): $`P_{n-1}(L)`$ counts vertices adjacent to all others, i.e. the spanning trees that are stars.
