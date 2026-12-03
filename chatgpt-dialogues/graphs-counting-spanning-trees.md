# Counting Spanning Trees

*Graph Algorithms — Counting Spanning Trees*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what a minimum spanning tree is?

**ChatGPT:**

Imagine four towns. Three of them, $A,B,C$, form a triangle with each road costing one unit. The fourth, $D$, can connect to any of the three for two units per road. You want to pay for a connected network once, regardless of how often people travel on it.

A **spanning tree** connects every vertex without a cycle. A **minimum spanning tree** (MST) has the smallest sum of edge weights among all spanning trees. In our example, take two roads around the triangle and one road to $D$. The cost is four. We know this is optimal because a tree on four vertices needs three edges, and at least one must reach $D$.

The cost is unique, but the network isn't. We can leave out any one of the three cheap roads and then choose any one of three roads to $D$. That gives nine different minimum trees. If we had asked for shortest routes from $D$ to every town, we'd have chosen all three direct roads at a total cost of six. Those are different design objectives.

## Prompt 2

**Zvi:** I'd like to count the number of different minimum spanning trees of a given graph $G(V,E)$. Can you suggest an algorithm?

**ChatGPT:**

I'd run Kruskal's algorithm with one change. Whenever several edges tie, pause **before accepting any of them** and count the choices available at that price. Assume edges have distinct identities, even when their endpoints and weights agree.

1. Sort edges by weight. Initially each vertex forms its own component and the running count is one.
2. For each weight $w$, shrink every component formed by edges cheaper than $w$ to a point. Draw all weight-$w$ edges between the resulting points. Drop loops and keep parallel edges.
3. For each connected component of this temporary graph, multiply the running count by its number of spanning trees. A single vertex contributes one.
4. Merge the endpoints of all weight-$w$ edges in the original component structure. Continue to the next price. If the original graph ends disconnected, return zero.

![Three unit-cost edges form a triangle. After contraction the three cost-two edges become parallel edges between the triangle and D.](figures/mst-ties.svg)

*The first price gives three trees of the triangle. The second gives three choices of a single parallel edge. Multiplication gives nine.*

Why can we multiply? At every price threshold an MST must already connect each component reachable at that price. Otherwise a cheap edge crossing two still-separated pieces could replace a more expensive edge on the tree path between them. Conversely, choosing any tree in each temporary component is a possible Kruskal tie order. All choices leave exactly the same partition for the next price. Different choices differ in at least one original edge.

With $m$ edges, sorting costs $O(m\log m)$. For temporary connected components of sizes $s_j$, ordinary determinant elimination adds $O(\sum_j s_j^3)$ arithmetic operations. Exact large integers can make each operation more expensive.

## Prompt 3

**Zvi:** There is a beautiful theorem, Kirchhoff's theorem, or Kirchhoff's matrix tree theorem, see [contributors 2026], that counts the number of spanning trees in the graph. Can you explain this theorem?

**ChatGPT:**

Kirchhoff turns the question “How many trees?” into one determinant. Put the degrees on the diagonal of $L$ and minus the number of edges between each pair off the diagonal. Delete any one row and the matching column. The determinant of what remains counts spanning trees.

For the cheap triangle, deleting the row and column of $C$ gives

$$
\det\begin{pmatrix}2&-1\\-1&2\end{pmatrix}=3.
$$

For the contracted graph, deleting $D$ leaves the one-entry matrix $[3]$. This is why we had to preserve the three parallel roads.

Here's the mechanism. Give each edge an arbitrary direction and write a column with $-1$ at its tail and $+1$ at its head. Delete one vertex row from this incidence matrix to obtain $R$. The reduced Laplacian is $RR^T$. Cauchy–Binet gives

$$
\det(RR^T)=\sum_{|S|=n-1}\det(R_{:,S})^2.
$$

A cycle makes the selected columns dependent. A tree gives determinant $\pm1$, because we can repeatedly expand along the row of a leaf other than the deleted vertex. Squaring erases the orientation signs. Every tree contributes exactly one.

A warning about weights matters here. Putting road prices directly in a weighted Laplacian sums **products** of prices over all trees. To count trees of minimum total price, use the price groups above. Alternatively, for nonnegative integer prices give edge $e$ the formal weight $t^{w_e}$. The lowest nonzero coefficient counts MSTs, since multiplication now adds exponents.

## Prompt 4

**Zvi:** Can you give a reference for algorithms that count the number of different minimum spanning trees?

**ChatGPT:**

I'd start with David Eppstein's *Representing All Minimum Spanning Trees with Applications to Counting and Generation*, listed in your bibliography as a University of California, Irvine technical report (1995). The useful idea to follow is the representation of all optimal choices by an auxiliary graph. That lets us reuse ordinary spanning-tree methods for counting and sampling.

You can see the representation in our example. Keep a copy of the cheap triangle and a copy of the two-vertex graph with three parallel edges. Identify one vertex of the first copy with one vertex of the second. Every spanning tree of this joined graph restricts to a tree in each piece, since the pieces share only one vertex. Keep the original edge labels and you can translate each choice back to an MST.

For the two ingredients, your manuscript also cites Kruskal's 1956 paper *On the Shortest Spanning Subtree of a Graph and the Traveling Salesman Problem* and Kirchhoff's 1847 work on electrical networks. The Eppstein reference is the one directly aimed at your counting question. I used the manuscript bibliography here and couldn't independently check its report details online.

## Prompt 5

**Zvi:** Do you know what a 2-tree is?

**ChatGPT:**

Yes, and I think we're about to meet two different definitions.

In graph theory, start with one edge. Add a vertex by connecting it to both endpoints of an existing edge, and repeat. The resulting graph is a **2-tree**. Every addition creates a triangle, so a graph 2-tree can contain plenty of cycles. On $n\ge2$ vertices it has $1+2(n-2)=2n-3$ edges. For example, add $C$ and then $D$ to the same edge $AB$. The result is $K_4$ with $CD$ missing.

In a simplicial complex, a triangle can also be a filled face. A **spanning 2-tree** in the rational homology sense keeps the vertices and edges and chooses enough triangular faces to fill all one-dimensional cycles without creating a closed two-dimensional surface. This requires the available faces to span the graph's cycle space.

The distinction already changes the answer on four labeled vertices. In $K_4$ there are six graph 2-trees, one per missing edge. On the boundary of a tetrahedron there are four simplicial 2-trees, one per missing face. We'll compute both.

## Prompt 6

**Zvi:** Can you devise an algorithm that computes the minimal 2-tree in a graph if it exists?

**ChatGPT:**

I'll take “minimal” to mean a spanning graph 2-tree of minimum total edge cost. If you mean fewest edges, every spanning 2-tree already ties at $2n-3$.

Here is an exact algorithm for a simple graph. Store a table whose keys are edge sets and whose values are the least costs found for them. Start with every possible single edge. For each partial tree $F$, try every edge $uv$ in it and every unused vertex $x$ adjacent in the host to both $u$ and $v$. Add $ux$ and $vx$ and charge those two edges once. Merge identical resulting edge sets. After $n-2$ rounds choose the cheapest survivor, or report that none exists.

Why remember the edges? Two partial trees on the same vertices can expose different attachment edges. Keeping only the cheaper one for each vertex set could destroy the only way to attach the last vertex. The recursive definition proves completeness by following any valid construction order. The search can take exponential space and time.

On our four-town graph the total cost of all six roads is nine. Each spanning 2-tree omits exactly one edge, and every deletion works. Delete a cost-two road to get cost seven. There are three optima. Compare this with the nine ordinary MSTs of cost four.

For the **simplicial** version there is a faster alternative. Sort faces by cost and keep a boundary column precisely when it raises the rank. If the required rank is reached, the chosen columns form a minimum-cost basis. The exchange property of linear independence justifies this greedy algorithm. The graph construction above imposes a different constraint.

## Prompt 7

**Zvi:** What about three-dimensional surface simplices? I'd like to count the number of three-dimensional spanning 2-trees in a way similar to Kirchhoff's matrix tree theorem, but now the matrix is a three-dimensional table.

**ChatGPT:**

Your three-index table can record which triples are present. The determinant becomes easier once we ask what each triple does to the edges. I'll interpret the objects as triangular faces in three-dimensional space. A solid tetrahedron would be a 3-simplex with four vertices.

Orient edges in increasing order. For $a<b<c$ write

$$
\partial_2[abc]=[bc]-[ac]+[ab].
$$

Each triangle now gives one column of a matrix with rows indexed by edges. For a connected graph with $n$ vertices and $m$ edges, choose an ordinary spanning tree and delete its edge rows. Call the remaining matrix $R$. It has $r=m-n+1$ rows. These coordinates suffice because two cycles agreeing off the tree differ by a cycle supported on a tree, which must vanish.

For a tetrahedron choose tree edges $01,02,03$. In row order $12,13,23$ and column order $012,013,023,123$ we get

$$
R=\begin{pmatrix}1&0&0&1\\0&1&0&-1\\0&0&1&1\end{pmatrix}.
$$

Any three columns are independent. All four together have a dependence expressing the closed surface. Thus removing any one face gives a spanning 2-tree.

The analogue of Kirchhoff's formula is

$$
\det(RR^T)=\sum_{|S|=r}\det(R_{:,S})^2.
$$

Here all four determinants have absolute value one, giving four. In general, a nonzero integer minor can have magnitude greater than one. Its absolute value is the index of the selected boundary lattice in the integral cycle lattice, equivalently the order of the finite first homology group of the selected complex. The determinant weights each rational tree by the **square** of that order. For an unweighted count we must count nonzero minors once each, unless we know they all have magnitude one.

This is the point at which the familiar graph proof changes. Cauchy–Binet survives intact. The leaf argument that made every tree contribute one no longer applies. For further reading, your bibliography includes Duval, Klivans and Martin, *Simplicial Matrix-Tree Theorems* (2009).

## Prompt 8

**Zvi:** Can you write a code that does that?

**ChatGPT:**

Here is Python code for a connected simple one-dimensional skeleton. Give it the full edge list, including edges belonging to no face. A list of triples is a sparse way to supply your three-index table. The code assumes each face occurs once and uses exact integer determinants.

~~~python
from itertools import combinations
import sympy as sp

def trees2(n, edges, faces, enumerate_trees=True):
    if n < 1:
        raise ValueError("Supply at least one vertex")
    def clean(items, size):
        out = [tuple(sorted(t)) for t in items]
        if len(set(out)) != len(out):
            raise ValueError("Duplicate simplex")
        for t in out:
            if len(t) != size or len(set(t)) != size or min(t) < 0 or max(t) >= n:
                raise ValueError("Invalid simplex")
        return out

    E, F = clean(edges, 2), clean(faces, 3)
    available = set(E)
    parent = list(range(n))

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    rows = {}
    for u, v in E:
        a, b = root(u), root(v)
        if a == b:
            rows[u, v] = len(rows)
        else:
            parent[a] = b
    if len({root(i) for i in range(n)}) != 1:
        raise ValueError("Disconnected skeleton")

    r = len(rows)
    R = sp.zeros(r, len(F))
    for j, (a, b, c) in enumerate(F):
        for e, sign in [((b,c), 1), ((a,c), -1), ((a,b), 1)]:
            if e not in available:
                raise ValueError("Missing boundary edge")
            if e in rows:
                R[rows[e], j] = sign

    weighted = (R * R.T).det()
    if not enumerate_trees:
        return weighted, None
    count = 0
    for cols in combinations(range(len(F)), r):
        if R.extract(list(range(r)), list(cols)).det() != 0:
            count += 1
    return weighted, count

E = list(combinations(range(4), 2))
F = list(combinations(range(4), 3))
print(trees2(4, E, F))
print(trees2(4, E, F[:3]))
print(trees2(4, E, F[:2]))
~~~

The three results are $(4,4)$, $(1,1)$ and $(0,0)$. With only two faces there is no way to span a three-dimensional cycle space. To see a genuine discrepancy, use this six-vertex example.

~~~python
faces = ["012", "013", "024", "035", "045",
         "125", "134", "145", "234", "235"]
print(trees2(6, list(combinations(range(6), 2)),
             [tuple(map(int, f)) for f in faces]))
~~~

There are fifteen edges and six vertices, so the required rank is ten. Exactly ten faces are supplied. The only candidate has determinant of absolute value two, giving $(4,1)$. The weighted answer is four even though there is just one choice of faces. For large inputs set the enumeration flag to False if the weighted answer suffices. Otherwise the loop can visit $\binom{|F|}{r}$ subsets.

## Prompt 9

**Zvi:** In the context of counting spanning subtrees, let $SL=[l_{i,j}]$ be the symbolic Laplacian with the symbolic variables $l_{i,j}$. Let $SL'$ be the matrix obtained by deleting the $i$th column and the $i$th row of the symbolic Laplacian $SL$. Denote the symmetric polynomial

$$

        P(SL')=\det(SL').
    
$$

Then the polynomial $P$ counts the number of spanning trees in the graph $G$ when we plug its Laplacian into $P$. Can you write a similar polynomial for counting the star tree with $k$ leaves?

**ChatGPT:**

Yes. We can even work with the same **deleted** Laplacian you used. First consider the full Laplacian of a simple undirected graph. For $k\ge2$ the ordinary star count is

$$
S_k(L)=[t^k]\sum_{v=1}^n\prod_{u\ne v}(1-t\,l_{vu}).
$$

Every selected off-diagonal factor contributes $-l_{vu}=1$ precisely when that edge exists. Choosing $k$ factors chooses $k$ distinct leaves. The center is unique for $k\ge2$. Edges between leaves are allowed in the host. For an induced star we would also have to exclude every edge between selected leaves.

There's a shorter polynomial using only degrees. Define $p_k(z)=\prod_{j=0}^{k-1}(z-j)/k!$. On a simple graph $p_k(d_v)=\binom{d_v}{k}$. If row and column $i$ were deleted, the sum of all entries in $L'$ equals $d_i$, since every retained row now sums to the weight of its edge to $i$. Hence

$$
S_k(L')=\sum_{v\ne i}p_k(l_{vv})+
p_k\left(\mathbf 1^T L'\mathbf 1\right).
$$

On $K_4$ with **unit** edge weights, each diagonal is three and the reduced matrix has total entry sum three. We obtain $4\binom32=12$ two-leaf stars and $4\binom33=4$ spanning stars. For $k=1$ divide the expression by two because either endpoint can be the center. For a spanning star specifically, take $k=n-1$.

One subtlety about “symmetric” is worth preserving. Relabeling vertices leaves the count unchanged. Arbitrarily permuting independent matrix entries need not. For symbolic edge weights, the first product formula gives a sum of products of distinct incident weights. The degree shortcut relies on zero-one adjacency and should not be substituted for that weighted polynomial.

[Dialogue index](README.md)
