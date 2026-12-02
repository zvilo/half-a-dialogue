# Counting Subgraphs

*Graph Algorithms — Adjacency Matrix: Counting Subgraphs*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain to me what the adjacency matrix is?

**Claude:**

The **adjacency matrix** of a graph $`G`$ with vertices $`1,\dots,n`$ is the $`n\times n`$ matrix $`A`$ with
```math
a_{ij}=\begin{cases}1&\text{if }i\text{ and }j\text{ are adjacent},\\0&\text{otherwise.}\end{cases}
```
For a simple undirected graph, $`A`$ is symmetric with zeros on the diagonal. (Variants: weighted graphs put weights in $`a_{ij}`$; multigraphs put edge multiplicities; directed graphs give non-symmetric $`A`$.)

**Example.** The path $`1-2-3`$:
```math
A=\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}.
```

**The key property: powers count walks.** $`(A^k)_{ij}`$ is the number of walks of length $`k`$ from $`i`$ to $`j`$. Proof by induction: $`(A^{k+1})_{ij}=\sum_l(A^k)_{il}a_{lj}`$ sums over the last step. Consequences:
- $`(A^2)_{ii}=d_i`$, the degree of $`i`$.
- $`\mathrm{tr}(A^k)`$ counts closed walks of length $`k`$.
- $`\mathbf 1^TA^k\mathbf 1`$ counts all walks of length $`k`$.

**Spectrum.** Since $`A`$ is real symmetric, it has real eigenvalues $`\lambda_1\ge\dots\ge\lambda_n`$, and $`\mathrm{tr}(A^k)=\sum_i\lambda_i^k`$. Spectral graph theory reads graph structure from these eigenvalues.


## Prompt 2

**Zvi:** Can you count the number of different graphs? Are two graphs the same when their adjacency matrices are equal?

**Claude:**

**Labeled graphs.** If the vertices are labeled $`1,\dots,n`$, a simple graph is determined by its adjacency matrix, and equal matrices mean the same labeled graph. Each of the $`\binom n2`$ pairs is an edge or not, so there are
```math
2^{\binom n2}
```
labeled graphs: 1, 2, 8, 64, 1024 for $`n=1,\dots,5`$.

**Unlabeled graphs (up to isomorphism).** Usually "the same graph" means isomorphic: there's a relabeling (a permutation matrix $`P`$) with $`A'=PAP^T`$. Different labelings of one graph give different matrices, so counting matrices overcounts. The number of non-isomorphic graphs is
```math
1,\ 2,\ 4,\ 11,\ 34,\ 156,\ 1044,\ 12346,\dots\qquad(n=1,\dots,8),
```
computed by Pólya's enumeration theorem (Burnside's lemma applied to $`S_n`$ acting on pairs). Asymptotically it's $`\sim2^{\binom n2}/n!`$, because almost all graphs have no symmetry.

So: equal adjacency matrices $`\Rightarrow`$ same labeled graph; isomorphic graphs can have different matrices, related by $`A'=PAP^T`$.


## Prompt 3

**Zvi:** Can you count the number of different directed graphs? Are two directed graphs the same when their adjacency matrices are equal?

**Claude:**

**Labeled directed graphs.** Each ordered pair $`(i,j)`$ with $`i\ne j`$ is an arc or not, so there are
```math
2^{n(n-1)}
```
labeled digraphs without loops ($`2^{n^2}`$ if loops are allowed). As before, equal adjacency matrices mean the same labeled digraph; now $`A`$ needn't be symmetric.

**Up to isomorphism** ($`A'=PAP^T`$), the counts of loopless digraphs are
```math
1,\ 3,\ 16,\ 218,\ 9608,\ 1540944,\dots\qquad(n=1,\dots,6).
```
For $`n=2`$: no arc, one arc (both directions are isomorphic), or both arcs.

**Related counts:** tournaments (exactly one arc between each pair) up to isomorphism: 1, 1, 2, 4, 12, 56, …; oriented graphs (at most one arc per pair) and DAGs have their own sequences, all computable with Pólya-type counting.


## Prompt 4

**Zvi:** Let $`G`$ be a simple graph. I'd like to count the number of different triangle subgraphs $`C_3`$. Can you explain how to do it efficiently when the adjacency matrix is given?

**Claude:**

**The formula.**
```math
\#\text{triangles}=\frac{\mathrm{tr}(A^3)}{6}.
```
**Why.** $`\mathrm{tr}(A^3)=\sum_i(A^3)_{ii}`$ counts closed walks of length 3. In a simple graph, a closed walk of length 3 must visit three distinct vertices (no loops, and going back and forth takes an even number of steps), so it's a triangle. Each triangle gives 6 closed walks: 3 starting vertices times 2 directions.

**Efficient computation.**
1. Compute $`A^2`$, then only the diagonal of $`A^2\cdot A`$: $`\mathrm{tr}(A^3)=\sum_{i,j}(A^2)_{ij}a_{ji}`$, which costs $`O(n^2)`$ after $`A^2`$. Equivalently, $`\sum_{\{i,j\}\in E}(A^2)_{ij}`$ counts each triangle 3 times: once per edge, with $`(A^2)_{ij}`$ = the number of common neighbors.
2. So the cost is dominated by one matrix multiplication.

For sparse graphs, a combinatorial method is better: order vertices by degree, and for each edge $`(u,v)`$ with $`u`$ before $`v`$, intersect the "forward" neighbor lists. That counts each triangle exactly once.

![Circular graph of 12 vertices with lightly shaded triangles and the triangle count in the title.](fig/graphs-counting-subgraphs-p04-1.svg)

*Figure 1. Counting triangles algebraically: the diagonal entry (A³)$`_{ii}`$ counts closed walks of length 3 from vertex i, and each triangle is counted 6 times (3 starting vertices × 2 directions), so trace(A³)/6 is the number of triangles. With fast matrix multiplication this takes O(n$`^ω`$) time.*


## Prompt 5

**Zvi:** Can you explain what the time complexity of your algorithm is?

**Claude:**

- **Matrix method:** one matrix product $`A^2`$ plus $`O(n^2)`$ for the trace. With schoolbook multiplication, $`O(n^3)`$; with fast matrix multiplication, $`O(n^\omega)`$, where the current bound is $`\omega<2.372`$.
- **Sparse graphs** with $`m`$ edges: the degree-ordering method runs in $`O(m^{3/2})`$, since each vertex has at most $`O(\sqrt m)`$ forward neighbors. Alon, Yuster and Zwick combined both ideas to get $`O(m^{2\omega/(\omega+1)})\approx O(m^{1.41})`$.
- **Lower bounds:** reading the graph takes $`\Omega(n^2)`$ (dense) or $`\Omega(m)`$. Whether triangles can be detected in $`O(n^2)`$ time is open; it's closely tied to whether $`\omega=2`$. Conversely, Boolean matrix multiplication can be reduced to triangle detection in some settings, which is why triangle counting is a benchmark problem in fine-grained complexity.


## Prompt 6

**Zvi:** Now suppose we are given that there are no triangles in $`G`$, i.e.,

```math
\operatorname{Tr}(A^3)=0
```

I'd like to count the number of subgraphs $`C_4`$, i.e., cycles with 4 nodes and 4 edges.
Can you change the previous algorithm to do it for us?

**Claude:**

Yes, and in fact the formula doesn't even need the no-triangle assumption.

**Closed walks of length 4.** Starting at a vertex $`v`$, a closed walk of length 4 is one of:
1. $`v\to u\to v\to w\to v`$ (out and back twice, $`u=w`$ allowed): $`d_v^2`$ walks.
2. $`v\to u\to w\to u\to v`$ with $`w\ne v`$: $`\sum_{u\sim v}(d_u-1)`$ walks.
3. Around a 4-cycle through $`v`$: 2 walks per 4-cycle through $`v`$.

(Triangles can't appear in a closed walk of length 4.) Summing over $`v`$:
```math
\mathrm{tr}(A^4)=\sum_vd_v^2+\sum_ud_u(d_u-1)+8\,c_4=2\sum_vd_v^2-2m+8\,c_4 .
```
So
```math
c_4=\frac{\mathrm{tr}(A^4)-2\sum_vd_v^2+2m}{8},
```
where $`m`$ is the number of edges.

**Check.** The 4-cycle: $`\mathrm{tr}(A^4)=\sum\lambda^4=2^4+0+0+(-2)^4=32`$, $`\sum d^2=16`$, $`m=4`$, so $`c_4=(32-32+8)/8=1`$. I also verified the formula against brute-force counting on 200 random graphs.

**Cost:** the same as triangles, one matrix product plus $`O(n^2)`$, since $`\mathrm{tr}(A^4)=\sum_{i,j}\big((A^2)_{ij}\big)^2`$.


## Prompt 7

**Zvi:** What about extending the previous problem to counting the number of cycles with $`k`$ nodes, where it is given that there are no cycles of length less than $`k`$?

**Claude:**

The idea extends using **non-backtracking walks**.

**The problem with $`\mathrm{tr}(A^k)`$.** For $`k\ge4`$, closed walks of length $`k`$ include walks that go back and forth along edges (tree-like walks), not just cycles. Under the assumption that there are no cycles shorter than $`k`$ (girth $`\ge k`$), these tree-like walks are the only non-cycle closed walks, so we need to remove exactly them.

**Non-backtracking walks.** A walk is non-backtracking if it never immediately reverses an edge ($`v_{t+1}\ne v_{t-1}`$). Let $`A_t`$ count non-backtracking walks of length $`t`$ between each pair of vertices. Then
```math
A_0=I,\quad A_1=A,\quad A_2=A^2-D,\quad A_{t+1}=A_tA-A_{t-1}(D-I)\ \ (t\ge2),
```
where $`D`$ is the diagonal degree matrix. ($`A_2=A^2-D`$ removes the $`d_i`$ walks $`i\to j\to i`$; in general, the correction removes walks whose last step reverses the previous one.)

**The count.** If the girth is at least $`k`$, a closed non-backtracking walk of length $`k`$ is a $`k`$-cycle traversed from some starting point in some direction. (Any closed non-backtracking walk contains a cycle of length at most its own length; a tail would require a shorter cycle.) So
```math
c_k=\frac{\mathrm{tr}(A_k)}{2k}\qquad(\text{girth}\ge k).
```

**Check.** The Petersen graph has girth 5, and the formula gives $`c_5=12`$, matching brute-force enumeration.


## Prompt 8

**Zvi:** This is wrong since an edge is not a cycle, but you count it as a cycle of length 2. You need to remove all the even cycles which are using the same path twice.

**Claude:**

Yes, that's exactly the danger with plain powers of $`A`$: the walk $`i\to j\to i`$ uses one edge twice and looks like a "cycle of length 2," and longer walks that go out along a path and come back the same way look like even cycles. Those must be removed.

That's what the recursion in my answer does, and let me make the correspondence explicit:
- $`A_2=A^2-D`$: the diagonal of $`A^2`$ is $`d_i`$, which is precisely the number of walks $`i\to j\to i`$, the "length-2 cycles." Subtracting $`D`$ removes all of them.
- $`A_{t+1}=A_tA-A_{t-1}(D-I)`$: the product $`A_tA`$ extends each non-backtracking walk by one step in every possible way. For a walk ending $`\dots\to x\to j`$, one of the extensions steps back to $`x`$, which is a backtrack. The term $`A_{t-1}(D-I)`$ counts exactly those immediate reversals (with a correction for $`t=1`$ built into the recursion) and removes them.

So walks that use an edge twice in a row are never counted, at any length, and walks that retrace a path (go $`k'`$ steps out and come back) are excluded because their turning point is a backtrack. Under the girth assumption, what remains in $`\mathrm{tr}(A_k)`$ is exactly $`2k`$ times the number of $`k`$-cycles.

What the recursion does *not* exclude is a walk that goes around a shorter cycle; that's why the girth assumption is needed.


## Prompt 9

**Zvi:** Can you write a specific, correct formula using $`\alpha_j A^j`$, or the powers $`\beta_j L^j`$ of the Laplacian $`L=D-A`$?

**Claude:**

**With powers of $`A`$ alone: impossible in general.** A formula $`c_k=\sum_j\alpha_j\mathrm{tr}(A^j)`$ would depend only on the spectrum of $`A`$. But $`K_{1,4}`$ (a star) and $`C_4\cup K_1`$ (a 4-cycle plus an isolated vertex) are both triangle-free, have the same spectrum $`\{2,0,0,0,-2\}`$, and have $`c_4=0`$ and $`c_4=1`$. So no combination of $`\mathrm{tr}(A^j)`$ counts 4-cycles, even with the girth assumption.

**With powers of $`L`$ alone: also impossible.** I searched for a counterexample and found one: $`P_2\times P_3`$ (the $`2\times3`$ grid, a "domino") together with a disjoint edge, versus $`K_{2,3}`$ together with a disjoint path on 3 vertices. Both are triangle-free on 8 vertices with the same Laplacian spectrum $`\{0,0,1,2,2,3,3,5\}`$, but the first has two 4-cycles and the second has three.

**Mixing $`A`$ and $`L`$ works for $`c_4`$.** Since $`\mathrm{tr}(L)=\sum d_i=2m`$ and $`\mathrm{tr}(L^2)=\sum d_i^2+2m`$, the formula from before becomes
```math
c_4=\frac{\mathrm{tr}(A^4)-2\,\mathrm{tr}(L^2)+3\,\mathrm{tr}(L)}{8},
```
valid for every simple graph. (Check: $`C_4`$ has $`\mathrm{tr}(A^4)=32`$, Laplacian eigenvalues $`0,2,2,4`$, so $`(32-48+24)/8=1`$; $`K_{1,4}`$ has $`\mathrm{tr}(A^4)=32`$, Laplacian eigenvalues $`0,1,1,1,5`$, so $`(32-56+24)/8=0`$.) I verified it on 100 random graphs.

**In general,** the correct formula $`c_k=\mathrm{tr}(A_k)/(2k)`$ is a trace of a polynomial in the non-commuting matrices $`A`$ and $`D`$, not in $`A`$ alone. For **$`d`$-regular graphs**, $`D=dI`$ commutes with everything, and then $`A_k=q_k(A)`$ is a genuine polynomial: $`q_0=1`$, $`q_1=x`$, $`q_2=x^2-d`$, $`q_{t+1}=xq_t-(d-1)q_{t-1}`$. So for regular graphs of girth $`\ge k`$,
```math
c_k=\frac{1}{2k}\sum_j\alpha_j\mathrm{tr}(A^j),\qquad q_k(x)=\sum_j\alpha_jx^j,
```
and equivalently in powers of $`L=dI-A`$.


## Prompt 10

**Zvi:** Let $`C=[c_{i,j}]=A\times B`$ be the standard matrix multiplication and let $`ind_{A\times B}=[ind_{i,j}]`$ be the diagonal matrix where

```math
ind_{i,j}=\begin{cases}
0, & \text{if } i\neq j,\\
c_{i,j}, & \text{if } i= j.
\end{cases}
```

Let us define the following operation


```math
A\circ B= A\times B -ind_{A\times B}
```

I think using the operation $`\circ`$, one may produce an algorithm that counts the number of simple cycles of length $`k`$ given that there are no simple cycles of length less than $`k`$. Can you write the algorithm?

**Claude:**

Let's see what $`\circ`$ computes. $`(A\circ B)_{ij}=(AB)_{ij}`$ for $`i\neq j`$ and $`0`$ on the diagonal: it removes the walks that end where they started.

**Iterate it.** Define
```math
W_1=A,\qquad W_{t+1}=W_t\circ A .
```
Then $`(W_t)_{ij}`$ counts walks of length $`t`$ from $`i`$ to $`j`$ that **never return to $`i`$** at any intermediate step: every time a walk would come back to its start, that entry is on the diagonal and gets removed, and it's never extended further.

**Algorithm.**
1. Compute $`W_1,\dots,W_{k-1}`$ with $`\circ`$.
2. $`F_k=\mathrm{tr}(W_{k-1}A)`$ counts closed walks of length $`k`$ whose **first return** to the starting vertex happens at step $`k`$.
3. Output $`F_k/(2k)`$.

**What it gets right.** For $`k=3`$: $`W_2=A^2-D`$ (exactly $`A\circ A`$), and $`\mathrm{tr}(W_2A)=\mathrm{tr}(A^3)`$, so the output is the triangle count. For every $`k`$, all $`k`$-cycles are counted correctly ($`2k`$ first-return walks per cycle), and the walks $`i\to j\to i`$ are excluded. In fact, for **odd** $`k`$ with no shorter cycles, the output is exact: a closed walk of odd length contains an odd cycle, which must then have length exactly $`k`$, so the walk is the cycle.

**What it doesn't remove.** $`\circ`$ forbids returning to the *start*, not revisiting other vertices. For **even** $`k\ge4`$, first-return walks also include tree-like walks such as $`i\to a\to b\to a\to i`$, which go out and come back without passing through $`i`$. So for even $`k`$ this output overcounts, and a further correction is needed.


## Prompt 11

**Zvi:** This is not true. Your output is too big. You count many non-simple cycles. For example, if $`k=2k'`$ is even, you count the cycle going $`k'`$ steps and return. This is not a simple cycle, but you count it in your algorithm. A better approach is to count the number of simple paths of length $`k-1`$ that start at node $`i`$ and end at node $`j`$ and check if there is an edge between node $`i`$ and node $`j`$.

**Claude:**

You're right that the $`\circ`$ output is too big for even $`k`$: it removes returns to the starting vertex, but the walk that goes $`k'`$ steps out and comes back the same way never touches the start in between, so it survives. That's the tree-like overcount I mentioned, and it means the $`\circ`$ iteration alone doesn't solve the problem (it's exact only for odd $`k`$).

Your approach is the right one:
```math
c_k=\frac{1}{2k}\sum_{\{i,j\}\in E}\ 2\,p_{k-1}(i,j)=\frac1{2k}\sum_{i,j}a_{ij}\,p_{k-1}(i,j),
```
where $`p_{k-1}(i,j)`$ is the number of **simple** paths of length $`k-1`$ from $`i`$ to $`j`$. Each $`k`$-cycle is counted $`2k`$ times: once for each of its $`k`$ edges as the closing edge $`\{i,j\}`$, in each of the 2 directions.

**How to compute simple paths.**
- **In general,** counting simple paths of length $`k-1`$ is hard: it's #W[1]-hard with parameter $`k`$, and exact algorithms are exponential in $`k`$ (inclusion–exclusion, or color coding in $`2^{O(k)}n^{\omega}`$ for approximate counting).
- **Under your assumption (no cycles shorter than $`k`$),** it's easy: a non-backtracking walk of length $`\le k-1`$ that revisited a vertex would contain a cycle of length $`<k`$, so **simple paths of length $`k-1`$ are exactly the non-backtracking walks of length $`k-1`$**. Therefore $`p_{k-1}(i,j)=(A_{k-1})_{ij}`$ from the non-backtracking recursion, and
  ```math
  c_k=\frac{\mathrm{tr}(A\,A_{k-1})}{2k}.
  ```
  This agrees with $`\mathrm{tr}(A_k)/(2k)`$, because $`AA_{k-1}=A_k+(D-I)A_{k-2}`$ and the girth assumption makes $`\mathrm{tr}\big((D-I)A_{k-2}\big)=0`$ for $`k\ge3`$.


## Prompt 12

**Zvi:** What if I'd like to use $`\circ`$?

**Claude:**

Then the natural place to use $`\circ`$ is on **directed edges** rather than on vertices, because there "backtracking" becomes "returning to the reverse edge," which is exactly the kind of entry an operation like $`\circ`$ can remove.

**Hashimoto's construction.** Index rows and columns by the $`2m`$ directed edges $`u\to v`$. Let
- $`M`$: the "continue" matrix, $`M_{(u\to v),(x\to w)}=1`$ if $`x=v`$ (the second edge starts where the first ends);
- $`J`$: the "reverse" matrix, $`J_{(u\to v),(v\to u)}=1`$.

Then $`B=M-J`$ is the **non-backtracking matrix**: $`B_{(u\to v),(v\to w)}=1`$ iff $`w\ne u`$. Removing $`J`$ from $`M`$ is the edge analogue of your $`\circ`$, which removes the diagonal; here the "forbidden return" is to the reverse of the current edge, which is exactly the backtrack. Powers $`B^t`$ count non-backtracking walks, with no second-order recursion needed.

**Counting cycles.**
```math
c_k=\frac{\mathrm{tr}(B^k)}{2k}\qquad\text{whenever }\ \text{girth}\le k<2\cdot\text{girth}.
```
$`\mathrm{tr}(B^k)`$ counts closed walks that are non-backtracking even across the end (the last edge doesn't reverse the first), so tails are excluded. A closed walk of this kind that isn't a cycle must go around at least two cycles, so its length is at least twice the girth.

**Checks.** On the Petersen graph (girth 5), $`\mathrm{tr}(B^k)/(2k)`$ gives 12, 10, 15, 20 for $`k=5,6,8,9`$, all matching brute force, while the vertex formula $`\mathrm{tr}(A_k)/(2k)`$ fails at $`k=8,9`$ (it gives 22 and 33, because it allows tails around shorter cycles). On 935 tests with random graphs and all $`k`$ in the range above, the edge formula matched brute force every time.

This is also the matrix in the Ihara zeta function of the graph, which you'll meet again below.


## Prompt 13

**Zvi:** Can you write the code in Python for Google Colab?

**Claude:**

Here's a self-contained notebook cell. It includes the formulas, both non-backtracking methods, your $`\circ`$ operation, and a brute-force counter to check them.

```python
# Counting cycles with matrices — run in Google Colab
import numpy as np
import networkx as nx

def circ(X, Y):
    """Your operation: X∘Y = XY with the diagonal removed."""
    Z = X @ Y
    return Z - np.diag(np.diag(Z))

def count_triangles(A):
    A = np.asarray(A, dtype=np.int64)
    return int(np.trace(A @ A @ A)) // 6

def count_c4(A):
    """4-cycles in any simple graph."""
    A = np.asarray(A, dtype=np.int64)
    d = A.sum(1); m = d.sum() // 2
    A2 = A @ A
    return int(np.trace(A2 @ A2) - 2 * (d ** 2).sum() + 2 * m) // 8

def nonbacktracking_powers(A, k):
    """A_t[i,j] = number of non-backtracking walks of length t from i to j, t = 0..k."""
    A = np.asarray(A, dtype=np.int64); n = len(A)
    D = np.diag(A.sum(1)); I = np.eye(n, dtype=np.int64)
    P = [I, A.copy()]
    if k >= 2:
        P.append(A @ A - D)                 # = circ(A, A)
    for t in range(2, k):
        P.append(P[t] @ A - P[t - 1] @ (D - I))
    return P

def count_ck_girth(A, k):
    """k-cycles, valid if there are no cycles shorter than k."""
    return int(np.trace(nonbacktracking_powers(A, k)[k])) // (2 * k)

def hashimoto(A):
    """Non-backtracking matrix B = M - J on directed edges."""
    A = np.asarray(A); n = len(A)
    E = [(u, v) for u in range(n) for v in range(n) if A[u, v]]
    idx = {e: i for i, e in enumerate(E)}
    B = np.zeros((len(E), len(E)), dtype=np.int64)
    for (u, v) in E:
        for w in range(n):
            if A[v, w] and w != u:
                B[idx[(u, v)], idx[(v, w)]] = 1
    return B

def count_ck_hashimoto(A, k):
    """k-cycles, valid if girth <= k < 2 * girth."""
    B = hashimoto(A)
    return int(np.trace(np.linalg.matrix_power(B, k))) // (2 * k)

def first_return_count(A, k):
    """Your ∘-iteration: closed walks whose first return is at step k, divided by 2k.
    Exact for k = 3; overcounts tree-like walks for k >= 4."""
    A = np.asarray(A, dtype=np.int64); W = A.copy()
    for _ in range(k - 2):
        W = circ(W, A)
    return np.trace(W @ A) / (2 * k)

def count_cycles_bruteforce(A, k):
    """Exact count by depth-first search over simple paths (exponential in k)."""
    A = np.asarray(A); n = len(A); nbr = [np.flatnonzero(A[v]) for v in range(n)]
    total = 0
    def dfs(start, v, depth, seen):
        nonlocal total
        if depth == k:
            total += int(A[v, start]); return
        for w in nbr[v]:
            if w > start and w not in seen:
                seen.add(w); dfs(start, w, depth + 1, seen); seen.remove(w)
    for s in range(n):
        dfs(s, s, 1, {s})
    return total // 2

# --- demo: the Petersen graph (girth 5) ---
A = nx.to_numpy_array(nx.petersen_graph(), dtype=int)
for k in [5, 6, 8, 9]:
    print(k, count_cycles_bruteforce(A, k), count_ck_girth(A, k),
          count_ck_hashimoto(A, k), first_return_count(A, k))
```

**Output I got** (columns: $`k`$, brute force, vertex non-backtracking, Hashimoto, $`\circ`$ first-return):
```
5 12 12 12 12.0
6 10 10 10 30.0
8 15 22 15 165.0
9 20 33 20 400.0
```
- $`k=5`$: everything agrees, including the $`\circ`$ count (odd $`k`$, girth $`=5`$).
- $`k=6`$: the non-backtracking methods are exact; the $`\circ`$ count is 30 instead of 10, because of tree-like walks (even $`k`$).
- $`k=8,9`$: the girth assumption fails ($`5<k`$); Hashimoto is still exact (since $`k<10`$), while the vertex method and $`\circ`$ overcount.

So use the method that matches your assumption: vertex non-backtracking or $`\circ`$ (odd $`k`$ only) for girth $`\ge k`$, and Hashimoto for girth $`\le k<2\cdot`$girth. (The last column is printed as a float on purpose, since in general it needn't be an integer.)


## Prompt 14

**Zvi:** Can you define what a star tree (star graph) is?

**Claude:**

A **star** $`K_{1,s}`$ (star graph, star tree) is a tree with one central vertex joined to $`s`$ leaves, and no other edges. It has $`s+1`$ vertices and $`s`$ edges.

- $`K_{1,1}`$ is a single edge, $`K_{1,2}`$ is a path with 3 vertices, $`K_{1,3}`$ is the "claw."
- It's the complete bipartite graph with parts of sizes 1 and $`s`$.
- Its adjacency spectrum is $`\pm\sqrt s`$ and $`0`$ (with multiplicity $`s-1`$); its Laplacian spectrum is $`0`$, $`1`$ ($`s-1`$ times), and $`s+1`$.

The claw $`K_{1,3}`$ is important in structural graph theory: claw-free graphs (such as line graphs) have special properties, for instance a polynomial-time algorithm for maximum independent set.


## Prompt 15

**Zvi:** Is there an algorithmic way to count the number of star subtrees?

**Claude:**

Yes, and it's much easier than for cycles, because a star is determined by its center and a choice of leaves.

**Counting.** For $`s\ge2`$, a copy of $`K_{1,s}`$ is a center $`v`$ plus $`s`$ of its neighbors:
```math
\#K_{1,s}=\sum_v\binom{d_v}{s}.
```
(For $`s=1`$, divide by 2, since an edge has two possible centers.) The degrees are the row sums of $`A`$, so the cost is $`O(n^2)`$ (or $`O(m)`$ for sparse graphs).

**A generating polynomial.**
```math
S_G(x)=\sum_v(1+x)^{d_v}=\sum_{s\ge0}\Big(\sum_v\binom{d_v}{s}\Big)x^s,
```
so the coefficient of $`x^s`$ counts stars $`K_{1,s}`$ for $`s\ge2`$ (with the edge count doubled at $`s=1`$ and $`n`$ at $`s=0`$). In matrix form, $`S_G(x)=\mathrm{tr}\big((1+x)^D\big)`$, with $`D`$ the degree matrix.

**Example.** $`K_{1,3}`$ itself has degrees $`3,1,1,1`$: $`S(x)=(1+x)^3+3(1+x)=4+6x+3x^2+x^3`$, so it contains three $`K_{1,2}`$'s and one $`K_{1,3}`$.


## Prompt 16

**Zvi:** Does there exist such a polynomial for any subgraph in general?

**Claude:**

Yes, in the sense that for every fixed graph $`H`$, the number of copies of $`H`$ in $`G`$ is a polynomial in the entries $`a_{ij}`$:
```math
N_H(G)=\frac{1}{|\mathrm{Aut}(H)|}\sum_{\varphi:V(H)\hookrightarrow V(G)}\ \prod_{\{u,w\}\in E(H)}a_{\varphi(u)\varphi(w)},
```
summing over injective maps. It has degree $`|E(H)|`$ and is invariant under relabeling the vertices of $`G`$.

**Homomorphism counts** are often nicer: $`\hom(H,G)=\sum_{\varphi}\prod a_{\varphi(u)\varphi(w)}`$ over *all* maps (not necessarily injective). Then $`\hom(C_k,G)=\mathrm{tr}(A^k)`$ and $`\hom(P_k,G)=\mathbf1^TA^{k}\mathbf1`$ (walks). Subgraph counts and homomorphism counts determine each other by Möbius inversion over the quotients of $`H`$ (Lovász): the triangle and $`C_4`$ formulas are small instances of this.

**Generating polynomials for families.** For whole families of subgraphs there are classical polynomials: stars (as above), spanning forests ($`\det(I+xL)`$, below), matchings (the matching polynomial), independent sets, and cycles (through the Ihara zeta function). But a polynomial with a *short formula*, like a determinant, exists only for special families: there's no determinant formula for matchings in general graphs, because counting perfect matchings is #P-complete (Valiant), even though it's a polynomial in the $`a_{ij}`$.


## Prompt 17

**Zvi:** For what subgraphs $`H`$ is this approach reasonable from a complexity point of view?

**Claude:**

It's reasonable when $`H`$ has small **treewidth** (for homomorphism counts) or small **vertex cover** (for subgraph counts).

- **Homomorphisms.** $`\hom(H,G)`$ can be computed in $`O(n^{\mathrm{tw}(H)+1})`$ time by dynamic programming over a tree decomposition of $`H`$. Cycles have treewidth 2, so $`\hom(C_k,G)=\mathrm{tr}(A^k)`$ is cheap, as we saw.
- **Subgraph copies.** Counting copies of $`H`$ requires the homomorphism counts of all quotients of $`H`$ (its "spasm"), and the complexity is governed by the largest treewidth among them (Curticapean, Dell and Marx, 2017). For a class of patterns, counting is fixed-parameter tractable exactly when the patterns have **bounded vertex-cover number** (Curticapean and Marx, 2014); otherwise it's #W[1]-hard.

**Examples**
- **Stars:** vertex cover 1, linear time from degrees.
- **Triangles, $`C_4`$:** constant size; one matrix product.
- **Cycles and paths of length $`k`$:** vertex cover grows with $`k`$, so counting is #W[1]-hard in $`k`$ (Flum and Grohe, 2004). Matrix formulas exist for $`k\le7`$ in $`O(n^\omega)`$ time (Alon, Yuster and Zwick), but the number of correction terms explodes beyond that.
- **Cliques $`K_k`$:** the hardest; the best algorithms take about $`n^{\omega k/3}`$.

So the "polynomial in $`A`$" approach is efficient for patterns that are small, tree-like, or have a small set of vertices touching all edges.


## Prompt 18

**Zvi:** What about counting forests?

**Claude:**

Forests have one of the most beautiful formulas in the subject.

**Spanning trees (Kirchhoff's matrix-tree theorem).** With the Laplacian $`L=D-A`$, the number of spanning trees is any cofactor of $`L`$, or
```math
\tau(G)=\frac1n\prod_{i=2}^n\mu_i,
```
the product of the non-zero Laplacian eigenvalues divided by $`n`$.

**Spanning forests.** A rooted spanning forest is a spanning forest with one marked vertex (root) in each tree. Then
```math
\det(I+L)=\#\{\text{rooted spanning forests}\},
```
and with a variable,
```math
\det(I+xL)=\sum_{j=0}^{n-1}f_j\,x^j,\qquad f_j=\#\{\text{rooted spanning forests with }j\text{ edges}\},
```
i.e. with $`n-j`$ trees. A forest with trees $`T_1,\dots,T_c`$ can be rooted in $`\prod|T_i|`$ ways, so $`f_j=\sum_F\prod_i|T_i|`$ over unrooted forests with $`j`$ edges. In particular $`f_{n-1}=n\,\tau(G)`$, which recovers the matrix-tree theorem.

**Example.** The path $`P_3`$: $`\det(I+xL)=(1+x)(1+3x)=1+4x+3x^2`$. Indeed: one empty forest; four rooted forests with one edge (2 edges times 2 roots of the 2-vertex tree); three rooted spanning trees (one tree, three roots).

**Unrooted forests** (each forest counted once) don't have a determinant formula; counting them is #P-hard in general, and they're an evaluation of the Tutte polynomial.


## Prompt 19

**Zvi:** What is the meaning of the coefficient of $`x^i`$
in

```math
\det(I + x^2 L^2)
```


**Claude:**

**Odd powers vanish:** $`\det(I+x^2L^2)=\prod_i(1+x^2\mu_i^2)`$ is a polynomial in $`x^2`$.

**Coefficients as symmetric functions.** The coefficient of $`x^{2k}`$ is $`e_k(\mu_1^2,\dots,\mu_n^2)`$, the sum of all principal $`k\times k`$ minors of $`L^2`$.

**Combinatorial meaning, version 1: pairs of rooted forests.** Factor
```math
\det(I+x^2L^2)=\det(I+ixL)\det(I-ixL)=P(ix)P(-ix),\qquad P(y)=\det(I+yL)=\sum_jf_jy^j .
```
Multiplying out, the coefficient of $`x^{2k}`$ is
```math
c_{2k}=\sum_{j=0}^{2k}(-1)^{k+j}f_j\,f_{2k-j},
```
a signed count of **pairs of rooted spanning forests** with $`2k`$ edges in total. For $`P_3`$ ($`f=1,4,3`$): $`\det(I+x^2L^2)=1+10x^2+9x^4`$, and indeed $`c_2=-1\cdot3+4\cdot4-3\cdot1=10`$, $`c_4=3\cdot3=9`$.

**Version 2: squares of forest minors.** Since $`L`$ is symmetric, Cauchy–Binet gives each principal minor of $`L^2`$ as $`\sum_T\det(L[S,T])^2`$, so
```math
c_{2k}=\sum_{|S|=|T|=k}\det\big(L[S,T]\big)^2 .
```
By the **all-minors matrix-tree theorem** (Chaiken, 1982), each minor $`\det L[S,T]`$ is a signed count of spanning forests determined by the deleted rows and columns: forests in which each tree contains exactly one vertex outside $`S`$ and one outside $`T`$, with a sign from how these vertices are matched. So the coefficients are sums of squares of signed forest counts, non-negative, as they must be.


## Prompt 20

**Zvi:** What about

```math
P_2=\det(I + x L+ x^2 B)
```

For what $`B`$ does the polynomial $`P_2`$ make sense?

**Claude:**

Expanding, $`\det(I+xL+x^2B)`$ is a polynomial of degree $`2n`$ in $`x`$ for any $`B`$, so it always "makes sense" algebraically. The question is for which $`B`$ it has a combinatorial meaning. Three natural cases:

**1. $`B=\frac14L^2`$:** $`I+xL+\frac{x^2}4L^2=(I+\frac x2L)^2`$, so $`P_2=\det(I+\frac x2L)^2`$, the square of the forest polynomial. Nothing new, but it shows that $`B`$ "comparable to $`L^2`$" produces products of forest counts.

**2. The non-backtracking case (the most important).** Replace $`L`$ by $`-A`$ and take $`B=D-I`$:
```math
\det\big(I-uA+u^2(D-I)\big).
```
By the **Ihara–Bass formula**, this equals $`(1-u^2)^{n-m}/\zeta_G(u)`$, where
```math
\zeta_G(u)=\prod_{[\gamma]}\frac{1}{1-u^{|\gamma|}}
```
is the **Ihara zeta function**, a product over primitive closed non-backtracking cycles (up to rotation). Taking logarithms,
```math
\log\zeta_G(u)=\sum_{k\ge1}\frac{N_k}{k}u^k,\qquad N_k=\mathrm{tr}(B_{\mathrm{H}}^k),
```
where $`B_{\mathrm{H}}`$ is Hashimoto's non-backtracking matrix from before. So with $`B=D-I`$ the quadratic determinant is the generating function of exactly the non-backtracking closed walks we used to count cycles. The quadratic term is what makes the walks non-backtracking. In terms of $`L=D-A`$: $`I-uA+u^2(D-I)=(1-u^2)I+uL-u(1-u)D`$.

**3. Regular graphs.** If $`G`$ is $`d`$-regular, $`D=dI`$, and everything is a polynomial in $`A`$ (or $`L`$); then $`\det(I+xL+x^2B)`$ with $`B`$ a polynomial in $`L`$ factors over the eigenvalues: $`\prod_i(1+x\mu_i+x^2\beta(\mu_i))`$.

So the answer: $`P_2`$ is meaningful when $`B`$ is chosen to encode a local constraint on walks, and $`B=D-I`$ (with the linear term $`-uA`$) is the classical choice, giving the Ihara zeta function.


## Prompt 21

**Zvi:** What about $`B`$ being a complex matrix?

**Claude:**

Algebraically nothing breaks: the determinant is a polynomial in the entries, so complex $`B`$ (or complex edge weights in $`L`$) gives a polynomial with complex coefficients. What changes is the interpretation:
- **Real, non-negative weights** give counts or weighted counts.
- **Complex weights** give *phased* counts: each structure contributes a complex number, and contributions can cancel. That's useful when you want to separate structures by a property (orientation, parity, winding) that the phase records.

To keep the spectral picture, the natural choice is a **Hermitian** matrix: put $`e^{i\theta_{uv}}`$ on edge $`(u,v)`$ and $`e^{-i\theta_{uv}}=e^{i\theta_{vu}}`$ on the reverse. Then the eigenvalues stay real, and the phases accumulate around cycles. The quantity that matters is the **holonomy** of a cycle $`\gamma`$, the sum $`\theta_\gamma=\sum_{(u,v)\in\gamma}\theta_{uv}`$ of the phases along it (like the magnetic flux through a loop). Determinants then weight each cycle by a function of its holonomy.


## Prompt 22

**Zvi:** Can you find a complex $`B`$ with combinatorial interpretation?

**Claude:**

Yes: the **magnetic (connection) Laplacian**, and Kenyon's theorem gives it an exact combinatorial meaning.

**Definition.** $`L_\theta=D-A_\theta`$, where $`(A_\theta)_{uv}=e^{i\theta_{uv}}`$ for each edge, with $`\theta_{vu}=-\theta_{uv}`$.

**Kenyon's theorem (2011).**
```math
\det L_\theta=\sum_F\ \prod_{\gamma\in F}\big(2-2\cos\theta_\gamma\big),
```
summing over **cycle-rooted spanning forests** $`F`$: spanning subgraphs in which every connected component has exactly one cycle (is unicyclic), with $`\theta_\gamma`$ the holonomy of the component's cycle. Trees with roots are replaced by cycles, and each cycle is weighted by $`2-2\cos\theta_\gamma=|1-e^{i\theta_\gamma}|^2`$.

**Consequences**
- With $`\theta=0`$ (no phases), every weight is 0 and $`\det L=0`$, as it should be (the ordinary Laplacian is singular).
- With small phases, $`2-2\cos\theta_\gamma\approx\theta_\gamma^2`$, linking cycle counts to "flux."
- The same phases in the Ihara determinant, $`\det\big(I-uA_\theta+u^2(D-I)\big)`$, weight each non-backtracking closed walk by $`e^{i\theta_\gamma}`$.


## Prompt 23

**Zvi:** Can we use that to count cycles whose length is odd?

**Claude:**

Yes, and it's a clean special case: put phase $`\pi`$ on every edge.

**Signs.** With $`\theta_{uv}=\pi`$, $`A_\theta=-A`$ and $`L_\theta=D+A=Q`$, the **signless Laplacian**. A cycle of length $`\ell`$ has holonomy $`\ell\pi`$, so
```math
2-2\cos(\ell\pi)=\begin{cases}4,&\ell\text{ odd},\\0,&\ell\text{ even}.\end{cases}
```
Even cycles are killed and odd cycles get weight 4.

**Kenyon's theorem then says**
```math
\det(D+A)=\sum_F4^{c(F)},
```
over spanning subgraphs $`F`$ whose components are all unicyclic with an **odd** cycle, with $`c(F)`$ the number of components. (This is a known result for the signless Laplacian.) In particular:
- $`\det Q=0`$ iff the graph has a bipartite component, i.e. a component with no odd cycle;
- more precisely, the multiplicity of the eigenvalue 0 of $`Q`$ equals the number of bipartite components.

**Generating version.** $`\det(I+xQ)`$ expands over spanning subgraphs whose components are rooted trees or odd-unicyclic graphs, so its coefficients count structures built from trees and odd cycles.

**What signs can't do.** For walks of a *fixed* length $`k`$, the sign is just $`(-1)^k`$, so it adds nothing to $`\mathrm{tr}(A^k)`$ or to the non-backtracking counts. The parity information becomes useful when cycles of different lengths are mixed, as in determinants and forest expansions. And counting all odd cycles of every length is #P-hard in general, so no determinant can do that exactly.


## Prompt 24

**Zvi:** I'd like to understand the ideal generated by the adjacency matrix when we consider the entries $`a_{i,j}`$ as variables, the operation is matrix multiplication, and we look at all the symmetric polynomials of the powers $`A^j`$ of $`A`$ and then apply a multilinear function $`f:M\rightarrow \mathbb{R}`$.

**Claude:**

Let me make the objects precise, because there are three algebras of increasing size here.

**1. The spectral algebra.** Polynomials in the entries $`a_{ij}`$ that are invariant under orthogonal conjugation $`A\mapsto UAU^T`$ are generated by the traces $`\mathrm{tr}(A^j)`$, $`j=1,\dots,n`$ (equivalently, by the symmetric functions of the eigenvalues). In graph terms, $`\mathrm{tr}(A^j)=\hom(C_j,G)`$, closed walks. This algebra sees exactly what the spectrum sees.

**2. Walk algebra (adding a multilinear functional).** If you also apply a fixed linear functional to polynomials in $`A`$, such as the sum of all entries $`f(X)=\mathbf1^TX\mathbf1`$, you get walk counts $`\mathbf1^TA^j\mathbf1=\hom(P_j,G)`$, and products and combinations of them. These are determined by the "main" eigenvalues (those with eigenvectors not orthogonal to $`\mathbf 1`$) and the corresponding projections of $`\mathbf1`$, and they're among the invariants captured by color refinement (1-dimensional Weisfeiler–Leman): graphs that color refinement can't distinguish have equal homomorphism counts from all trees (Dvořák), in particular equal walk counts.

**3. The full permutation-invariant algebra.** Graph invariants are polynomials in $`a_{ij}`$ invariant under **simultaneous permutation** of rows and columns, $`A\mapsto PAP^T`$. Since permutations are a tiny subgroup of the orthogonal group, this ring is much larger. It's spanned by the subgraph counts $`N_H(G)`$ (or the homomorphism counts) over all graphs $`H`$; for 0/1 matrices it separates non-isomorphic graphs completely.

**A middle ground with a clean characterization.** Close $`\{A,I,J\}`$ under matrix multiplication, entrywise (Hadamard) product, transpose and linear combinations. This is the **coherent algebra** of the graph, and the invariants it produces are exactly those of the 2-dimensional Weisfeiler–Leman algorithm, which in turn are equivalent to the homomorphism counts $`\hom(H,G)`$ from all graphs $`H`$ of treewidth at most 2 (Dvořák; Dell, Grohe and Rattan).

So "matrix multiplication + symmetric polynomials of powers + a multilinear map" gives you, depending on which functionals you allow, cycle homomorphisms (spectrum), walk counts, or treewidth-2 homomorphism counts, all strictly inside the full ring of graph invariants.


## Prompt 25

**Zvi:** I want to find something related to graph theory that is not in this algebra.

**Claude:**

Here's a clean example: **the number of $`K_4`$ subgraphs**.

**The two graphs.** The $`4\times4`$ rook's graph (vertices are the cells of a $`4\times4`$ board, adjacent when in the same row or column) and the **Shrikhande graph** are both strongly regular with parameters $`(16,6,2,2)`$: 16 vertices, 6-regular, every adjacent pair has 2 common neighbors, and every non-adjacent pair has 2 common neighbors. Consequently:
- they have the same spectrum (so the spectral algebra can't tell them apart);
- they have the same walk counts;
- the 2-dimensional Weisfeiler–Leman algorithm can't distinguish them (strongly regular graphs with equal parameters are indistinguishable by 2-WL), so all invariants of the coherent algebra, and all homomorphism counts from treewidth-2 graphs, agree.

**But** the rook's graph contains 8 copies of $`K_4`$ (each row and each column is a clique of 4), while the Shrikhande graph contains **none** (its largest cliques are triangles).

So the $`K_4`$ count, a perfectly good graph invariant (a polynomial in the $`a_{ij}`$ of degree 6), is not in the algebra generated by matrix multiplication and these functionals. This matches the theory: $`K_4`$ has treewidth 3, beyond the reach of 2-WL.

Other invariants outside the algebra, for computational-complexity reasons: the chromatic number, Hamiltonicity, or the clique number in general. These are NP-hard, while everything in the algebra is computable in polynomial time, so they can't be in it unless P = NP.
