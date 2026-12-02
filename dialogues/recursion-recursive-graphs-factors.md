# Recursive Graphs and Factors

*Recursion and Induction — Recursive Graphs and Factors*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Do you know what a recursive graph is?

**Claude:**

The term "recursive graph" is used in two different senses, so let me give both.

**1. In computability theory:** a recursive (or computable) graph is a graph on the vertex set $`\mathbb{N}`$ whose edge relation is decidable: there's an algorithm that, given $`u`$ and $`v`$, decides whether $`\{u,v\}`$ is an edge. Questions about such graphs mix graph theory with computability. For example, a recursive graph that's $`k`$-colorable need not have a *computable* $`k`$-coloring, a phenomenon studied by Bean and others in the 1970s.

**2. Informally, in combinatorics and physics:** a graph defined by a recursive construction, where $`G_{n+1}`$ is built from copies of $`G_n`$ glued according to a fixed rule. Examples:
- hypercubes $`Q_{n+1}=Q_n\,\square\,K_2`$;
- Sierpiński graphs and the Hanoi graphs (states of the Tower of Hanoi);
- graph approximations of fractals such as the Sierpiński gasket, the Sierpiński carpet and the Koch curve;
- complete binary trees, built from two copies of the previous tree and a new root.

These recursive families are important because their properties (number of spanning trees, spectra, random-walk behavior, diameter) can often be computed by recursion on $`n`$.

Which sense do you have in mind?


## Prompt 2

**Zvi:** I am interested in the Koch graph, or fractal graphs. For example, we can think about the Sierpiński carpet as a matrix or a graph. Can you define it?

**Claude:**

Yes. Here's a definition of the $`n`$-th Sierpiński carpet graph, both as a matrix and as a graph.

**As a 0–1 matrix.** Let $`C_0=(1)`$, and
```math
C_{n+1}=\begin{pmatrix}C_n&C_n&C_n\\C_n&Z_n&C_n\\C_n&C_n&C_n\end{pmatrix},
```
where $`Z_n`$ is the $`3^n\times3^n`$ zero matrix. So $`C_n`$ is a $`3^n\times3^n`$ matrix with a 1 in each retained cell. Equivalently, $`(C_n)_{ij}=1`$ exactly when, writing $`i`$ and $`j`$ in base 3 with $`n`$ digits, there's no position where both digits equal 1. Equivalently again, $`C_{n}=C_1^{\otimes n}`$, the $`n`$-fold Kronecker power of $`C_1=\begin{pmatrix}1&1&1\\1&0&1\\1&1&1\end{pmatrix}`$.

**As a graph.** Let
```math
V_n=\{(i,j):0\le i,j<3^n,\ (C_n)_{ij}=1\},
```
the retained cells, and join two cells by an edge if they share a side:
```math
E_n=\big\{\{(i,j),(i',j')\}\subseteq V_n:\ |i-i'|+|j-j'|=1\big\}.
```
Then $`|V_n|=8^n`$.

**Recursive structure.** $`G_{n+1}`$ consists of eight copies of $`G_n`$, translated to the positions $`(i,j)\in\{0,1,2\}^2\setminus\{(1,1)\}`$ of a $`3\times3`$ block, which I'll write as
```math
G_{n+1}=\bigoplus_{(i,j)\in\{0,1,2\}^2\setminus\{(1,1)\}}G_n(i,j),
```
together with the edges between adjacent copies, along their common boundaries. The symbol $`\oplus`$ here means "translated copies, plus the boundary edges between neighbors", not a disjoint union.

**Relation to the fractal.** Scaling $`V_n`$ by $`3^{-n}`$, the cells approximate the Sierpiński carpet, which has Hausdorff dimension $`\log8/\log3\approx1.893`$.

![Three grid graphs of increasing level, each with holes at the centre of every 3 by 3 block.](fig/recursion-recursive-graphs-factors-p02-1.svg)

*Figure 1. Recursive (fractal) graphs from the Sierpiński carpet: at each level every cell is replaced by the 8 outer cells of a 3 × 3 block and neighbouring cells are joined, so G$`_n`$ has 8ⁿ vertices. The growth exponent log 8 / log 3 ≈ 1.89 is the carpet's fractal dimension.*


## Prompt 3

**Zvi:** In the definition of the vertex set $`V_n`$ and the edge set $`E_n`$, you forgot to mention that $`i,j\in \mathbb{N}`$ are integers.

**Claude:**

You're right; I left it implicit in "$`0\le i,j<3^n`$". The precise statement is
```math
V_n=\{(i,j)\in\{0,1,\dots,3^n-1\}^2:\ (C_n)_{ij}=1\},
```
so $`i,j`$ are integers (natural numbers including 0) in that range. Being explicit matters, especially if the definition is going to be formalized or turned into code: in Lean or in a program, the type of $`i`$ and $`j`$ has to be stated, and the range $`\{0,\dots,3^n-1\}`$ with the base-3 digit condition is the definition that translates directly. The same goes for the edge condition $`|i-i'|+|j-j'|=1`$, which uses integer arithmetic.


## Prompt 4

**Zvi:** According to your formula,

```math
G_{n+1}=\bigoplus_{(i,j)\in \{0,1,2\}^2\setminus\{(1,1)\}}G_n(i,j).
```

Can you use this formula to compute the characteristic polynomial and the eigenvalues of $`G_{n}`$?

**Claude:**

That formula, read literally as a direct sum, would make the spectral computation trivial, but it isn't literally true, and the boundary edges are exactly what make the problem hard. Let me separate the two readings.

**If $`\oplus`$ were a disjoint union.** For a disjoint union of graphs, the adjacency matrix is block diagonal, so
```math
p_{G_{n+1}}(\lambda)=p_{G_n}(\lambda)^8,
```
and the spectrum of $`G_{n+1}`$ would be that of $`G_n`$, each eigenvalue with eight times the multiplicity. Iterating, $`p_{G_n}=p_{G_0}^{8^n}=\lambda^{8^n}`$: all eigenvalues zero, because $`G_0`$ is a single vertex. That's clearly not the carpet graph, which has many edges.

**The actual structure.** With the eight copies ordered, the adjacency matrix is
```math
A_{n+1}=I_8\otimes A_n+B_n,
```
where $`B_n`$ contains the edges between neighboring copies along their shared sides. $`B_n`$ doesn't commute with $`I_8\otimes A_n`$, and isn't of Kronecker form, because it connects only boundary vertices. So the spectrum of $`A_{n+1}`$ isn't determined by the spectrum of $`A_n`$ alone.

**What's known**
- For *post-critically finite* fractals, such as the Sierpiński gasket, the method of **spectral decimation** works: the Laplacian eigenvalues at level $`n+1`$ are related to those at level $`n`$ by a rational map. For the gasket (in one normalization of the graph Laplacian), $`\lambda_n=\lambda_{n+1}(5-\lambda_{n+1})`$, discovered by Rammal and Toulouse (1983) and made rigorous by Fukushima and Shima (1992).
- The **Sierpiński carpet** is *not* post-critically finite: copies meet along whole segments, not at finitely many points. Spectral decimation doesn't apply, and no exact recursion for its spectrum is known. Its Laplacian has been studied numerically (Berry, Heilman and Strichartz, 2009) and through probabilistic methods (Barlow and Bass constructed Brownian motion on the carpet).

**What can be computed**
1. **Numerically:** build $`A_n`$ (or the Laplacian $`L_n=D_n-A_n`$) as a sparse matrix and compute eigenvalues for $`n\le4`$ or $`5`$ ($`8^5=32{,}768`$ vertices is easy).
2. **By symmetry:** the dihedral group $`D_4`$ acts on $`G_n`$, so $`A_n`$ decomposes into blocks for its irreducible representations, which reduces the size of the problem and organizes the spectrum.
3. **Bounds:** interlacing theorems compare the spectrum of $`A_{n+1}`$ with that of $`I_8\otimes A_n`$, since $`B_n`$ has bounded rank relative to the number of boundary vertices ($`O(3^n)`$ out of $`8^{n+1}`$).

So the formula is a correct description of the *vertex sets* and of the copies, but the characteristic polynomial requires the coupling term, and for the carpet there's no known closed recursion; that's a genuine open territory, in contrast with the gasket.
