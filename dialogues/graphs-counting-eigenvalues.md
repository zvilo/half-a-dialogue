# Counting with Eigenvalues

*Graph Algorithms — Graph Algorithms: Counting with Eigenvalues*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I am reading the Alon–Yuster–Zwick paper *Finding and Counting Given Length Cycles* (1997). We can count triangles using the adjacency matrix and its eigenvalues in $`O(n^\omega)`$ time. However, counting $`K_4`$ appears to be more difficult. Can you explain the computational difference between counting $`K_3`$ and $`K_4`$?

**Claude:**

The difference is that a triangle is a **closed walk** and $`K_4`$ isn't, so triangles are visible to traces of powers of $`A`$ (and hence to the eigenvalues), while $`K_4`$ is not.

**Triangles.** $`\#K_3=\frac16\,\mathrm{tr}(A^3)=\frac16\sum_i\lambda_i^3`$. One matrix product gives it, so the cost is $`O(n^\omega)`$, with $`\omega<2.372`$. Alon, Yuster and Zwick extend this kind of trace argument to cycles of length up to 7, with correction terms for degenerate closed walks.

**$`K_4`$.** A $`K_4`$ has 6 edges and every vertex has degree 3; it's not a cycle, and no combination of closed-walk counts isolates it. The best algorithms reduce it to triangles in a bigger structure:
- **Nešetřil–Poljak (1985):** to find $`K_{3k}`$, build a graph whose vertices are the $`k`$-cliques and look for triangles there. For $`K_4`$, split it as a vertex and a triangle, or as an edge and an edge: with rectangular matrix multiplication (Eisenbrand and Grandoni, 2004), $`K_4`$ can be detected and counted in $`O(n^{\omega(1,2,1)})\approx O(n^{3.25})`$, where $`\omega(1,2,1)`$ is the exponent for multiplying $`n\times n^2`$ by $`n^2\times n`$ matrices.
- In sparse graphs with $`m`$ edges, $`K_4`$ takes $`O(m^{(\omega+1)/2})`$ (Kloks, Kratsch and Müller), versus $`O(m^{2\omega/(\omega+1)})`$ for triangles.

**The conceptual reason.** $`\hom(K_3,G)=\mathrm{tr}(A^3)`$ is a contraction of a cycle of three matrices, which matrix multiplication handles. $`\hom(K_4,G)`$ is a contraction pattern with treewidth 3 (every index meets three others), and no single matrix product computes it. Fine-grained complexity treats this as a genuine gap: if $`k`$-clique could be solved much faster than $`n^{\omega k/3}`$, it would contradict the $`k`$-clique hypothesis.

And there's a sharper statement about eigenvalues specifically, which is your next question.


## Prompt 2

**Zvi:** Can you prove that no algorithm using only the eigenvalues of a graph's adjacency matrix can determine the number of $`K_4`$'s? In particular, consider the cospectral $`4\times4`$ rook graph and the Shrikhande graph.

**Claude:**

Yes, and the rook graph and the Shrikhande graph are exactly the right witnesses.

**The two graphs.**
- **The $`4\times4`$ rook graph** $`R`$: vertices are the 16 cells of a $`4\times4`$ board, adjacent when in the same row or column. Equivalently, the Cayley graph of $`\mathbb{Z}_4^2`$ with connection set $`\{(\pm1,0),(2,0),(0,\pm1),(0,2)\}`$.
- **The Shrikhande graph** $`S`$: the Cayley graph of $`\mathbb{Z}_4^2`$ with connection set $`\{\pm(1,0),\pm(0,1),\pm(1,1)\}`$.

**They're cospectral.** Both are strongly regular with parameters $`(16,6,2,2)`$: 6-regular, every two adjacent vertices have 2 common neighbors, every two non-adjacent vertices have 2 common neighbors. That gives $`A^2=6I+2A+2(J-I-A)`$, which forces the spectrum
```math
\{6^{1},\ 2^{6},\ (-2)^{9}\}
```
for both. I verified this numerically, and both have 48 edges and 32 triangles.

**Their $`K_4`$ counts differ.** $`R`$ contains 8 copies of $`K_4`$ (each row and each column is a 4-clique). $`S`$ contains none: in $`S`$, the common neighbors of an adjacent pair are not adjacent to each other, so every edge lies in triangles that can't be extended. (Computed: 8 versus 0.)

**The proof.** Any algorithm whose output depends only on the eigenvalues of $`A`$ (with multiplicities) gives the same output on $`R`$ and $`S`$. Since $`\#K_4(R)=8\ne0=\#K_4(S)`$, it's wrong on at least one of them. So no function of the adjacency spectrum determines the number of $`K_4`$'s. The argument holds for any spectral algorithm, however much computation it does on the eigenvalues.

**Stronger.** Strongly regular graphs with equal parameters can't be distinguished even by the 2-dimensional Weisfeiler–Leman algorithm, so the $`K_4`$ count isn't determined by any invariant of that strength either, including all homomorphism counts from graphs of treewidth at most 2.

![Two small graphs: a star with four leaves and a square with an isolated vertex, each with the same spectrum printed below.](fig/graphs-counting-eigenvalues-p02-1.svg)

*Figure 1. The smallest cospectral pair: the star K₁,₄ and a 4-cycle plus an isolated vertex have the same adjacency eigenvalues (2, 0, 0, 0, −2), yet one has a 4-cycle and the other none. Closed walks, and hence triangle counts, are determined by the spectrum, but cycles of length 4 and more are not.*


## Prompt 3

**Zvi:** Can we extend this example to infinite families of cospectral graphs with different $`K_4`$ counts? What happens if we take tensor products of the original witness pair?

**Claude:**

Yes. Products preserve cospectrality and multiply (or add) the $`K_4`$ counts, so one witness pair generates infinite families.

**Tensor (Kronecker) product** $`G\times H`$: vertices $`(g,h)`$, adjacent iff $`g\sim g'`$ and $`h\sim h'`$. Its adjacency matrix is $`A_G\otimes A_H`$, with eigenvalues $`\lambda_i\mu_j`$. So if $`G,G'`$ are cospectral, then $`G\times H`$ and $`G'\times H`$ are cospectral for every $`H`$.

$`K_4`$ counts multiply: homomorphism counts satisfy $`\hom(F,G\times H)=\hom(F,G)\hom(F,H)`$, and for loopless graphs every homomorphism from $`K_4`$ is injective, so $`\hom(K_4,G)=24\,\#K_4(G)`$. Hence
```math
\#K_4(G\times H)=24\,\#K_4(G)\,\#K_4(H).
```
With $`H=K_4`$: $`\#K_4(R\times K_4)=24\cdot8\cdot1=192`$ and $`\#K_4(S\times K_4)=0`$. I verified both by direct enumeration. Taking $`H`$ to range over any family with at least one $`K_4`$, and iterating ($`R\times R`$ versus $`S\times S`$, etc.), gives infinitely many cospectral pairs with different $`K_4`$ counts, with arbitrarily large gaps.

**Cartesian product** $`G\,\square\,H`$: eigenvalues $`\lambda_i+\mu_j`$, so it also preserves cospectrality. Cliques of a Cartesian product lie inside a single fiber, so
```math
\#K_4(G\,\square\,H)=|V(H)|\,\#K_4(G)+|V(G)|\,\#K_4(H).
```
With $`H=K_4`$: 48 for $`R`$ and 16 for $`S`$ (verified).

**Other sources of infinite families:** Latin-square graphs from non-isomorphic Latin squares of the same order (strongly regular with equal parameters, often with different clique structures), and Godsil–McKay switching, which produces cospectral graphs systematically.


## Prompt 4

**Zvi:** I would like to generalize graph counting to three-dimensional geometric objects consisting of vertices, edges, triangular faces, and volumes. What is the appropriate algebraic representation?

**Claude:**

The natural representation is a **simplicial complex** with its **boundary matrices**:
```math
C_3\xrightarrow{\ \partial_3\ }C_2\xrightarrow{\ \partial_2\ }C_1\xrightarrow{\ \partial_1\ }C_0,
```
where $`C_k`$ has a basis indexed by the $`k`$-dimensional cells (vertices, edges, triangles, tetrahedra), and $`\partial_k`$ maps each cell to the signed sum of its faces. The key identity is $`\partial_{k}\partial_{k+1}=0`$ ("the boundary of a boundary is empty").

**The Laplacians.** For each dimension, the **Hodge Laplacian**
```math
L_k=\partial_k^T\partial_k+\partial_{k+1}\partial_{k+1}^T
```
generalizes the graph Laplacian ($`L_0=\partial_1\partial_1^T=D-A`$). Its kernel is the homology $`H_k`$ (over $`\mathbb{R}`$), and its spectrum generalizes graph spectra. The up-part $`\partial_{k+1}\partial_{k+1}^T`$ is the "adjacency" between $`k`$-cells that share a $`(k+1)`$-coface.

**What it gives you**
- Counting through traces: $`\mathrm{tr}\big((\partial_2\partial_2^T)^j\big)`$ counts closed "face-walks" between edges through triangles, the analogue of closed walks.
- A matrix-tree theorem in each dimension (the simplicial version of Kirchhoff's theorem).
- Holes of each dimension, via homology.

**Alternative: adjacency tensors.** If you only care about which triples of vertices form faces, the complex is a **3-uniform hypergraph**, represented by a symmetric third-order tensor $`T_{ijk}`$. Boundary matrices keep orientation and incidence structure (and are easy to compute with); tensors keep the symmetric "relation among triples" view but lead to harder algebra. Your next question goes in that direction.


## Prompt 5

**Zvi:** In ordinary graphs, the basic relation involves pairs of vertices and is represented by a matrix. For triangular faces, the relation involves triples of vertices. Can we represent this structure using a third-order tensor, and how should its eigenvalues be defined?

**Claude:**

Yes. Define the **adjacency tensor** of a 3-uniform hypergraph (faces as triples):
```math
T_{ijk}=\begin{cases}1,&\{i,j,k\}\text{ is a face},\\0,&\text{otherwise,}\end{cases}
```
symmetric in $`i,j,k`$ (often normalized by $`\frac12`$ so that each face contributes like an edge does in $`A`$).

**Eigenvalues: there's no single definition.** For a matrix, $`Ax=\lambda x`$. For a tensor, the natural map is $`x\mapsto Tx^2`$, with $`(Tx^2)_i=\sum_{j,k}T_{ijk}x_jx_k`$, which is quadratic, so we need to choose how to compare it with $`x`$:
- **Z-eigenvalues** (Qi; Lim, 2005): $`Tx^2=\lambda x`$ with $`\|x\|_2=1`$. These are the critical values of the cubic form $`T(x,x,x)`$ on the unit sphere.
- **H-eigenvalues** (Qi, 2005): $`Tx^2=\lambda x^{[2]}`$, where $`x^{[2]}=(x_1^2,\dots,x_n^2)`$. Both sides are homogeneous of degree 2, so this is a genuine homogeneous polynomial system.
- **Cooper–Dutle spectrum (2012):** the eigenvalues in the H-sense over $`\mathbb{C}`$, with multiplicities defined via the **resultant**: the characteristic polynomial is $`\phi(\lambda)=\mathrm{Res}\big(\lambda x^{[2]}-Tx^2\big)`$, of degree $`n\cdot2^{n-1}`$. This gives a spectrum with multiplicities, like a matrix's.

**What carries over:** a Perron–Frobenius theory for non-negative tensors (largest H-eigenvalue with a positive eigenvector), spectral bounds on chromatic number and independence number, and trace formulas that count sub-hypergraphs. **What doesn't:** there's no orthogonal diagonalization, the number of eigenvalues is exponential in $`n`$, and computing them is NP-hard in general (Hillar and Lim).


## Prompt 6

**Zvi:** Instead of the Z-eigenvalue equation $`Tx^2=\lambda x`$, why not use two independent vectors $`x`$ and $`y`$? Can this lead to a more useful spectral framework?

**Claude:**

Yes, and it leads to the **singular values of tensors** and to the slice-matrix picture, which is often more useful for counting.

**Multilinear singular values (Lim, 2005).** Instead of $`T(x,x,\cdot)=\lambda x`$, take independent vectors:
```math
T(\cdot,y,z)=\sigma x,\quad T(x,\cdot,z)=\sigma y,\quad T(x,y,\cdot)=\sigma z,\qquad\|x\|=\|y\|=\|z\|=1 .
```
These are the critical points of $`T(x,y,z)`$ on a product of spheres. The largest $`\sigma`$ is the **spectral norm** of $`T`$, and the maximizer gives the best rank-1 approximation $`\sigma\,x\otimes y\otimes z`$. For a symmetric tensor the maximum is attained with $`x=y=z`$ (Banach's theorem), so Z-eigenvalues are recovered at the top.

**Fixing one vector: matrix pencils.** For a fixed $`x`$, the matrix
```math
T_x=\sum_ix_iT_{i\cdot\cdot}
```
is an ordinary symmetric matrix. For $`x=e_i`$, $`T_{e_i}`$ is the adjacency matrix of the **link of vertex $`i`$**: the graph whose edges $`jk`$ are the pairs with $`ijk`$ a face. Now ordinary spectral theory applies to each link, and "two vectors" means studying the family $`\{T_x\}`$, whose spectra vary with $`x`$.

**Why this is useful.** Counting problems on 3-uniform hypergraphs often reduce to graph problems on links: for example, configurations of three faces around a vertex are triangles in a link graph, countable by $`\mathrm{tr}(T_{e_i}^3)`$. Also, the HOSVD (De Lathauwer, De Moor and Vandewalle) uses the matrix unfoldings of $`T`$, whose ordinary singular values are computable, as a practical substitute for tensor spectra.

**The trade-off:** the joint problem in $`(x,y,z)`$ is still NP-hard in general, so the computational benefit comes from fixing one argument and working with matrices.


## Prompt 7

**Zvi:** Let $`\#T_4`$ denote the number of tetrahedral boundaries in a 3-uniform hypergraph. Can you formulate the counting problem algebraically using the third-order adjacency tensor?

**Claude:**

Yes. A **tetrahedral boundary** is a set of 4 vertices all four of whose triples are faces. With the 0/1 adjacency tensor:
```math
\#T_4=\frac1{24}\sum_{i,j,k,l}T_{ijk}\,T_{ijl}\,T_{ikl}\,T_{jkl},
```
since each tetrahedral boundary is counted once for each of the $`4!`$ orderings of its vertices (terms with repeated indices vanish because $`T`$ is zero on non-distinct triples).

**Through link graphs.** For fixed $`i`$, $`T_{ijk}=(T_{e_i})_{jk}`$, so
```math
\#T_4=\frac1{24}\sum_i\ \sum_{j,k,l}(T_{e_i})_{jk}(T_{e_i})_{jl}(T_{e_i})_{kl}\,T_{jkl}.
```
The inner sum counts (ordered) triangles $`jkl`$ in the link of $`i`$ that are themselves faces. So
```math
\#T_4=\frac14\sum_i\#\{\text{triangles of }\mathrm{link}(i)\text{ that are faces}\}.
```
This is the 2-dimensional analogue of "a $`K_4`$ is a vertex plus a triangle in its neighborhood."

**In tensor-network language,** $`\#T_4`$ is the full contraction of four copies of $`T`$ arranged as the faces of a tetrahedron: four tensors, four indices, every index shared by three tensors. For graphs, $`\#K_3`$ is the contraction of three matrices in a cycle, every index shared by two. That difference in sharing (three versus two) is where the difficulty comes from.


## Prompt 8

**Zvi:** Consider a closed path of three triangular faces, where every pair shares an edge. How is this configuration related to a tetrahedron, and what additional condition is required to complete the fourth face?

**Claude:**

**They're three faces of a tetrahedron.** If three triangular faces pairwise share an edge, they live on exactly 4 vertices: faces $`A`$ and $`B`$ sharing an edge span 4 vertices; $`C`$ must share an edge with each, and those two edges must share a vertex (otherwise $`C`$ would need 4 vertices), so $`C`$ uses only vertices of $`A\cup B`$. Concretely, the configuration is
```math
\{i,j,k\},\ \{i,j,l\},\ \{i,k,l\},
```
three faces around a common vertex $`i`$ (the vertex opposite the missing face). It's a **cone** from $`i`$ over the triangle $`jkl`$'s boundary, an "open tetrahedron," topologically a disk.

**Completion.** The configuration becomes a closed tetrahedral boundary (a 2-sphere) iff the **fourth face $`\{j,k,l\}`$ is present**: $`T_{jkl}=1`$.

**The analogy with graphs.** In a graph, a path of two edges $`j-i-k`$ (a "wedge") closes to a triangle iff the edge $`jk`$ is present. Here, three faces around $`i`$ close to a tetrahedron iff the face $`jkl`$ is present. In both cases the missing piece is determined by the others: it's the unique simplex that completes the boundary, since $`\partial(\text{tetrahedron})=`$ the sum of its four faces, and the boundary of the sum of three faces is the boundary of the fourth.

**In link terms:** the three faces around $`i`$ form a triangle $`jkl`$ in $`\mathrm{link}(i)`$; completion asks whether that link triangle is also a face.


## Prompt 9

**Zvi:** What is the time complexity of counting closed three-triangle paths, and how does it compare with counting complete tetrahedral boundaries?

**Claude:**

**Counting open tetrahedra (three faces around a vertex)** reduces to counting triangles in the link graphs:
```math
\#\{\text{open configurations}\}=\sum_i\#K_3\big(\mathrm{link}(i)\big)=\frac16\sum_i\mathrm{tr}\big(T_{e_i}^3\big).
```
Each configuration has a unique apex (the vertex shared by all three faces), so nothing is double counted. With matrix multiplication on each $`n\times n`$ link: $`O(n\cdot n^\omega)=O(n^{\omega+1})\approx O(n^{3.37})`$.

**Counting complete tetrahedral boundaries** requires the fourth face as a weight, $`\sum_i\sum_{jkl}(T_{e_i})_{jk}(T_{e_i})_{jl}(T_{e_i})_{kl}T_{jkl}`$, which is no longer a trace. The naive algorithm is $`O(n^4)`$. And there's a strong reason to believe you can't do much better: detecting a tetrahedral boundary is the **4-hyperclique problem in 3-uniform hypergraphs**, and the **Hyperclique Hypothesis** (Lincoln, Vassilevska Williams and Williams, 2018) conjectures that it requires $`n^{4-o(1)}`$ time. Unlike graphs, where fast matrix multiplication speeds up clique detection, no algebraic speedup is known for hypercliques.

**Comparison:**

| | graphs | 3-uniform (faces) |
|---|---|---|
| "closed walk" object | triangle: $`O(n^\omega)`$ | open tetrahedron: $`O(n^{\omega+1})`$ |
| "completion" object | $`K_4`$: $`O(n^{\omega(1,2,1)})\approx n^{3.25}`$ | tetrahedral boundary: conjectured $`n^{4-o(1)}`$ |

So the gap between closure and completion is wider one dimension up, if the hypothesis holds.


## Prompt 10

**Zvi:** Can you express these complexities using the independent input-size parameters $`n_0=|V|`$, $`n_1=|E|`$, and $`n_2=|F|`$, rather than only the number of vertices?

**Claude:**

Yes, and the picture changes: with sparse inputs, both problems become cheaper, and the gap depends on which parameter you use.

Let $`n_0=|V|`$, $`n_1=|E|`$ (edges contained in at least one face), $`n_2=|F|`$ (faces).

**Open tetrahedra.** The link of $`i`$ has $`\deg_F(i)`$ edges (faces containing $`i`$), and $`\sum_i\deg_F(i)=3n_2`$.
- Combinatorial triangle listing in a graph with $`m`$ edges takes $`O(m^{3/2})`$, so the total is $`O\big(\sum_i\deg_F(i)^{3/2}\big)\le O\big(n_2^{3/2}\big)`$.
- With fast matrix multiplication (Alon–Yuster–Zwick) on each link, $`O\big(\sum_i\deg_F(i)^{2\omega/(\omega+1)}\big)=O(n_2^{1.41})`$.

**Complete tetrahedra.** List all open configurations, $`O(n_2^{3/2})`$ of them in the worst case, and check the fourth face in a hash table in $`O(1)`$ each: also $`O(n_2^{3/2})`$.

**So in terms of $`n_2`$**, both are $`O(n_2^{3/2})`$ combinatorially, and the gap shrinks to the difference between "count" (which can use matrix multiplication, $`n_2^{1.41}`$) and "check each" ($`n_2^{1.5}`$). In terms of $`n_0`$ for dense inputs ($`n_2\sim n_0^3`$), the bounds become $`n_0^{4.5}`$, which is worse than the trivial $`n_0^4`$, so the dense regime is better measured by $`n_0`$: $`n_0^{\omega+1}`$ versus (conjecturally) $`n_0^4`$.

**The role of $`n_1`$:** the number of open configurations is at most $`\sum_{e}\binom{c(e)}{2}`$ over edges, where $`c(e)`$ is the number of faces containing $`e`$ (each pair of faces through an edge, plus a third face). So inputs with small edge codegrees are cheap: $`O\big(\sum_ec(e)^2\big)\le O(n_2\cdot\max_ec(e))`$.

These are my derivations from standard triangle-counting bounds; I haven't seen them stated in this exact form, so treat the constants and exponents as upper bounds, not tight results.


## Prompt 11

**Zvi:** Is there a higher-dimensional analogue of the gap between counting $`K_3`$ and $`K_4`$? Can we formulate the difference between three-face closure and four-face completion as a general algebraic counting problem?

**Claude:**

Yes. There's a clean formulation in terms of **clique and hyperclique problems**, and the higher-dimensional gap is the Hyperclique Hypothesis.

**General problem.** In an $`\ell`$-uniform hypergraph (relations among $`\ell`$-tuples), a **$`k`$-hyperclique** is a set of $`k`$ vertices all of whose $`\ell`$-subsets are hyperedges. Algebraically, it's the contraction
```math
\sum_{v_1,\dots,v_k}\ \prod_{S\in\binom{[k]}{\ell}}T_{v_S}
```
of $`\binom k\ell`$ copies of the order-$`\ell`$ adjacency tensor.
- $`\ell=2,k=3`$: triangles (closed walks), $`n^\omega`$.
- $`\ell=2,k=4`$: $`K_4`$, about $`n^{3.25}`$.
- $`\ell=3,k=4`$: tetrahedral boundaries, conjectured $`n^{4-o(1)}`$.
- In general, for graphs ($`\ell=2`$) $`k`$-cliques take about $`n^{\omega k/3}`$; for $`\ell\ge3`$, the Hyperclique Hypothesis says $`n^{k-o(1)}`$: no speedup over brute force.

**"Closure" versus "completion."** A $`k`$-hyperclique minus one hyperedge (all but one $`\ell`$-subset present) is the "open" configuration, and completion asks for the last hyperedge. Counting open configurations reduces to $`(k-1)`$-hypercliques in link hypergraphs (dimension drops by one), which is why closure is easier: in the tetrahedral case, links are graphs, and graph problems allow matrix multiplication.

**Why matrix multiplication stops helping.** Matrix multiplication contracts indices shared by **two** tensors. In a $`k`$-hyperclique with $`\ell\ge3`$, every pair of vertices appears together in several hyperedges, so indices are shared by three or more tensors at once, and no known bilinear trick reduces the cost. Formally, the contraction cost is governed by the structure of the "contraction hypergraph," and for $`\ell\ge3`$ it has no decomposition into matrix products.

So the general algebraic counting problem is: the cost of contracting a tensor network shaped like the boundary of a simplex, and the gap between dimension 1 (graphs) and dimension 2 (faces) is the gap between the $`k`$-clique and $`k`$-hyperclique hypotheses.


## Prompt 12

**Zvi:** Can the Cooper–Dutle tensor spectrum determine the tetrahedron count? If so, what is the computational complexity of extracting this information, compared with calculating the complete tensor characteristic polynomial?

**Claude:**

**In principle, yes; in practice, it's the most expensive possible way to get it.**

**The trace formula.** Cooper and Dutle's spectrum comes with trace formulas: the $`d`$-th "trace" $`\sum_\lambda\lambda^d`$ (over all eigenvalues with multiplicity) is a weighted count of **Veblen** sub-multi-hypergraphs with $`d`$ edges, meaning those in which every vertex degree is divisible by 3 (for graphs, the analogue is Eulerian multigraphs, i.e. closed walks). This is due to Morozov and Shakirov for general tensors, with explicit combinatorial forms by Shao, Qi and Hu.

**For $`d=4`$, the only Veblen configuration is the tetrahedral boundary.** With 4 edges, the degree sum is 12, every degree must be a multiple of 3 and at most 4, so there are exactly 4 vertices of degree 3; each edge misses one vertex, and each vertex is missed exactly once, so the 4 edges are the 4 distinct triples of a 4-set. Hence (if I'm applying the formula correctly) the fourth trace of the Cooper–Dutle spectrum is a fixed positive multiple of $`\#T_4`$, and the spectrum **does** determine the tetrahedron count. Please check the normalizing constant in Shao, Qi and Hu before relying on it. Notice the contrast with graphs, where the adjacency spectrum can't determine $`\#K_4`$.

**The cost.** The characteristic polynomial has degree $`n\cdot2^{n-1}`$ and is defined through a resultant of $`n`$ homogeneous quadratics in $`n`$ variables, which is computable only for very small $`n`$. Computing tensor eigenvalues is NP-hard in general. So extracting $`\#T_4`$ from the spectrum costs exponential time, while computing $`\#T_4`$ directly costs at most $`O(n^4)`$.

**The lesson:** spectral information can be complete in a sense ("the spectrum determines the count") without being computationally useful. The determining power comes precisely from the exponential size of the hypergraph spectrum.


## Prompt 13

**Zvi:** Physics takes place in $`3+1`$ dimensions. Could the additional complexity of completing a tetrahedron, compared with a triangle, be related to the dimensionality of spacetime?

**Claude:**

It's an intriguing idea, but I don't know of any established link between this computational gap and the dimension of spacetime, and the mathematics doesn't point in a single direction. Let me separate what's solid from what's speculative.

**Solid mathematics.**
- The tetrahedron is the 3-dimensional simplex, the basic building block of 3-dimensional space, as the triangle is for 2-dimensional surfaces. Completing a tetrahedral boundary is a 2-dimensional closure problem ($`\partial\partial=0`$ one level up).
- Counting such closures is conjecturally harder than triangle closure, for the algebraic reason I described (indices shared by three tensors, no matrix-multiplication speedup).

**Physics facts that genuinely depend on dimension.**
- Stable planetary orbits and atoms exist only in 3 space dimensions (Ehrenfest, 1917).
- In 2+1 dimensions, gravity has no local degrees of freedom: no gravitational waves, and no Newtonian attraction between point masses (space is flat away from them, with conical defects).
- Sharp signal propagation (Huygens' principle) holds for waves in odd space dimensions ≥ 3.
- In 4 spacetime dimensions, the Hodge star maps 2-forms to 2-forms, making electromagnetism self-dual in a way unique to that dimension.

**The gap.** None of these facts is known to follow from the complexity of geometric closure. A computational-complexity statement is about algorithms for counting in arbitrary inputs; physical dynamics isn't obviously performing such counts. To connect them, one would need a model in which physical processes must "solve" closure problems, and in which the time to do so becomes a physical timescale. That's a hypothesis to formulate and test, not something the counting results imply.


## Prompt 14

**Zvi:** My hypothesis is that the increased computational difficulty of geometric closure could correspond to a longer physical timescale. Could a $`(3+1)`$-dimensional universe therefore exhibit greater stability than a $`(2+1)`$-dimensional universe?

**Claude:**

As a hypothesis it's coherent, but I'd be careful about the direction of the inference, and I don't think current physics supports it directly.

**What would need to be true.**
1. Physical transitions (decay, reconfiguration) correspond to completing or breaking geometric closures.
2. The rate of such transitions is limited by something like computational difficulty, so harder closures mean slower transitions.
3. Slower transitions mean greater stability.

Step 2 is the weak link: physical processes are local and parallel, and computational complexity measures worst-case sequential effort over all inputs. A system "completing a tetrahedron" doesn't search over all 4-sets; it just has local interactions.

**Where something like this is actually true: topological quantum memory.** In quantum error-correcting codes on lattices, errors create excitations that are boundaries ($`\partial`$ of something). In the 2D toric code, excitations are points, which can wander freely, so the energy barrier is constant and the memory isn't stable at finite temperature. In the 4D toric code, excitations are closed loops (boundaries of membranes), whose energy grows with their length, so errors face an energy barrier growing with system size and the memory is stable. In 3D, the best known codes (Haah's cubic code) achieve only a logarithmic barrier. Here **closure constraints ($`\partial\partial=0`$) produce energy barriers that grow with dimension**, which is close to your intuition, made precise.

**For the universe as a whole:** 2+1-dimensional gravity has no propagating degrees of freedom and no attraction between masses, so it's "stable" in a trivial sense (nothing happens), while 3+1 allows bound structures. Whether 3+1 is "more stable" depends on what you mean; for bound states like atoms and orbits, 3 space dimensions are the unique stable case, for reasons (inverse-square forces) that aren't about closure complexity.


## Prompt 15

**Zvi:** The tetrahedron closure circuit appears more symmetric than the triangle closure circuit. Can we characterize this difference mathematically using circuit depth, automorphism groups, and the symmetry of the boundary constraints?

**Claude:**

Yes, these are measurable, and they point to a clear difference.

**Automorphism groups.**
- Triangle closure: three edges $`\{ij,jk,ki\}`$, symmetry group $`S_3`$ (order 6) acting on the edges and on the vertices.
- Tetrahedral closure: four faces, symmetry group $`S_4`$ (order 24) acting on the faces and on the vertices.
Both are **self-dual** configurations: the triangle has as many vertices as edges, and the tetrahedron as many vertices as faces (each face is opposite one vertex). So in both cases the symmetry acts transitively and the "boundary constraints" are all equivalent.

**The constraint structure.** Over $`\mathbb{Z}_2`$, the boundary relation says the sum of the boundaries of all faces is zero:
- triangle: $`\partial(ij)+\partial(jk)+\partial(ki)=0`$ in $`C_0`$; each vertex appears in **2** of the 3 edges;
- tetrahedron: $`\sum\partial(\text{face})=0`$ in $`C_1`$; each edge appears in **2** of the 4 faces, and each **vertex** in 3 of the 4 faces.

**Circuit depth.** Deciding whether a given triangle or tetrahedron is closed is an AND of 3 or 4 bits: constant depth. Counting is in NC either way (a sum of $`n^3`$ or $`n^4`$ products is computable in $`O(\log n)`$ depth). So depth doesn't distinguish them; **circuit size** does: about $`n^\omega`$ versus (conjecturally) $`n^4`$. That's the algebraic difference: in the triangle's contraction network every index is shared by 2 tensors (matrix multiplication applies), in the tetrahedron's by 3 (it doesn't).

**So "more symmetric" is true** (24 versus 6), and the extra symmetry comes with more constraints per element, which is exactly what makes the tetrahedral contraction harder to factor.


## Prompt 16

**Zvi:** Perhaps the tetrahedron is not merely harder to compute but also more stable under perturbations. Can we define and compare the error-detection and error-correction properties of triangular and tetrahedral boundaries?

**Claude:**

Yes. There's a clean way to make this precise: view each closed boundary as a **codeword**.

**Triangle.** The cycle space of the triangle over $`\mathbb{Z}_2`$ (subsets of its 3 edges with zero boundary) is $`\{\varnothing,\{ij,jk,ki\}\}`$: the **repetition code of length 3**. Its minimum distance is 3: it **detects** up to 2 errors (missing or extra edges) and **corrects** 1.

**Tetrahedron.** The 2-cycle space of the tetrahedral boundary over $`\mathbb{Z}_2`$ (subsets of its 4 faces with zero boundary) is $`\{\varnothing,\text{all four faces}\}`$: the **repetition code of length 4**, with minimum distance 4. It **detects** up to 3 errors and **corrects** 1, and it detects (but can't correct) 2 errors.

**Comparison.** The tetrahedron detects more (3 versus 2) and corrects the same (1). In general, the boundary of the $`d`$-simplex gives a repetition code of length $`d+2`$.

**In the boundary-check picture:** if one face of a tetrahedron is missing, the boundary of the other three is a closed triangle that isn't filled, so the defect is detected and located (the missing face is the unique face with that boundary). With two faces missing, the defect is detected (the boundary of the remaining two is a 4-cycle of edges), but you can't tell which pair is missing among the two consistent possibilities.

**Stability under perturbations** in a physical sense depends on the energetics, as in the quantum-memory discussion: extended objects with closure constraints have defects whose energy grows with size, which is what produces barriers. Single simplices are too small for that; the effect appears for large complexes in higher dimensions.


## Prompt 17

**Zvi:** If additional geometric constraints improve stability, why should the universe have three spatial dimensions rather than four? What changes when we compare $`2+1`$, $`3+1`$, and $`4+1`$ spacetime?

**Claude:**

That's the right question to ask of the hypothesis, because "more constraints, more stability" would predict 4 or more space dimensions, and other physics strongly disfavors those.

**4+1 dimensions (4 space).**
- Gravity and electrostatics fall off as $`1/r^3`$ (force), $`1/r^2`$ (potential). Classical orbits are unstable: any perturbation sends a planet spiraling in or out (Ehrenfest).
- Quantum mechanically, the $`1/r^2`$ potential has no hydrogen-like bound states: atoms either don't bind or collapse ("fall to the center").
- On the other hand, the 4D toric code is a stable quantum memory, so "topological stability" improves.

**3+1 dimensions (3 space).**
- Stable orbits and atoms (inverse-square forces).
- Gravitational waves exist (2 polarizations), knots exist (relevant to molecular structure), and Huygens' principle holds (sharp signals).
- Topological quantum memory: only partial (logarithmic barriers, as in Haah's code).

**2+1 dimensions (2 space).**
- Gravity has no local degrees of freedom and no Newtonian attraction.
- Electrostatics is logarithmic and confining.
- Topological order exists (anyons), but quantum memories aren't stable at finite temperature.

**Summary.** Bound-state stability selects 3 space dimensions sharply; topological-memory stability increases with dimension. If closure constraints were the whole story, 4+1 would win. The standard arguments for 3+1 (Ehrenfest; Tegmark's analysis of why one time dimension and three space dimensions allow predictable, complex physics) are about the form of the force laws and the well-posedness of the equations, not about closure complexity. A complete picture would need both.


## Prompt 18

**Zvi:** Could Hodge duality explain a special role for four-dimensional spacetime? In particular, what is the significance of the Hodge star mapping 2-forms to 2-forms in four dimensions?

**Claude:**

Hodge duality does single out four dimensions, in a precise way.

**The fact.** In $`n`$ dimensions, the Hodge star maps $`k`$-forms to $`(n-k)`$-forms. The electromagnetic field strength $`F`$ is a 2-form, so $`\star F`$ is an $`(n-2)`$-form. Only for $`n=4`$ is $`\star F`$ again a 2-form:
- $`n=3`$ (2+1): $`\star F`$ is a 1-form; the magnetic field is a scalar.
- $`n=4`$ (3+1): $`\star F`$ is a 2-form: electric and magnetic fields can be exchanged.
- $`n=5`$ (4+1): $`\star F`$ is a 3-form; the dual of a point charge's field is the field of a string-like object.

**Consequences in four dimensions**
- **Electric–magnetic duality:** the vacuum Maxwell equations $`dF=0`$, $`d\star F=0`$ are symmetric under $`F\mapsto\star F`$, which underlies Dirac's monopole quantization argument and modern dualities in gauge theory.
- **Self-dual and anti-self-dual forms:** in Euclidean signature, $`\star^2=1`$ on 2-forms, so $`\Lambda^2=\Lambda^2_+\oplus\Lambda^2_-`$, matching $`\mathfrak{so}(4)=\mathfrak{su}(2)\oplus\mathfrak{su}(2)`$. Yang–Mills **instantons** are self-dual solutions ($`F=\star F`$). In Lorentzian signature, $`\star^2=-1`$, which gives the 2-forms a complex structure (the Riemann–Silberstein combination $`\mathbf E+i\mathbf B`$).
- **Conformal invariance:** the action $`\int F\wedge\star F`$ is scale-invariant only in four dimensions, so the gauge coupling is dimensionless there; this is why 4D gauge theories are renormalizable.
- **Topology:** Donaldson and Seiberg–Witten invariants, built from self-dual equations, reveal phenomena unique to dimension 4, such as exotic smooth structures on $`\mathbb{R}^4`$.

**A combinatorial echo.** In 4D Regge calculus (gravity on a simplicial complex), curvature lives on **triangles** (codimension 2), and the dual cells of triangles are 2-dimensional too: the combinatorial Hodge star maps the 2-skeleton to the dual 2-skeleton. In 3D, curvature lives on edges, whose duals are 2-dimensional. So "2-dimensional objects dual to 2-dimensional objects" is again special to four dimensions.

Whether this has anything to do with closure complexity or stability is speculative; the self-duality facts themselves are standard.


## Prompt 19

**Zvi:** How does quantum computation change this picture? Can quantum error-correcting codes, topological quantum memory, and the energy barriers associated with higher-dimensional structures help us understand the relationship between dimensionality and stability?

**Claude:**

Quantum computation changes the picture in two separate ways.

**1. Algorithms.** Quantum algorithms can speed up the counting problems somewhat, but not drastically:
- Triangle finding in the adjacency-matrix query model takes $`\tilde O(n^{5/4})`$ queries (Le Gall, 2014), versus $`\Theta(n^2)`$ classically, using quantum walks.
- Exact counting is harder to speed up than detection; quantum counting gives quadratic speedups for estimating counts, not exponential ones.
So the triangle/tetrahedron gap doesn't disappear on a quantum computer; it changes exponents.

**2. Physics of stability: topological quantum memory.** This is where dimension and stability are genuinely linked, through closure constraints:
- **2D toric code** (Kitaev): qubits on edges, checks on vertices and faces. Errors create point-like excitations (anyons) at the ends of error strings. Moving them costs no energy, so the **energy barrier is $`O(1)`$**, and the memory decays in constant time at any non-zero temperature. Bravyi and Terhal proved that no 2D local stabilizer code has a growing energy barrier.
- **3D:** Haah's cubic code has an energy barrier growing like $`\log L`$, giving a memory time polynomial in the system size (Bravyi and Haah, 2013): partial self-correction.
- **4D toric code:** qubits on faces of a 4D lattice. Excitations are **closed loops** (boundaries of error membranes, because $`\partial\partial=0`$), and a loop costs energy proportional to its length. Destroying the information requires a loop that grows to size $`\sim L`$, so the **energy barrier grows linearly** and the memory time grows exponentially with $`L`$. Alicki, Horodecki, Horodecki and Horodecki proved thermal stability in 2010, following Dennis, Kitaev, Landahl and Preskill.

**The lesson for your question.** The quantity that controls stability is the **dimension of the excitations**, which is forced by closure: point-like defects (boundaries of strings) are unconstrained, while loop-like defects (boundaries of membranes) must close, and closed loops have energy proportional to size. So "higher-dimensional closure constraints create energy barriers" is a theorem in this setting. But it favors four or more spatial dimensions for stable memory, not three.


## Prompt 20

**Zvi:** Can we formulate a mathematical model in which geometric closure constraints determine physical transition times? Separate the statements that can be proved from the conjectures, and investigate whether such a model could explain why a $`(3+1)`$-dimensional universe is stable.

**Claude:**

Here's a framework, with the statements separated by status.

**The model: closure-barrier dynamics.** Consider a cell complex $`X`$ (a lattice in $`d`$ dimensions) with degrees of freedom on $`k`$-cells and energy penalties on violated local closure constraints (like a stabilizer code Hamiltonian $`H=-\sum_{\text{checks}}S`$). A **logical transition** (a macroscopic change of state) requires creating defects, which are boundaries of error chains, and moving them across the system. Define:
- the **energy barrier** $`B(L)`$: the minimum, over all paths of local moves between two ground states, of the maximum energy along the path;
- the **transition time** at temperature $`T`$, modeled by Arrhenius' law: $`\tau(L)\sim e^{B(L)/k_BT}`$.

**Proved statements (within this model)**
1. **Closure forces extended defects.** If errors live on $`k`$-cells and checks on $`(k-1)`$-cells, defects are $`(k-1)`$-dimensional boundaries; for $`k\ge2`$, they must be closed ($`\partial\partial=0`$).
2. **2D local stabilizer codes:** $`B(L)=O(1)`$ (Bravyi–Terhal, 2009), so transition times don't grow with system size.
3. **4D toric code:** $`B(L)=\Theta(L)`$, and the memory is thermally stable (Alicki–Horodecki–Horodecki–Horodecki, 2010).
4. **3D:** codes with $`B(L)=\Theta(\log L)`$ exist (Haah's code; Bravyi–Haah, 2013). Whether any 3D local stabilizer code has $`B(L)=\Theta(L)`$ is, as far as I know, open (there are strong no-go results for some classes of 3D codes).

**Conjectures (yours, in this language)**
- **C1.** Physical transition times in our universe are governed by energy barriers created by geometric closure constraints.
- **C2.** The dimensionality of space is selected (at least partly) by the stability these barriers provide.

**What the model says about C2.** Within it, stability increases with dimension: $`O(1)`$ barriers in 2D, logarithmic in 3D, linear in 4D. So closure-barrier stability alone would favor $`d\ge4`$, not $`d=3`$. To explain 3+1, the model would have to be combined with something that penalizes higher dimensions, such as the instability of bound states under $`1/r^{d-1}`$ forces (Ehrenfest) or the loss of predictability in other signatures (Tegmark). A two-factor model, "closure barriers increase stability with $`d`$; force-law stability fails for $`d\ge4`$," would select $`d=3`$ as the largest dimension compatible with bound states, and that's a falsifiable structure: it predicts that stability mechanisms available in 3D should be the "partial" ones (logarithmic barriers), not full self-correction.

**What I'd consider honest to claim in the book.** The counting results (triangle versus tetrahedron complexity) are mathematics. The link between closure and energy barriers is proved for topological codes. The link to the dimension of spacetime is a conjecture, and the current evidence (Ehrenfest-type arguments) explains 3 space dimensions by force laws rather than by closure.
