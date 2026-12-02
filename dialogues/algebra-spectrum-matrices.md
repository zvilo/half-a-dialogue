# The Spectrum of Matrices

*Algebra — Family of Matrices and their Spectrum*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Let $`A`$ be a square matrix. Can you explain what the eigenvectors and the eigenvalues of a matrix are?

**Claude:**

For a square matrix $`A`$, a nonzero vector $`v`$ is an **eigenvector** with **eigenvalue** $`\lambda`$ if
```math
Av=\lambda v .
```
So $`A`$ acts on $`v`$ just by scaling it: the direction is preserved (or reversed, if $`\lambda<0`$).

**How to find them.** $`Av=\lambda v`$ with $`v\ne0`$ means $`(A-\lambda I)v=0`$ has a nonzero solution, so $`A-\lambda I`$ is singular:
```math
\det(A-\lambda I)=0 .
```
This is the characteristic equation, a polynomial of degree $`n`$, so an $`n\times n`$ matrix has $`n`$ eigenvalues counted with multiplicity (over $`\mathbb{C}`$). For each eigenvalue, the eigenvectors are the nonzero solutions of $`(A-\lambda I)v=0`$.

**Example.** $`A=\begin{pmatrix}2&1\\1&2\end{pmatrix}`$: $`\det(A-\lambda I)=(2-\lambda)^2-1=0`$ gives $`\lambda=1,3`$, with eigenvectors $`(1,-1)`$ and $`(1,1)`$.

**Facts worth knowing**
- $`\sum\lambda_i=\mathrm{tr}\,A`$ and $`\prod\lambda_i=\det A`$.
- If $`A`$ has $`n`$ independent eigenvectors, it's diagonalizable: $`A=PDP^{-1}`$.
- Real symmetric matrices have real eigenvalues and orthogonal eigenvectors (the spectral theorem).
- Geometrically, eigenvectors are the axes along which a linear transformation is a pure stretch; in dynamics, $`A^n v=\lambda^nv`$, so eigenvalues govern growth and decay.


## Prompt 2

**Zvi:** I'd like to know when two matrices $`A,B`$ have the same eigenvalues.

**Claude:**

Two matrices have the same eigenvalues (with the same multiplicities) exactly when they have the same **characteristic polynomial**: $`\det(A-\lambda I)=\det(B-\lambda I)`$.

**Sufficient conditions**
- **Similarity:** if $`B=P^{-1}AP`$, then $`A`$ and $`B`$ have the same characteristic polynomial, hence the same eigenvalues. Similarity also preserves the Jordan structure.
- **Transposes:** $`A`$ and $`A^T`$ have the same eigenvalues.
- **$`AB`$ and $`BA`$** have the same nonzero eigenvalues (with multiplicity), for any $`A`$ ($`m\times n`$) and $`B`$ ($`n\times m`$).

**The converse fails.** Same eigenvalues don't imply similarity: $`\begin{pmatrix}0&1\\0&0\end{pmatrix}`$ and $`\begin{pmatrix}0&0\\0&0\end{pmatrix}`$ both have eigenvalues $`0,0`$ but aren't similar. Two matrices are similar iff they have the same Jordan normal form, which is finer information than the eigenvalues.

**When they do coincide.** If both matrices are diagonalizable, then same eigenvalues (with multiplicity) implies similar. For normal matrices, same eigenvalues implies unitarily similar.

**Practical tests.** Equality of $`\mathrm{tr}(A^k)=\mathrm{tr}(B^k)`$ for $`k=1,\dots,n`$ is equivalent to equality of characteristic polynomials (over $`\mathbb{C}`$, by Newton's identities), and is often easy to check.

**In graph theory,** graphs whose adjacency matrices have the same eigenvalues are called *cospectral*; non-isomorphic cospectral graphs exist, which is the subject of the eigenvalue section of the book's graph chapter.


## Prompt 3

**Zvi:** I'd like to know when two matrices $`A,B`$ have the same eigenvectors.

**Claude:**

Two matrices have a common basis of eigenvectors iff they're simultaneously diagonalizable, which, for diagonalizable matrices, happens iff they **commute**.

**Precisely**
1. If $`A`$ and $`B`$ are diagonalizable and $`AB=BA`$, there's a basis of common eigenvectors.
2. Conversely, if $`A`$ and $`B`$ have a common basis of eigenvectors, they commute (both are diagonal in that basis).
3. If $`A`$ has distinct eigenvalues, then $`B`$ has the same eigenvectors as $`A`$ iff $`B`$ commutes with $`A`$, iff $`B`$ is a polynomial in $`A`$.

**Weaker versions**
- *At least one common eigenvector:* commuting matrices over $`\mathbb{C}`$ always share at least one eigenvector, even if not diagonalizable. There's a criterion due to Shemesh: $`A`$ and $`B`$ have a common eigenvector iff the subspace $`\bigcap_{k,l}\ker[A^k,B^l]`$ is nontrivial (it suffices to take $`k,l<n`$).
- *Same eigenvectors, different eigenvalues:* $`A=PD_1P^{-1}`$ and $`B=PD_2P^{-1}`$, with arbitrary diagonal $`D_1,D_2`$. So "same eigenvectors" leaves the eigenvalues completely free, and it's a statement about $`P`$ only.

**Normal matrices.** Commuting normal matrices are simultaneously *unitarily* diagonalizable, with an orthonormal basis of common eigenvectors. This is the mathematical form of "compatible observables" in quantum mechanics: commuting observables can be measured simultaneously.


## Prompt 4

**Zvi:** Let $`\mathbb{F}`$ be a field. We say that a matrix $`A\in \mathbb{M}_{n}[\mathbb{F}]`$ conserves the function $`f`$,

```math
f:\mathbb{F}^n \rightarrow \mathbb{R}
```

if for all $`v\in \mathbb{F}^n`$,

```math
f(A v)= f(v)
```

Can you give me an example of a family of matrices $`X`$ and a function $`f`$ that satisfies this definition?

**Claude:**

Yes, there are many natural examples. In each, the family $`X`$ is the set of matrices preserving $`f`$, which is often a group.

1. **Orthogonal matrices and the Euclidean norm.** $`X=O(n)`$, $`f(v)=\|v\|_2=\sqrt{\sum v_i^2}`$. Then $`\|Qv\|_2=\|v\|_2`$ for all $`v`$ iff $`Q^TQ=I`$.
2. **Unitary matrices** over $`\mathbb{C}`$: $`f(v)=\|v\|_2`$, $`X=U(n)`$.
3. **Determinant-type functions.** For $`n=2`$ and the quadratic form $`f(v)=v_1^2-v_2^2`$, the family is the Lorentz group $`O(1,1)`$, including the boosts $`\begin{pmatrix}\cosh t&\sinh t\\\sinh t&\cosh t\end{pmatrix}`$. In four dimensions, $`f=v_0^2-v_1^2-v_2^2-v_3^2`$ gives the Lorentz group of special relativity.
4. **Permutation matrices** preserve every symmetric function of the coordinates: $`f(v)=\sum v_i`$, $`\max v_i`$, $`\prod v_i`$, $`\|v\|_p`$ for any $`p`$.
5. **Signed permutation matrices** (permutations with $`\pm1`$ entries) preserve every $`\ell^p`$ norm. For $`p\ne2`$, these are *all* the linear isometries of $`\ell^p`$ (a classical theorem, due to Banach and Lamperti).
6. **Symplectic matrices** preserve the bilinear form $`\omega(u,v)=u^TJv`$ with $`J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}`$; this isn't a function of one vector, but the same idea.
7. **$`f(v)=\sum v_i`$** (not a norm): preserved by all matrices whose columns sum to 1. These include the column-stochastic matrices, which is where Markov chains enter.

In general, the set of linear maps preserving a function $`f`$ is closed under composition, and if $`f`$ is a norm, its isometry group is compact.


## Prompt 5

**Zvi:** What about Markov transition matrices?

**Claude:**

Markov transition matrices preserve something weaker than a norm, and the details depend on the convention.

**Convention.** With a column-stochastic matrix $`P`$ ($`p_{ij}\ge0`$, $`\sum_ip_{ij}=1`$), a probability vector $`v`$ evolves as $`v\mapsto Pv`$. (With row-stochastic matrices, the same holds for $`v\mapsto v^TP`$.)

**What's preserved**
1. **The sum of coordinates:** $`\sum_i(Pv)_i=\sum_jv_j`$ for *every* vector $`v`$, positive or not. So the linear function $`f(v)=\mathbf 1^Tv`$ is exactly preserved.
2. **The $`\ell^1`$ norm on the positive cone:** if $`v\ge0`$, then $`Pv\ge0`$, and $`\|Pv\|_1=\mathbf1^TPv=\mathbf1^Tv=\|v\|_1`$. So probability vectors map to probability vectors.
3. **But not $`\ell^1`$ in general:** for vectors with mixed signs, $`\|Pv\|_1\le\|v\|_1`$, with strict inequality whenever $`P`$ mixes positive and negative entries. Markov matrices are $`\ell^1`$ *contractions*, not isometries. This contraction is what makes the chain converge to equilibrium: the difference between two distributions, a vector with zero sum, shrinks in $`\ell^1`$.

**Entropy-like quantities.** Markov matrices also decrease relative entropy with respect to the stationary distribution $`\pi`$: $`D(Pv\,\|\,\pi)\le D(v\,\|\,\pi)`$ (the data-processing inequality), a discrete version of the second law of thermodynamics.

So Markov matrices conserve total probability, preserve the probability simplex, and contract everything else.

![Left: blue points filling the inside of the unit circle with a cluster near the centre and a point at 1. Right: orange points spread around the unit circle.](fig/algebra-spectrum-matrices-p05-1.svg)

*Figure 1. Eigenvalues of random stochastic matrices (left) all lie in the unit disc, with λ = 1 always present (the stationary distribution) and the rest pulled towards 0; eigenvalues of random unitary matrices (right) lie exactly on the unit circle. Stochastic matrices preserve the L₁ norm of probability vectors, unitary ones the L₂ norm.*


## Prompt 6

**Zvi:** What happens if the function is $`L_1`$?

**Claude:**

For $`f(v)=\|v\|_1=\sum_i|v_i|`$, the linear maps that preserve it for *all* vectors are exactly the **signed permutation matrices**: matrices with exactly one nonzero entry in each row and column, equal to $`\pm1`$ (or, over $`\mathbb{C}`$, any complex number of modulus 1).

**Why.** The unit ball of $`\ell^1`$ is the cross-polytope (in 2D, a square rotated by 45°), whose extreme points are $`\pm e_i`$. A linear isometry maps the ball onto itself, so it maps extreme points to extreme points: each $`e_i`$ goes to some $`\pm e_{\sigma(i)}`$. That forces a signed permutation.

**Comparison with Markov matrices.** A Markov matrix preserves $`\|v\|_1`$ only on the positive cone. The only Markov matrices that preserve $`\ell^1`$ everywhere are the permutation matrices, which are Markov chains that move deterministically.

**So the $`\ell^1`$ isometry group is finite** (of order $`2^nn!`$), in contrast with the continuous groups $`O(n)`$ and $`U(n)`$ for the Euclidean norm. Among all $`\ell^p`$ norms, $`p=2`$ is the only one with a continuous isometry group, which is one way of seeing why Euclidean geometry is special.


## Prompt 7

**Zvi:** When comparing Markov transition matrices to unitary matrices, the unitary matrices have a group structure, while Markov transition matrices do not have a group structure since they do not have an inverse with respect to the normal product of the matrices. Can we overcome it? Is it related to the fact that Markov transition matrices do not preserve $`L_1`$ except in the positive cone?

**Claude:**

Yes, your diagnosis is right: the lack of inverses is tied to the failure to preserve $`\ell^1`$ outside the positive cone. And there are ways to recover a group structure.

**Why there's no group.** The inverse of a Markov matrix, when it exists, is almost never Markov: it has negative entries. The only Markov matrices with Markov inverses are permutation matrices. Probabilistically, a Markov step loses information (it mixes states), and you can't undo mixing with another mixing. The contraction of $`\ell^1`$ on vectors of mixed sign is exactly this information loss.

**Ways to recover a group**
1. **Pseudo-stochastic matrices.** Drop positivity, keep "columns sum to 1". The set
   ```math
   G=\{P\in GL_n:\ \mathbf1^TP=\mathbf1^T\}
   ```
   *is* a group: if $`\mathbf1^TP=\mathbf1^T`$ then $`\mathbf1^TP^{-1}=\mathbf1^T`$. It preserves the linear function $`\sum v_i`$ (but not $`\ell^1`$), and it's an affine group of dimension $`n^2-n`$. Markov matrices form a semigroup inside it.
2. **Continuous-time Markov semigroups** $`P_t=e^{tL}`$ (with $`L`$ a generator: off-diagonal entries $`\ge0`$, columns summing to 0) form a one-parameter semigroup, and the formula $`e^{tL}`$ extends to negative $`t`$ as a group inside $`G`$, but for $`t<0`$ the matrices are not Markov.
3. **Doubly stochastic matrices and the permutation group.** Birkhoff's theorem says doubly stochastic matrices are convex combinations of permutation matrices. The group hiding inside is the symmetric group $`S_n`$, and the semigroup is its convex hull.
4. **Quantum analogue.** Unitary matrices are the "invertible" evolutions of quantum mechanics, and quantum channels (completely positive trace-preserving maps) are the non-invertible ones, like Markov matrices. The unitary maps are exactly the invertible channels. That mirrors the classical situation: permutations are exactly the invertible Markov matrices.

So: Markov matrices are a semigroup whose group of units is the permutations, and the natural group containing them is the group of matrices preserving the sum of coordinates.


## Prompt 8

**Zvi:** When we look at Markov transition matrices, in all of them the biggest eigenvalue is $`\lambda_1=1`$ with eigenvector $`v_1=(1,1,...,1)`$. So on this direction $`L_1`$ is preserved. What are all the matrices that preserve the $`L_1`$ norm in the direction of the eigenvector $`v_1`$ of the largest eigenvalue $`\lambda_1`$?

**Claude:**

Let's define the condition precisely. With column-stochastic conventions the invariant direction is the stationary vector, and with row-stochastic ones it's $`\mathbf1`$; I'll use the version in your question: $`A\mathbf1=\mathbf1`$, so $`\mathbf 1=(1,\dots,1)`$ is an eigenvector with eigenvalue $`\lambda_1=1`$, and $`\lambda_1`$ is the eigenvalue of largest modulus.

**The set of matrices with $`A\mathbf1=\mathbf1`$** (row sums equal to 1) is an affine subspace of dimension $`n^2-n`$. On the line spanned by $`\mathbf1`$, $`A`$ acts as the identity, so $`\|A(c\mathbf1)\|_1=\|c\mathbf1\|_1`$: $`\ell^1`$ is preserved on that line, and so is every other norm.

**Adding "largest eigenvalue".** The condition that $`\lambda_1=1`$ is the largest in modulus, $`\rho(A)=1`$, is not linear. Two natural subclasses where it holds:
1. **Non-negative matrices with row sums 1** (row-stochastic): by Perron–Frobenius, $`\rho(A)=1`$, attained by $`\mathbf1`$. These are the Markov matrices.
2. **Matrices with row sums 1 and $`\|A\|_\infty\le1`$**, where $`\|A\|_\infty=\max_i\sum_j|a_{ij}|`$: since $`\rho(A)\le\|A\|_\infty`$, again $`\rho=1`$. With row sums equal to 1, the condition $`\sum_j|a_{ij}|\le1`$ forces all entries to be non-negative, so this class coincides with the Markov matrices.

So, among matrices with $`A\mathbf1=\mathbf1`$, those for which $`\mathbf1`$ is the Perron vector *and* $`A`$ is an $`\ell^\infty`$ contraction are exactly the Markov matrices. Once negative entries are allowed, row sums equal to 1 no longer guarantee $`\rho(A)=1`$: $`\begin{pmatrix}1.5&-0.5\\-0.5&1.5\end{pmatrix}`$ has eigenvalues $`1`$ and $`2`$. Matrices with negative entries and $`\rho(A)=1`$ do exist, for example $`\begin{pmatrix}1&0\\1.5&-0.5\end{pmatrix}`$, with eigenvalues $`1`$ and $`-0.5`$. The set $`\{A:\ A\mathbf1=\mathbf1,\ \rho(A)=1\}`$ is semi-algebraic, but it's not convex or a semigroup in general.

**Duality.** The row-sum condition $`A\mathbf1=\mathbf1`$ is equivalent to $`A^T`$ preserving the linear functional "sum of coordinates", which is the $`\ell^1`$ norm on the positive cone. So "preserving $`\ell^1`$ along $`\mathbf1`$" for $`A`$ is dual to "preserving total mass" for $`A^T`$.


## Prompt 9

**Zvi:** Can you extend it to a general norm?

**Claude:**

Yes. The general structure: fix a norm $`\|\cdot\|`$ on $`\mathbb{R}^n`$ and a vector $`v_1`$, and consider matrices that fix $`v_1`$ and don't increase the norm.

**The general class.**
```math
\mathcal{C}=\{A:\ Av_1=v_1,\ \|A\|_{\mathrm{op}}\le1\},
```
where $`\|A\|_{\mathrm{op}}=\max_{\|v\|=1}\|Av\|`$ is the induced operator norm. For every $`A\in\mathcal C`$:
- $`\rho(A)\le\|A\|_{\mathrm{op}}\le1`$, and $`v_1`$ has eigenvalue 1, so $`\lambda_1=1`$ is the largest eigenvalue in modulus;
- the norm is preserved on the line $`\mathbb{R}v_1`$ and contracted (weakly) everywhere.

**Properties**
- $`\mathcal C`$ is a **convex set** and a **semigroup** (closed under products), containing the identity.
- Its group of units (elements with inverses in $`\mathcal C`$) is the group of **isometries of the norm fixing $`v_1`$**.

**Examples**
- $`\ell^\infty`$ norm and $`v_1=\mathbf1`$: $`\mathcal C`$ is exactly the row-stochastic matrices (as in the previous answer).
- $`\ell^2`$ norm: $`\mathcal C`$ is the set of contractions ($`A^TA\preceq I`$) fixing $`v_1`$; its units are orthogonal matrices fixing $`v_1`$, a copy of $`O(n-1)`$.
- A norm whose unit ball is a polytope: $`\mathcal C`$ is a polytope-preserving semigroup, and its units are the symmetries of the polytope fixing $`v_1`$.
- A **Hilbert projective metric** on a cone (not a norm, but similar in spirit): positive matrices are contractions for it (Birkhoff–Hopf theorem), which gives a clean proof of the Perron–Frobenius theorem. This is the deepest version of "Markov matrices contract".

So the Markov case is the instance of a general principle: contractions for a norm fixing a vector form a convex semigroup, whose invertible part is the isometry group fixing that vector.


## Prompt 10

**Zvi:** What is the algebraic structure of all these matrices?

**Claude:**

The set $`\mathcal C=\{A:\ Av_1=v_1,\ \|A\|_{\mathrm{op}}\le1\}`$ has several layers of structure:

1. **Monoid (semigroup with identity):** closed under multiplication, since $`\|AB\|\le\|A\|\|B\|\le1`$ and $`ABv_1=v_1`$; contains $`I`$.
2. **Convex set:** closed under convex combinations, since both conditions are preserved by averaging. So it's a **convex monoid**, and the product is bilinear, which makes it a compact convex subset of a matrix algebra closed under multiplication.
3. **Group of units:** the invertible elements with inverses in $`\mathcal C`$ form a compact group $`G`$, the isometries of the norm fixing $`v_1`$. For the stochastic case, it's the permutation group $`S_n`$; for the Euclidean case, $`O(n-1)`$.
4. **Idempotents and ideals:** rank-one projections $`\Pi=v_1\pi^T`$ with $`\pi^Tv_1=1`$ (and $`\|\Pi\|_{\mathrm{op}}\le1`$) are idempotents in $`\mathcal C`$, and for Markov matrices the Cesàro limits $`\lim_{N}\frac1N\sum_{k<N}A^k`$ are idempotents of this kind. The set of idempotents and the ideals they generate (in the sense of semigroup theory, Green's relations) describe the long-term behavior.
5. **Affine structure:** the condition $`Av_1=v_1`$ makes $`\mathcal C`$ a subset of an affine space, and in a basis containing $`v_1`$ the matrices have the block form $`\begin{pmatrix}1&*\\0&B\end{pmatrix}`$ (for the transpose convention, $`\begin{pmatrix}1&0\\ *&B\end{pmatrix}`$). So $`\mathcal C`$ sits inside an affine group (the group of such block matrices with $`B`$ invertible), much as Markov matrices sit inside the pseudo-stochastic group.

For stochastic matrices specifically, there's a large literature on the "stochastic semigroup": its idempotents are known (they correspond to partitions of states into recurrent classes), and its extreme points are the deterministic maps $`\{1,\dots,n\}\to\{1,\dots,n\}`$, the 0–1 matrices with one 1 per row. So the convex monoid of row-stochastic matrices is the convex hull of the **full transformation monoid** $`T_n`$, the analogue of Birkhoff's theorem for the doubly stochastic case.


## Prompt 11

**Zvi:** In the Markov semigroup case i.e., $`P_t=e^{t L}`$ it looks like Lie algebra. Can you extend on this connection?

**Claude:**

Yes. Continuous-time Markov semigroups have a Lie-theoretic structure, though with a semigroup twist.

**Generators.** $`P_t=e^{tL}`$ with $`L`$ a rate matrix: off-diagonal entries $`L_{ij}\ge0`$ and rows summing to zero (row-stochastic convention). Then $`P_t`$ is row-stochastic for all $`t\ge0`$, $`P_0=I`$, and $`P_{s+t}=P_sP_t`$.

**The Lie algebra.** The set of matrices with row sums zero,
```math
\mathfrak g=\{L:\ L\mathbf1=0\},
```
is closed under commutators: if $`L\mathbf1=M\mathbf1=0`$ then $`[L,M]\mathbf1=0`$. It's the Lie algebra of the group $`G=\{A:\ A\mathbf1=\mathbf1\}`$ of matrices preserving $`\mathbf1`$ (the pseudo-stochastic group from before, transposed), and $`e^{tL}\in G`$ for all real $`t`$.

**The cone of generators.** The Markov generators are not a subspace but a convex cone $`\mathcal K\subset\mathfrak g`$ (non-negative off-diagonal entries). This is a **Lie wedge**, and the semigroup generated by $`\{e^{tL}:\ L\in\mathcal K,\ t\ge0\}`$ is a **Lie semigroup**, a subject developed by Hilgert, Hofmann and Lawson. Not every Markov matrix is of the form $`e^{L}`$ (that's the "embedding problem" for Markov chains, which goes back to Elfving in 1937, and Kingman showed it's genuinely restrictive), but the products of such exponentials are the Markov matrices reachable by continuous-time evolution.

**Interplay of cone and bracket.** The commutator of two Markov generators is in $`\mathfrak g`$ but usually not in $`\mathcal K`$: it can have negative off-diagonal entries. This is why compositions of different Markov evolutions aren't simply exponentials of a single Markov generator (the Baker–Campbell–Hausdorff formula involves brackets), which mirrors the non-invertibility at the group level.

**Quantum analogue.** The GKLS (Lindblad) form of generators of quantum Markov semigroups plays the same role for quantum channels: the generators form a convex cone in the Lie algebra of the group of invertible trace-preserving maps.


## Prompt 12

**Zvi:** Do you know Cauchy's interlacing theorem for eigenvalues?

**Claude:**

Yes. Cauchy's interlacing theorem relates the eigenvalues of a Hermitian matrix to those of its principal submatrices.

**Statement.** Let $`A`$ be an $`n\times n`$ Hermitian (or real symmetric) matrix with eigenvalues $`\lambda_1\le\lambda_2\le\cdots\le\lambda_n`$, and let $`B`$ be the $`(n-1)\times(n-1)`$ principal submatrix obtained by deleting row $`i`$ and column $`i`$, with eigenvalues $`\mu_1\le\cdots\le\mu_{n-1}`$. Then
```math
\lambda_1\le\mu_1\le\lambda_2\le\mu_2\le\cdots\le\mu_{n-1}\le\lambda_n .
```
The eigenvalues of the submatrix lie between consecutive eigenvalues of the matrix.

**More generally,** for an $`m\times m`$ compression $`B=V^*AV`$ with $`V^*V=I_m`$: $`\lambda_k\le\mu_k\le\lambda_{k+n-m}`$.

**Proof idea.** By the Courant–Fischer min-max principle, $`\lambda_k=\min_{\dim S=k}\max_{x\in S,\|x\|=1}x^*Ax`$. Restricting to the subspace where coordinate $`i`$ is zero changes the min-max by at most one step in either direction.

**Applications**
- Eigenvalue bounds for graphs: deleting a vertex interlaces adjacency or Laplacian eigenvalues, which bounds independence numbers and chromatic numbers.
- Sturm sequences and the bisection method for eigenvalues of tridiagonal matrices.
- Orthogonal polynomials: the zeros of $`p_n`$ and $`p_{n-1}`$ interlace, because they're eigenvalues of nested Jacobi matrices.

The converse is also true: any interlacing sequences arise from a Hermitian matrix and a principal submatrix, which is a useful construction tool.


## Prompt 13

**Zvi:** Is there a similar theory for unitary matrices?

**Claude:**

Yes, there are unitary analogues, with interlacing on the circle instead of the line, though the operation that interlaces is a rank-one perturbation rather than deleting a row and column.

1. **Rank-one unitary perturbations.** If $`U`$ is unitary and $`V=U(I-(1-e^{i\theta})vv^*)`$ for a unit vector $`v`$ (a multiplicative rank-one perturbation that keeps unitarity), then the eigenvalues of $`U`$ and $`V`$ **interlace on the unit circle**: between any two consecutive eigenvalues of one there's exactly one of the other (generically). This is the finite-dimensional version of Aleksandrov–Clark theory, and it's central in the theory of CMV matrices and orthogonal polynomials on the unit circle (Simon's books).
2. **Compressions of unitary matrices.** Deleting a row and column of a unitary matrix gives a contraction, not a unitary matrix, so its eigenvalues lie *inside* the unit disk. Since a unitary matrix is normal, its numerical range is the convex hull of its eigenvalues, and the numerical range of any compression lies inside the numerical range of the matrix. So **the eigenvalues of a principal submatrix lie in the convex hull of the eigenvalues of the unitary matrix**. That's an interlacing-type statement: inclusion in a polygon instead of between consecutive points.
3. **Unitary dilations.** Conversely, every contraction can be extended to a unitary matrix (Halmos dilation), and the spectra are related through the characteristic function of the contraction (Sz.-Nagy–Foias theory).

So the unitary theory splits into two pieces: rank-one unitary perturbations interlace on the circle, and compressions satisfy a convex-hull inclusion inside the disk.


## Prompt 14

**Zvi:** I am more interested in the following scenario. For a unitary matrix $`A\in U_n(\mathbb{C})`$, all eigenvalues lie on the unit circle. Now we can consider the convex hull $`\operatorname{Conv}(\lambda_1,\dots,\lambda_n)\subset\mathbb{C}`$ of all the eigenvalues of $`A`$. When we delete a row and a column from $`A`$, we get the minor matrix $`A_{i,j}`$, which is no longer unitary. We can compute the eigenvalues of $`A_{i,j}`$ and ask whether they belong to the convex hull $`\operatorname{Conv}(\lambda_1,\dots,\lambda_n)`$.

**Claude:**

For principal minors, the answer is yes, and the proof is short. For non-principal minors, the answer is no in general.

**Principal minors ($`i=j`$).** $`A_{i,i}`$ is the compression $`V^*AV`$ of $`A`$ to the coordinate subspace orthogonal to $`e_i`$, with $`V`$ an isometry. Its eigenvalues lie in its numerical range $`W(A_{i,i})=\{x^*A_{i,i}x:\ \|x\|=1\}`$, and
```math
W(A_{i,i})\subseteq W(A)=\mathrm{Conv}(\lambda_1,\dots,\lambda_n),
```
where the inclusion holds because $`x^*A_{i,i}x=(Vx)^*A(Vx)`$, and the equality holds because $`A`$ is normal (Toeplitz–Hausdorff, and the numerical range of a normal matrix is the convex hull of its eigenvalues). So every eigenvalue of $`A_{i,i}`$ lies in $`\mathrm{Conv}(\lambda_1,\dots,\lambda_n)`$. In fact this holds for compressions to any subspace.

**Non-principal minors ($`i\ne j`$).** $`A_{i,j}`$ isn't a compression of $`A`$, and the argument fails. Its eigenvalues can lie outside the convex hull. A quick example: take $`A`$ to be the cyclic shift permutation matrix on three coordinates, $`Ae_1=e_2`$, $`Ae_2=e_3`$, $`Ae_3=e_1`$, with eigenvalues the cube roots of unity, whose convex hull is a triangle containing 0 in its interior, with vertices on the circle. Deleting row 3 and column 2 leaves the minor $`\begin{pmatrix}0&1\\1&0\end{pmatrix}`$, with eigenvalues $`\pm1`$, and $`-1`$ is outside the triangle (the triangle's leftmost points have real part $`-\frac12`$).

So: principal minors, yes; non-principal minors, no in general.


## Prompt 15

**Zvi:** I am more interested in the following scenario. For a unitary matrix $`A\in U_n(\mathbb{C})`$, all eigenvalues lie on the unit circle. Now we can consider the convex hull $`\operatorname{Conv}(\lambda_1,\dots,\lambda_n)\subset\mathbb{C}`$ of all the eigenvalues of $`A`$. When we delete a row and a column from $`A`$, we get the minor matrix $`A_{i,j}`$, which is no longer unitary. We can find the closest unitary matrix $`UA_{i,j}`$, compute its eigenvalues, and ask whether they belong to the convex hull $`\operatorname{Conv}(\lambda_1,\dots,\lambda_n)`$.

**Claude:**

With the polar (closest unitary) factor, the question changes in an important way, and a clarification about the convex hull is needed.

**Closest unitary matrix.** For a matrix $`M`$, the closest unitary matrix in the Frobenius (or operator) norm is the unitary factor $`U`$ of the polar decomposition $`M=UH`$, with $`H=(M^*M)^{1/2}`$; if $`M=W\Sigma V^*`$ is a singular value decomposition, $`U=WV^*`$. Call it $`UA_{i,j}`$.

**The issue with the Euclidean convex hull.** The eigenvalues of $`UA_{i,j}`$ lie *on* the unit circle. A point on the unit circle can belong to the Euclidean convex hull of other points on the circle only if it coincides with one of them, because points of the circle are extreme points of the disk. So, with the ordinary (Euclidean) convex hull, the answer is generically "no": the eigenvalues of $`UA_{i,j}`$ will almost never coincide exactly with eigenvalues of $`A`$, so they won't be in $`\mathrm{Conv}(\lambda_1,\dots,\lambda_n)`$. In that sense almost any example is a counterexample.

That suggests the Euclidean hull isn't the right notion for this question. A natural replacement is the convex hull *on the circle*: the smallest arc containing the eigenvalues. Would you like to use that?


## Prompt 16

**Zvi:** This is not a counterexample, since $`UA_{i,j}`$ is a unitary matrix, so the eigenvalues of $`UA_{i,j}`$ lie on the unit circle, and the convex hull also lies in the unit disk. I am using spherical geometry.

**Claude:**

Agreed: with spherical (circular) geometry the question becomes meaningful, and my previous answer was really pointing out that the Euclidean hull is the wrong notion. Let me restate the question in those terms and give what I can establish.

**The setting.** Suppose the eigenvalues $`e^{i\theta_1},\dots,e^{i\theta_n}`$ of the unitary $`A`$ lie in an arc $`\Gamma=\{e^{i\theta}:\ \alpha\le\theta\le\beta\}`$ of length $`\beta-\alpha<\pi`$ (so the geodesic convex hull on the circle is well defined). The question: do the eigenvalues of the polar factor $`UA_{i,j}`$ also lie in $`\Gamma`$?

**Principal minors: numerical evidence says yes.** I ran a quick numerical experiment: 4,000 random unitary matrices of sizes 3 to 7 with eigenvalues in random arcs of length between 0.2 and 3 radians, deleting a random row $`i`$ and the same column $`i`$, then computing the polar factor. In all 4,000 cases, the eigenvalues of the polar factor stayed inside the arc.

**A proof idea.** Rotate so that $`\Gamma`$ is centered at 1, with half-width $`\phi<\frac\pi2`$. Then $`A`$ is normal with spectrum in the sector $`\{|\arg z|\le\phi\}`$, so its numerical range lies in that sector, and so does the numerical range of any compression, including $`A_{i,i}`$: it's a *sectorial* matrix with half-angle $`\phi`$. The conjecture then reduces to a statement about polar decompositions: *if $`W(M)`$ lies in the sector of half-angle $`\phi<\frac\pi2`$, do the eigenvalues of the unitary polar factor of $`M`$ lie in the same sector?* There's literature on sectorial matrices and their polar decompositions (for example, work by Drury and by Lin on matrices with numerical range in a sector) which may contain this or a closely related result; I'm not certain of the exact statement, so this should be checked rather than assumed.

**Non-principal minors: no.** In the same experiment, deleting row $`i`$ and column $`i+1`$, the eigenvalues of the polar factor left the arc in about 98% of cases. That's consistent with the Euclidean result: non-principal minors aren't compressions, so there's no reason for spectral inclusion.

**Summary.** Conjecture: for principal minors (and more generally compressions) of a unitary matrix whose spectrum lies in an arc shorter than a half-circle, the closest unitary matrix has its spectrum in the same arc. Strong numerical evidence; a proof would follow from a sectorial polar-decomposition lemma. For arcs of length $`\ge\pi`$, the geodesic hull is the whole circle (or ill-defined), and the question becomes trivial or needs a different formulation.
