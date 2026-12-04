# Birkhoff Polytopes

*High-Dimensional Geometry — Birkhoff Polytopes*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what a Birkhoff polytope is?

**Claude:**

The **Birkhoff polytope** $`B_n`$ is the set of $`n\times n`$ **doubly stochastic matrices**:
```math
B_n=\Big\{X\in\mathbb R^{n\times n}:\ x_{ij}\ge0,\ \ \sum_jx_{ij}=1\ \forall i,\ \ \sum_ix_{ij}=1\ \forall j\Big\}.
```

**The Birkhoff–von Neumann theorem** (König 1916; Birkhoff 1946; von Neumann 1953). The vertices of $`B_n`$ are exactly the $`n!`$ permutation matrices. So every doubly stochastic matrix is a convex combination of permutation matrices. For example,
```math
\begin{pmatrix}0.5&0.5\\0.5&0.5\end{pmatrix}=\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix}+\tfrac12\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```
*Proof idea:* the support of a doubly stochastic matrix contains a perfect matching (Hall's theorem). Subtract as much of that permutation matrix as possible, and repeat. At most $`(n-1)^2+1`$ permutations are needed (Carathéodory).

**Geometry:**
- **Dimension** $`(n-1)^2`$: there are $`n^2`$ entries and $`2n-1`$ independent equations.
- **Facets:** the $`n^2`$ inequalities $`x_{ij}\ge0`$ (for $`n\ge3`$).
- **Faces** correspond to bipartite graphs $`G\subseteq K_{n,n}`$: the face $`\{X\in B_n:\ x_{ij}=0\text{ for }ij\notin G\}`$ is the perfect matching polytope of $`G`$.
- **The graph** of $`B_n`$ has diameter 2 for $`n\ge4`$ (Balinski–Russakoff).
- **Volume** is known exactly only up to $`n=10`$ (Beck–Pixton, via Ehrhart theory). There is no closed formula.

**Why it matters:**
- The **assignment problem** $`\min\sum c_{ij}x_{ij}`$ over $`B_n`$ has an optimal vertex, a permutation. So an NP-looking combinatorial problem is a linear program, solved by the Hungarian algorithm.
- **Sinkhorn scaling** pushes any positive matrix into $`B_n`$.
- **Discrete optimal transport** with uniform marginals is optimisation over $`B_n`$.
- Majorisation (Hardy–Littlewood–Pólya) and the Schur–Horn theorem ($`x\prec y\iff x=Dy`$ for some $`D\in B_n`$) connect it to the permutohedron.

![A 3x3 matrix of fractions followed by three permutation matrices with weights 0.5, 0.3 and 0.2.](fig/geometry-birkhoff-polytopes-p01-1.svg)

*Figure 1. A doubly stochastic matrix (rows and columns sum to 1) written as a convex combination of permutation matrices, found greedily. This is the Birkhoff–von Neumann theorem: the permutation matrices are exactly the vertices of the Birkhoff polytope.*


## Prompt 2

**Zvi:** Can you give a simple example, say with two people and two tasks? Where is the theorem used in practice?

**Claude:**

**The example.** Alice and Bob share two tasks, and each of them does each task half of the time. The matrix of probabilities (rows: Alice, Bob; columns: Task 1, Task 2) is doubly stochastic, and it splits into two exact schedules:
```math
\begin{pmatrix}\frac12&\frac12\\ \frac12&\frac12\end{pmatrix}=\frac12\begin{pmatrix}1&0\\0&1\end{pmatrix}+\frac12\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```
Flip a fair coin. Heads: Alice does Task 1 and Bob does Task 2. Tails: the reverse. Each person gets each task with probability $`\frac12`$, exactly as the matrix says.

A less symmetric example with three people and three tasks:
```math
\begin{pmatrix}0.5&0.3&0.2\\0.2&0.5&0.3\\0.3&0.2&0.5\end{pmatrix}=0.5\,I+0.3\,C+0.2\,C^2,\qquad C=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}.
```
The theorem says that this is always possible: every doubly stochastic matrix is the matrix of probabilities of some lottery over permutations, and at most $`(n-1)^2+1`$ permutations are needed.

**Where it is used.**
- **Fair random assignment.** When indivisible things (school seats, dormitory rooms, courses, shifts) must be assigned and no deterministic assignment is fair, a mechanism first computes fair *probabilities*, which form a doubly stochastic matrix, and then uses the decomposition to run a lottery that realizes exactly those probabilities. Budish, Che, Kojima, and Milgrom (2013) asked which additional constraints, such as quotas for groups of schools or students, the lottery can still respect. Their answer: exactly the constraint structures that split into two hierarchies (a "bihierarchy"), and this is the largest class for which the theorem extends.
- **Network switches.** In an input-buffered crossbar switch with $`n`$ inputs and $`n`$ outputs, each time slot connects every input to at most one output, which is a permutation. Chang, Chen, and Huang (2000) proposed the Birkhoff–von Neumann switch: write the matrix of traffic rates as a doubly stochastic matrix (padding it if necessary), decompose it into permutation matrices, and use each permutation in a fraction of the time slots equal to its weight. This switch achieves 100% throughput for all admissible traffic, and the decomposition is computed once, not in every time slot.

In both applications the theorem does the same job: it turns a fractional plan into a schedule of exact, conflict-free choices.


## Prompt 3

**Zvi:** Suppose that I'd like to extend the concept of a Birkhoff polytope to a three-dimensional tensor table. Can you do that?

**Claude:**

Yes. But for a 3-dimensional table $`X=(x_{ijk})\in\mathbb R^{n\times n\times n}`$ there are **two natural generalisations**, depending on what "sums to 1" means.

**1. Axial (plane-sum) stochastic tensors.** Each 2-dimensional slice sums to 1:
```math
\sum_{j,k}x_{ijk}=1\ \forall i,\qquad\sum_{i,k}x_{ijk}=1\ \forall j,\qquad\sum_{i,j}x_{ijk}=1\ \forall k,\qquad x\ge0 .
```
Equivalently, all three 2-dimensional marginals (contract one index) are doubly stochastic.
- **Integer points:** tensors $`T_{\sigma,\tau}=\sum_ie_i\otimes e_{\sigma(i)}\otimes e_{\tau(i)}`$, one 1 in each slice in every direction. There are $`(n!)^2`$ of them.
- **Combinatorial meaning:** 3-dimensional matchings in a complete 3-partite hypergraph, as in the axial 3-index assignment problem.

**2. Planar (line-sum) stochastic tensors.** Every line, obtained by fixing two indices, sums to 1:
```math
\sum_kx_{ijk}=1\ \forall i,j,\qquad\sum_jx_{ijk}=1\ \forall i,k,\qquad\sum_ix_{ijk}=1\ \forall j,k .
```
- **Integer points:** exactly the **Latin squares** of order $`n`$, where $`x_{ijk}=1`$ means "symbol $`k`$ in cell $`(i,j)`$". There are 12 for $`n=3`$.
- Linial and Luria call these **3-dimensional permutations**, and the polytope the 3-dimensional Birkhoff polytope.

Both are natural. Axial tensors generalise "a permutation as a matching". Planar tensors generalise "a permutation matrix has exactly one 1 in every line".


## Prompt 4

**Zvi:** What is the analog of the Birkhoff–von Neumann theorem in the case of a three-dimensional tensor table?

**Claude:**

**The short answer: the Birkhoff–von Neumann theorem fails for both 3-dimensional versions.** The polytopes defined by the linear constraints have **fractional vertices**. I checked this by solving random linear programs over them:

**Axial, $`n=2`$.** The tensor with $`x_{000}=x_{011}=x_{101}=x_{110}=\frac12`$ (zero elsewhere) satisfies all plane-sum constraints, and it is a vertex. It is *not* a convex combination of permutation tensors. The four permutation tensors have disjoint supports $`\{000,111\},\{001,110\},\{010,101\},\{011,100\}`$, so any convex combination has $`x_{000}=x_{111}`$, while here $`x_{000}=\frac12\neq0=x_{111}`$. Dimensions confirm it: the relaxation has dimension 4, while the 4 integer points span only a tetrahedron, of dimension 3.

**Axial, $`n=3`$.** Both the relaxation and the convex hull of the 36 permutation tensors have dimension $`20`$ $`(=n^3-3n+2)`$. But the relaxation still has fractional vertices with entries $`\frac12`$: in random LPs, about a quarter of the optima were fractional.

**Planar, $`n=3`$.** The relaxation and the convex hull of the 12 Latin squares both have dimension $`8=(n-1)^3`$. The relaxation has fractional vertices too, for example with many entries equal to $`\frac12`$. (For $`n=2`$ the planar polytope is a segment between the two Latin squares, so it is integral.)

**Why it must fail: complexity.** Optimising a linear function over permutation tensors is the **3-dimensional assignment problem**, which is NP-hard (3-dimensional matching is one of Karp's original NP-complete problems). If a polynomial-size linear system described the convex hull, as $`x\ge0`$ plus line sums does for $`B_n`$, we could solve it by LP in polynomial time. Moreover, Karp and Papadimitriou (1982) showed that unless NP = coNP, the facets of such polytopes don't even have a short certificate-style description.

**What survives:**
- The **integer points** of the relaxations are exactly the permutation tensors (respectively, the Latin squares).
- The permutation tensors are vertices of the convex hull (every 0/1 point is).
- There are facet classes known for the axial 3-index assignment polytope (Balas & Saltzman 1989), and decomposition theorems for special stochastic arrays (Jurkat & Ryser 1968). But no complete description is expected.


## Prompt 5

**Zvi:** Can you give me an explicit fractional vertex for $`n=3`$ in the line-sum version, small enough to check by hand?

**Claude:**

Yes. First a warning, because the most natural guess is wrong.

**A tempting example that fails.** Take the three layers below (layer $`k`$ holds the entries $`x_{ijk}`$):
```math
\begin{pmatrix}\frac12&\frac12&0\\ \frac12&0&\frac12\\ 0&\frac12&\frac12\end{pmatrix},\qquad
\begin{pmatrix}\frac12&0&\frac12\\ 0&\frac12&\frac12\\ \frac12&\frac12&0\end{pmatrix},\qquad
\begin{pmatrix}0&\frac12&\frac12\\ \frac12&\frac12&0\\ \frac12&0&\frac12\end{pmatrix}.
```
Every line sums to 1 and every entry is $`0`$ or $`\frac12`$, but this is **not** a vertex. If we read layer $`k`$ as "symbol $`k`$", it is the average of the two Latin squares
```math
\begin{pmatrix}1&3&2\\3&2&1\\2&1&3\end{pmatrix}\qquad\text{and}\qquad\begin{pmatrix}2&1&3\\1&3&2\\3&2&1\end{pmatrix}.
```

**A true fractional vertex.**
```math
A_1=\begin{pmatrix}1&0&0\\0&\frac12&\frac12\\0&\frac12&\frac12\end{pmatrix},\qquad
A_2=\begin{pmatrix}0&\frac12&\frac12\\ \frac12&0&\frac12\\ \frac12&\frac12&0\end{pmatrix},\qquad
A_3=\begin{pmatrix}0&\frac12&\frac12\\ \frac12&\frac12&0\\ \frac12&0&\frac12\end{pmatrix}.
```
Here is how to check it by hand.

1. **Line sums.** Every row and every column of every layer sums to 1. So does every vertical line: in cell $`(1,1)`$ the three layers give $`1+0+0`$, and in every other cell they give $`\frac12`$, $`\frac12`$, and $`0`$ in some order.
2. **No Latin square fits inside it.** A Latin square that appears in a convex combination can use only the cells where the table is positive. Since $`x_{111}=1`$, it must put symbol 1 in cell $`(1,1)`$, and then symbol 1 occupies either the cells $`(2,2),(3,3)`$ or the cells $`(2,3),(3,2)`$. In the first case, cell $`(2,3)`$ can hold only symbol 2 (layer 3 is zero there), so cell $`(2,1)`$ holds symbol 3; in the same way, cell $`(3,2)`$ holds 2 and cell $`(3,1)`$ holds 3, and column 1 contains symbol 3 twice. The second case fails in the same way, with symbol 2 twice in column 1. So no Latin square lies inside the support, and the table is not a convex combination of Latin squares at all.
3. **It is a vertex.** Every line contains either the single entry 1 or exactly two entries $`\frac12`$. Join two half-cells when they lie on a common line. If $`Y`$ is any table in the polytope that vanishes wherever $`A`$ does, then $`y_{111}=1`$, and for two joined cells $`y+y'=1`$. The 16 half-cells form a connected graph that contains an odd cycle (I checked this by computer), and going around an odd cycle forces $`y=\frac12`$; connectivity spreads this to every cell. So $`A`$ is the only point of the polytope with this support, which makes it a vertex. Equivalently, the 27 line equations restricted to the 17 cells of the support have rank 17.

The tempting example fails exactly at step 3: its graph is bipartite, and the two color classes are the two Latin squares. Linial and Luria (2014) give a vertex of the same kind, with entries $`0`$, $`\frac12`$, and $`1`$, and prove that it is a vertex by the same argument: its graph is connected and not bipartite. In a 2026 paper, Linial, Luria, and Trakhtman turn this argument into an exact criterion: an array whose entries are all $`0`$ or $`\frac12`$ is a vertex if and only if no connected component of its graph is bipartite. They also show that every vertex is determined by its support, which is the uniqueness used in step 3.


## Prompt 6

**Zvi:** No, I'd like to talk about the permutation table $`\mathbb{R}^n\otimes \mathbb{R}^n\otimes \mathbb{R}^n`$.

**Claude:**

Good, so we fix the setting: **permutation tensors** in $`\mathbb R^n\otimes\mathbb R^n\otimes\mathbb R^n`$,
```math
T_{\sigma,\tau}=\sum_{i=1}^ne_i\otimes e_{\sigma(i)}\otimes e_{\tau(i)},\qquad\sigma,\tau\in S_n .
```
In tensor language:
- contracting the third factor with $`\mathbf 1`$ gives the matrix $`P_\sigma\in\mathbb R^n\otimes\mathbb R^n`$; contracting the second gives $`P_\tau`$; contracting the first gives $`P_{\tau\sigma^{-1}}`$;
- so $`T_{\sigma,\tau}`$ is a 0/1 tensor with exactly $`n`$ ones, all **three of whose 2-index marginals are permutation matrices**;
- equivalently, it is the image of the "diagonal" tensor $`\sum_ie_i\otimes e_i\otimes e_i`$ under $`\mathrm{id}\otimes P_\sigma\otimes P_\tau`$.

**Its polytope, and the tensor Birkhoff question.** Define the tensor permutation polytope
```math
\mathcal T_n=\mathrm{conv}\{T_{\sigma,\tau}:\sigma,\tau\in S_n\}\subset\mathbb R^n\otimes\mathbb R^n\otimes\mathbb R^n .
```
The natural "tensor Birkhoff–von Neumann statement" would be:
```math
\mathcal T_n\overset{?}{=}\{X\ge0:\ \text{all three 2-index marginals of }X\text{ are doubly stochastic}\}.
```
The right-hand side is exactly the axial relaxation from before, because "marginals doubly stochastic" is the same as "plane sums equal 1". And the statement is **false already for $`n=2`$**: the half-integral tensor from my previous answer has all marginals equal to $`\frac12J`$ (doubly stochastic) but is not in $`\mathcal T_2`$.

**The precise relationship:**
- **Projection:** the marginal map $`X\mapsto(X_{\cdot\cdot+},X_{\cdot+\cdot})`$ maps $`\mathcal T_n`$ *onto* $`B_n\times B_n`$, since $`T_{\sigma,\tau}\mapsto(P_\sigma,P_\tau)`$. But it is far from injective: $`\dim\mathcal T_3=20`$, while $`\dim(B_3\times B_3)=8`$.
- **Lifting fails:** a pair of doubly stochastic matrices has many lifts to tensors with those marginals, and not all lifts lie in $`\mathcal T_n`$.

So in the tensor setting, "doubly stochastic marginals" is the natural relaxation, $`\mathcal T_n`$ is the integer hull, and the gap between them is the 3-dimensional matching problem.


## Prompt 7

**Zvi:** Can you generalize the Birkhoff–von Neumann theorem to general permutation tensors?

**Claude:**

For order-$`k`$ tensors in $`(\mathbb R^n)^{\otimes k}`$, here is what generalises, and what doesn't.

**Definitions:**
- **Axial permutation tensors:** $`T_{\sigma_2,\dots,\sigma_k}=\sum_ie_i\otimes e_{\sigma_2(i)}\otimes\dots\otimes e_{\sigma_k(i)}`$. There are $`(n!)^{k-1}`$ of them: $`k`$-dimensional matchings.
- **Planar ("$`k`$-dimensional permutations", Linial–Luria):** 0/1 arrays with exactly one 1 on every line. For $`k=2`$ these are permutation matrices; for $`k=3`$, Latin squares; for higher $`k`$, Latin hypercubes.

**What generalises (the true theorems):**
1. **Vertices of the convex hull.** $`\mathrm{conv}(\text{permutation tensors})`$ has exactly the permutation tensors as vertices. This holds because they are 0/1 points (proof in my next answer).
2. **Integer points of the relaxation.** The only integer points of the stochastic relaxation are the permutation tensors.
3. **Projection.** The axial polytope projects onto the product of Birkhoff polytopes $`B_n^{\,k-1}`$, via the pairwise marginals with the first index.
4. **A transport formulation.** The relaxation is the **multi-marginal optimal transport** polytope with uniform marginals. Optimisation over it is an LP. Its integrality gap is the price of moving from two marginals to $`k`$ (Pass 2015).

**What does not generalise:**
1. **Integrality.** For $`k\ge3`$ the stochastic relaxation has fractional vertices (my explicit examples for $`k=3`$). Linial and Luria showed that the $`k`$-dimensional Birkhoff polytope has *many* non-integral vertices: far more than integral ones as $`n`$ grows.
2. **A short facet description.** $`k`$-dimensional matching is NP-hard for $`k\ge3`$. So, by Karp–Papadimitriou, unless NP = coNP there is no NP-style characterisation of the facets.
3. **Decomposition algorithms.** In $`B_n`$, greedy peeling of permutations always works (Hall's theorem). For $`k\ge3`$, Hall's condition for hypergraph matchings is not sufficient, so peeling can get stuck at a fractional point.

**The precise generalisation:**
```math
\mathrm{conv}\{\text{permutation tensors}\}\ \subsetneq\ \{X\ge0:\text{all marginal sums}=1\}\qquad(k\ge3),
```
with equality for $`k=2`$ only. That is the Birkhoff–von Neumann theorem plus its exact failure.


## Prompt 8

**Zvi:** What happens in four dimensions and higher? Do the fractional vertices get worse, and does the problem become harder?

**Claude:**

Yes on both counts.

**Many more fractional vertices.** In three dimensions, Linial and Luria (2014) proved that the polytope of $`n\times n\times n`$ arrays whose lines sum to 1 has at least $`L_n^{3/2-o(1)}`$ vertices, where $`L_n`$ is the number of Latin squares of order $`n`$. So the Latin squares, the integral vertices, are a vanishingly small fraction of all vertices. Linial, Luria, and Trakhtman (2026) raised the lower bound to $`n^{(2-o(1))n^2}`$, using arrays of $`0`$s and $`\frac12`$s built layer by layer, and proved an upper bound of $`n^{(3+o(1))n^2}`$. Since $`L_n=n^{(1-o(1))n^2}`$, there are at least about $`L_n^2`$ vertices. The exact number is open.

**Larger denominators.** For $`n=3`$ in three dimensions, the fractional vertices I found by random linear programs all have entries $`0`$, $`\frac12`$, and $`1`$. In four dimensions the picture changes. Taranenko (2025) found all the vertices of the polytope of $`3\times3\times3\times3`$ arrays whose lines sum to 1: there are 21 classes up to symmetry, and their entries have denominators 2, 3, 4, 5, and 6, such as $`\frac13`$, $`\frac25`$, and $`\frac16`$. For $`4\times4\times4`$ arrays she found 533 classes of vertices. In three dimensions, Linial, Luria, and Trakhtman report that in their linear-programming experiments the nonzero entries of vertices become more varied as $`n`$ grows.

**How small can the entries get?** I could not find a theorem saying that the smallest entry of a vertex tends to zero as the dimension grows. Taranenko's infinite family of vertices of order 3, one in every dimension $`d\ge4`$, has only the entries $`0`$, $`\frac13`$, $`\frac23`$, and $`1`$. What linear algebra does guarantee is a bound: a vertex is the unique solution of a square system of line equations with 0/1 coefficients, so by Cramer's rule its entries are ratios of determinants of 0/1 matrices. The denominators are therefore bounded, but the bound grows very fast with the size of the array.

**Harder problems.** Finding the best $`d`$-dimensional matching is NP-hard for every $`d\ge3`$, and it also becomes harder to *approximate* as $`d`$ grows: Hazan, Safra, and Schwartz (2006) proved that, unless P = NP, no polynomial-time algorithm approximates it within a factor of order $`d/\ln d`$.

| Dimension | Integral vertices | Fractional vertices | Theorem holds? | Optimization |
|---|---|---|---|---|
| 2 | permutation matrices | none | yes | polynomial (assignment problem) |
| 3 | Latin squares, 3-dimensional matchings | many; entries $`\frac12`$ for $`n=3`$ | no | NP-hard |
| 4 | Latin cubes, 4-dimensional matchings | denominators up to 6 for $`n=3`$ | no | NP-hard, harder to approximate |
| $`d`$ | $`d`$-dimensional permutations | far more than integral ones (proved for $`d=3`$) | no | no approximation within order $`d/\ln d`$ |


## Prompt 9

**Zvi:** Which additional assumptions would restore the theorem in three or more dimensions?

**Claude:**

There are several ways, and one popular suggestion that does not work.

**1. Plane sums instead of line sums: no.** For an $`n\times n\times n`$ array, the line sums already imply that every plane sums to $`n`$. So requiring the plane sums (normalized to 1) is a *weaker* condition, not a stronger one. It gives the axial polytope, whose integer points are the three-dimensional matchings, and that polytope has a fractional vertex already for $`n=2`$ (my earlier example). More generally, unless P = NP, no list of linear constraints that can be computed efficiently will do the job: optimizing over Latin squares is NP-hard (Frieze 1983), and so is optimizing over three-dimensional matchings (Karp 1972), while optimizing over a polytope with an efficient linear description is a linear program.

**2. Structured tensors: yes.** If a tensor is built from doubly stochastic matrices, the two-dimensional theorem does the work. For the axial version, take doubly stochastic matrices $`A`$ and $`B`$ and set
```math
x_{ijk}=a_{ij}\,b_{ik}.
```
Every plane sums to 1. Writing $`A=\sum_s\alpha_sP_{\sigma_s}`$ and $`B=\sum_t\beta_tP_{\tau_t}`$ gives
```math
X=\sum_{s,t}\alpha_s\beta_t\,T_{\sigma_s,\tau_t},
```
an explicit convex combination of the permutation tensors $`T_{\sigma,\tau}=\sum_ie_i\otimes e_{\sigma(i)}\otimes e_{\tau(i)}`$. (I checked this numerically for random $`A`$ and $`B`$.) The same works in $`d`$ dimensions for $`x_{ij_2\cdots j_d}=a^{(2)}_{ij_2}\cdots a^{(d)}_{ij_d}`$.

The Kronecker product is a related case, with one caution. $`A\otimes B`$ is an $`n^2\times n^2`$ doubly stochastic matrix, and it decomposes into the Kronecker products $`P_\sigma\otimes P_\tau`$, which are $`n^2\times n^2`$ permutation matrices. But read as a four-index array $`a_{ij}b_{kl}`$, it is not line-stochastic: summing over $`l`$ gives $`a_{ij}`$, not 1. So this product structure restores the theorem for matrices of size $`n^2`$, not for four-dimensional permutations.

**3. Scaling: it reaches the polytope, but it does not decompose.** Sinkhorn's iteration extends to tensors: alternately rescale the slices of a positive tensor until all the required sums equal 1. Bürgisser and coauthors (2018) study the more general scaling of tensors under group actions and give efficient algorithms. But scaling produces a stochastic tensor; it does not write it as a combination of permutation tensors, so it does not restore the theorem.

**4. Approximation: yes, with a factor that grows with the dimension.** You may see a claim that every multi-stochastic tensor can be approximated by permutation tensors, with an error bound from a "Barvinok–Samorodnitsky theorem". I could not find such a theorem: Barvinok and Samorodnitsky's work on hypergraphs is about computing the number of perfect matchings, a permanent of a tensor, not about decompositions. The true approximate result concerns matchings that need not be perfect. For $`d`$-dimensional matching, the natural linear program loses at most a factor $`d-1`$: for every choice of nonnegative weights, the best matching achieves at least $`1/(d-1)`$ of the fractional optimum. Equivalently, if $`x`$ is any fractional matching, then $`x/(d-1)`$ lies below a convex combination of matchings. Chan and Lau (2012) gave an algorithmic proof of this bound, which is due to Füredi, Kahn, and Seymour, and showed that it is tight. For $`d=2`$ the factor is 1, which is the Birkhoff–von Neumann theorem again.

**Summary.** The theorem can be restored by structure (product tensors), by passing to convex hulls (the statement in my next answer), or approximately (a factor of $`d-1`$). It cannot be restored by a short list of extra linear constraints, unless P = NP.


## Prompt 10

**Zvi:** Are the extreme points of the tensor permutohedron exactly the tensor permutation matrix?

**Claude:**

It depends on how you define the tensor permutohedron, and the two definitions give different answers.

**Definition A: the convex hull, $`\mathcal T_n=\mathrm{conv}\{T_{\sigma,\tau}\}`$. Then yes:** its extreme points are exactly the permutation tensors.
- *Every extreme point is a permutation tensor:* the extreme points of $`\mathrm{conv}(S)`$ always lie in $`S`$, for any finite $`S`$.
- *Every permutation tensor is an extreme point:* each $`T_{\sigma,\tau}`$ is a 0/1 point, and 0/1 points are extreme points of the unit cube $`[0,1]^{n^3}`$. An extreme point of a convex set that lies in a smaller convex subset is extreme there too, and $`\mathcal T_n\subseteq[0,1]^{n^3}`$.

This holds for *any* family of 0/1 tensors, which is why it's easy. All the depth is in the inequality description.

**Definition B: the linear relaxation (nonnegativity plus plane sums equal to 1). Then no:** it has additional fractional extreme points for every $`n\ge2`$ (axial case) and $`n\ge3`$ (planar case), as in the examples.

So the honest statement is: *the extreme points of $`\mathrm{conv}\{T_{\sigma,\tau}\}`$ are exactly the permutation tensors, but this convex hull is not the set cut out by the natural stochastic constraints*. For matrices both definitions coincide. That coincidence is precisely the content of the Birkhoff–von Neumann theorem.


## Prompt 11

**Zvi:** Can you write a Lean 4 proof of the theorem on the vertices of the tensor permutation polytope?

**Claude:**

Here is a Lean 4 / Mathlib formalisation of the theorem for Definition A: **the extreme points of $`\mathrm{conv}\{T_{\sigma,\tau}\}`$ are exactly the permutation tensors**. The proof follows the argument above: 0/1 points are extreme in the cube, and the convex hull sits inside the cube.

*Caveat:* I wrote this carefully against Mathlib's convexity API, but I could not compile it in this environment. Mathlib lemma names change over time, and `nlinarith` steps sometimes need small hints. Treat it as a close draft, not as checked code.

```lean
import Mathlib

open Set

/-- The unit cube `[0,1]^ι` in the function space `ι → ℝ`. -/
def cube (ι : Type*) : Set (ι → ℝ) := {x | ∀ i, 0 ≤ x i ∧ x i ≤ 1}

lemma convex_cube (ι : Type*) : Convex ℝ (cube ι) := by
  intro x hx y hy a b ha hb hab i
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  obtain ⟨hx0, hx1⟩ := hx i
  obtain ⟨hy0, hy1⟩ := hy i
  constructor
  · nlinarith [mul_nonneg ha hx0, mul_nonneg hb hy0]
  · nlinarith [mul_le_mul_of_nonneg_left hx1 ha, mul_le_mul_of_nonneg_left hy1 hb]

/-- A 0/1 point is an extreme point of the cube. -/
lemma mem_extremePoints_cube {ι : Type*} {x : ι → ℝ} (hx : ∀ i, x i = 0 ∨ x i = 1) :
    x ∈ (cube ι).extremePoints ℝ := by
  rw [mem_extremePoints]
  refine ⟨fun i => by rcases hx i with h | h <;> simp [h], ?_⟩
  intro x₁ hx₁ x₂ hx₂ hseg
  obtain ⟨a, b, ha, hb, hab, hxe⟩ := hseg
  -- coordinatewise: a * x₁ i + b * x₂ i = x i with a, b > 0
  have key : ∀ i, x₁ i = x i ∧ x₂ i = x i := by
    intro i
    have e : a * x₁ i + b * x₂ i = x i := by
      have := congrFun hxe i
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using this
    obtain ⟨h10, h11⟩ := hx₁ i
    obtain ⟨h20, h21⟩ := hx₂ i
    rcases hx i with h | h
    · rw [h] at e ⊢
      constructor
      · nlinarith [mul_nonneg hb.le h20, mul_pos ha hb]
      · nlinarith [mul_nonneg ha.le h10, mul_pos ha hb]
    · rw [h] at e ⊢
      constructor
      · nlinarith [mul_nonneg hb.le (sub_nonneg.mpr h21), mul_pos ha hb]
      · nlinarith [mul_nonneg ha.le (sub_nonneg.mpr h11), mul_pos ha hb]
  exact ⟨funext fun i => (key i).1, funext fun i => (key i).2⟩

/-- The axial permutation tensor `Σ_i e_i ⊗ e_{σ i} ⊗ e_{τ i}`. -/
def permTensor {n : ℕ} (σ τ : Equiv.Perm (Fin n)) : Fin n × Fin n × Fin n → ℝ :=
  fun p => if p.2.1 = σ p.1 ∧ p.2.2 = τ p.1 then 1 else 0

/-- The set of all permutation tensors. -/
def permTensors (n : ℕ) : Set (Fin n × Fin n × Fin n → ℝ) :=
  range fun st : Equiv.Perm (Fin n) × Equiv.Perm (Fin n) => permTensor st.1 st.2

lemma permTensor_zero_one {n : ℕ} (σ τ : Equiv.Perm (Fin n)) (p : Fin n × Fin n × Fin n) :
    permTensor σ τ p = 0 ∨ permTensor σ τ p = 1 := by
  unfold permTensor; split_ifs <;> simp

/-- **Theorem.** The extreme points of the tensor permutation polytope are exactly
the permutation tensors. -/
theorem extremePoints_tensorPolytope (n : ℕ) :
    (convexHull ℝ (permTensors n)).extremePoints ℝ = permTensors n := by
  apply Subset.antisymm extremePoints_convexHull_subset
  rintro _ ⟨⟨σ, τ⟩, rfl⟩
  -- the convex hull lies in the cube
  have hsub : convexHull ℝ (permTensors n) ⊆ cube _ := by
    refine convexHull_min ?_ (convex_cube _)
    rintro _ ⟨⟨σ', τ'⟩, rfl⟩ p
    rcases permTensor_zero_one σ' τ' p with h | h <;> simp [h]
  -- extreme in the cube and contained in the hull ⇒ extreme in the hull
  exact inter_extremePoints_subset_extremePoints_of_subset hsub
    ⟨subset_convexHull ℝ _ ⟨⟨σ, τ⟩, rfl⟩,
     mem_extremePoints_cube (permTensor_zero_one σ τ)⟩
```

**What the proof uses from Mathlib:**
- `extremePoints_convexHull_subset`: extreme points of $`\mathrm{conv}\,A`$ lie in $`A`$;
- `inter_extremePoints_subset_extremePoints_of_subset`: if $`B\subseteq A`$, then $`B\cap\mathrm{ext}(A)\subseteq\mathrm{ext}(B)`$;
- `convexHull_min` and `subset_convexHull`.

**Note:** the theorem formalises Definition A. The interesting *negative* statement, that the stochastic relaxation has other vertices, would be formalised by exhibiting the explicit half-integral tensor for $`n=2`$ and checking linear algebra. That is straightforward but tedious, and I'd treat it as a separate lemma.


## Prompt 12

**Zvi:** I think the key to characterizing the tensor polytope using simple linear constraints is the following property: Any supporting hyperplane that intersects the tensor polytope defines an intersection that is itself a tensor polytope.

**Claude:**

This is a good property to examine, because it's exactly where matrices and tensors part ways. Let me separate what is automatically true from what would be needed.

**What is automatically true.** For *any* polytope $`\mathrm{conv}(S)`$ with $`S`$ finite, every face is $`\mathrm{conv}(S\cap H)`$ for its supporting hyperplane $`H`$. So every face of $`\mathcal T_n`$ is the convex hull of *some subset* of permutation tensors. In that weak sense, "faces are tensor polytopes" always holds.

**The strong version, which is what makes Birkhoff work.** In $`B_n`$, every face is the convex hull of *all* permutation matrices supported in a pattern: $`F_G=\mathrm{conv}\{P_\sigma:\mathrm{supp}\,P_\sigma\subseteq G\}`$ for a bipartite graph $`G`$. That's why $`x\ge0`$ plus line sums suffices. You can show:

> **Claim.** Every face of $`\mathrm{conv}(S)`$ is "pattern-defined" (of the form $`\mathrm{conv}\{T\in S:\mathrm{supp}\,T\subseteq Z\}`$) **if and only if** $`\mathrm{conv}(S)=\{x\ge0\}\cap\mathrm{aff}(S)`$, i.e., the nonnegativity inequalities alone describe it.

*Proof sketch.* A pattern-defined face is the intersection of the facets $`x_e\ge0`$, $`e\notin Z`$. If every facet is pattern-defined, every facet is a nonnegativity facet. Conversely, faces of a polytope cut out by $`x\ge0`$ are intersections of such facets.

**For tensors the strong version fails.** For $`n=3`$ (axial), $`\mathcal T_3`$ and its relaxation have the same affine hull (both 20-dimensional), but the relaxation has fractional vertices. So $`\mathcal T_3\neq\{x\ge0\}\cap\mathrm{aff}`$. By the claim, $`\mathcal T_3`$ has facets, and hence faces, that are **not** pattern-defined. They are the Balas–Saltzman-type facets, such as clique inequalities, which involve sums of entries rather than single entries.

So your property is the right one, and it is exactly equivalent to the polytope being described by simple linear constraints. But it holds for matrices and fails for tensors with $`n\ge3`$. That is the geometric form of "3-dimensional matching is hard".


## Prompt 13

**Zvi:** Since the permutohedron has a nice combinatorial description of all its faces, the tensor permutohedron enjoys a similar description, where the faces are the relevant tensor products that generate them.

**Claude:**

Partly. There is a family of faces with exactly the tensor-product structure you describe, but it doesn't exhaust all faces, and it can't, for complexity reasons.

**The faces that do come from tensor products.** Take two faces of the Birkhoff polytope, $`F_{G_1}`$ and $`F_{G_2}`$ (bipartite graphs $`G_1,G_2`$ on rows × columns). Define the 3-dimensional pattern
```math
Z=\{(i,j,k):\ (i,j)\in G_1,\ (i,k)\in G_2\}.
```
Then
```math
\mathrm{conv}\{T_{\sigma,\tau}:\ \sigma\in\mathrm{PM}(G_1),\ \tau\in\mathrm{PM}(G_2)\}
```
is a face of $`\mathcal T_n`$ (pattern-defined by $`Z`$), where $`\mathrm{PM}(G)`$ denotes the perfect matchings of $`G`$. Equivalently, it is the preimage of the face $`F_{G_1}\times F_{G_2}`$ of $`B_n\times B_n`$ under the marginal projection, and preimages of faces under linear projections are faces. So every pair of Birkhoff faces ("tensor product of faces") gives a face of $`\mathcal T_n`$. This mirrors the permutohedron, whose faces are products of smaller permutohedra (ordered set partitions).

**Why this can't be all.**
1. **Dimension count.** $`\dim\mathcal T_3=20`$, but $`\dim(B_3\times B_3)=8`$. The projection forgets 12 dimensions, and faces in those directions (fixing *how* the two matchings are correlated) are not products.
2. **Non-product facets exist.** By the previous argument, $`\mathcal T_3`$ has facets that are not pattern-defined, while all product faces are pattern-defined.
3. **Complexity.** A complete combinatorial description of the faces, efficient enough to check membership, would give a certificate of non-membership for 3-dimensional matching. Karp and Papadimitriou rule that out unless NP = coNP.

**A precise version of your idea that is true:** the face lattice of $`\mathcal T_n`$ *contains* a copy of the face lattice of $`B_n\times B_n`$ (via preimages), and each such face is a "tensor product" of matching polytopes. The full face lattice is strictly richer. The extra faces encode the 3-way interactions that make 3-dimensional matching hard.


## Prompt 14

**Zvi:** Can you investigate the connection between the tensor permutohedron and Coxeter groups?

**Claude:**

There is a clean connection, and it explains why the permutohedron is easy while the tensor polytope is hard.

**1. The permutohedron is a Coxeter polytope.** $`\Pi_n=\mathrm{conv}(S_n\cdot p)`$, where $`S_n=A_{n-1}`$ acts on $`\mathbb R^n`$ by its **reflection representation**. Every reflection group $`W`$ has its $`W`$-permutohedron $`\mathrm{conv}(W\cdot p)`$. Its faces are described by cosets of parabolic subgroups, and its optimisation is a greedy algorithm. This is why the permutohedron has a beautiful face description.

**2. The Birkhoff polytope is an orbit polytope, but not of a reflection representation.** $`B_n=\mathrm{conv}\{(\sigma,\tau)\cdot I\}`$ for $`S_n\times S_n`$ acting on $`\mathbb R^n\otimes\mathbb R^n`$ by $`X\mapsto P_\sigma XP_\tau^{T}`$. This tensor-product representation is **not** generated by reflections. $`B_n`$ is nevertheless nice, because of bipartite matching (total unimodularity), not because of Coxeter theory.

**3. The tensor polytope is an orbit polytope of $`S_n^3`$.** $`\mathcal T_n=\mathrm{conv}\{(\mathrm{id},\sigma,\tau)\cdot D\}`$, where $`D=\sum_ie_i\otimes e_i\otimes e_i`$ and $`S_n^3`$ acts on $`(\mathbb R^n)^{\otimes3}`$. This is again a non-reflection representation, now with no matching structure to rescue it.

So: **reflection representation gives a Coxeter permutohedron (easy); tensor representations give permutation polytopes (Guralnick–Perkinson; Baumeister et al.), which are easy only with extra structure.**

**4. The Coxeter generalisation of Birkhoff itself.** Take the convex hull of a Weyl group $`W`$ in its reflection representation, as matrices. For $`W=B_n`$ (signed permutation matrices), the analogue of Birkhoff–von Neumann holds:
```math
\mathrm{conv}\{\text{signed permutation matrices}\}=\{X:\ |X|\ \text{is doubly substochastic}\},
```
where $`|X|`$ is the entrywise absolute value. So "Coxeter Birkhoff theorems" exist for the classical groups, at the matrix level.

**5. The deepest link: Schur–Horn, Kostant, and the tensor version.**
- **Schur–Horn:** the diagonals of Hermitian matrices with spectrum $`\lambda`$ fill the permutohedron $`\Pi(\lambda)`$. Doubly stochastic matrices are the bridge: $`\mathrm{diag}(U\Lambda U^*)=B\lambda`$, where $`B=(|u_{ij}|^2)\in B_n`$.
- **Kostant's convexity theorem** generalises this to all compact Lie groups. Projections of coadjoint orbits are $`W`$-permutohedra, for $`W`$ the Weyl group (a Coxeter group).
- **Tensors: moment polytopes and the quantum marginal problem.** For a tensor in $`\mathbb C^n\otimes\mathbb C^n\otimes\mathbb C^n`$, the possible triples of spectra of its three one-body marginals form a convex polytope, the **moment polytope** (Kirwan's convexity theorem; Klyachko's solution of the quantum marginal problem). It is the true "tensor analogue" of Schur–Horn. Its facets are governed by Weyl groups $`S_n^3`$ and Schubert calculus. **Tensor scaling** (Bürgisser, Franks, Garg, Oliveira, Walter & Wigderson 2018) is the tensor analogue of Sinkhorn scaling into $`B_n`$.

**Summary.** Coxeter groups explain the permutohedron (reflection representation) and the Schur–Horn/Kostant picture. The tensor permutation polytope lives in a non-reflection representation, which is why it lacks a Coxeter-style face description. The correct "Coxeter-flavoured" tensor object is the moment polytope of the quantum marginal problem, where convexity is restored by moving from permutations to unitary orbits.
