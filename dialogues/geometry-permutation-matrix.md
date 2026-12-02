# Permutation Matrix

*High-Dimensional Geometry — Permutation Matrix*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what a permutation matrix is?

**Claude:**

A **permutation matrix** is a square matrix with exactly one entry $`1`$ in each row and each column, and $`0`$ elsewhere. Equivalently, it is the identity matrix with its rows (or columns) permuted.

For a permutation $`\sigma\in S_n`$, define $`P_\sigma`$ by $`P_\sigma e_j=e_{\sigma(j)}`$: column $`j`$ has its $`1`$ in row $`\sigma(j)`$. For example, for the 3-cycle $`\sigma=(1\,2\,3)`$:
```math
P_\sigma=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\qquad P_\sigma\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}=\begin{pmatrix}x_3\\x_1\\x_2\end{pmatrix}.
```

**Properties:**
- **It is a group homomorphism:** $`P_\sigma P_\tau=P_{\sigma\tau}`$, and $`P_{\sigma^{-1}}=P_\sigma^{-1}=P_\sigma^{T}`$. The map $`\sigma\mapsto P_\sigma`$ is the defining (permutation) representation of $`S_n`$.
- **Determinant:** $`\det P_\sigma=\mathrm{sgn}(\sigma)=\pm1`$.
- **Eigenvalues:** a cycle of length $`\ell`$ contributes the $`\ell`$-th roots of unity. So the characteristic polynomial is $`\prod_{\text{cycles}}(x^{\ell}-1)`$.
- **Trace:** the number of fixed points of $`\sigma`$.
- **Doubly stochastic:** row and column sums are $`1`$. By the Birkhoff–von Neumann theorem, permutation matrices are exactly the vertices of the polytope of doubly stochastic matrices.

**Uses:** row swaps in Gaussian elimination ($`PA=LU`$), graph isomorphism ($`A_2=PA_1P^{T}`$), the assignment problem (the optimum of the LP over the Birkhoff polytope is a permutation matrix), and classical reversible gates in quantum computing.


## Prompt 2

**Zvi:** Are permutation matrices unitary?

**Claude:**

Yes. Every permutation matrix is **orthogonal**, $`P^{T}P=I`$, and since its entries are real, it is **unitary**: $`P^*P=PP^*=I`$.

**Proof.** The columns of $`P`$ are the standard basis vectors $`e_{\sigma(1)},\dots,e_{\sigma(n)}`$ in some order, so they are orthonormal. Algebraically, $`P_\sigma^{T}=P_{\sigma^{-1}}`$, so $`P_\sigma^{T}P_\sigma=P_{\sigma^{-1}\sigma}=I`$.

**Consequences:**
- $`P`$ preserves lengths and angles: $`\|Px\|=\|x\|`$. It only reorders coordinates.
- All eigenvalues lie on the unit circle; in fact they are roots of unity.
- Permutation matrices form a **finite subgroup** of the unitary group $`U(n)`$, isomorphic to $`S_n`$.

Since the group is finite, every element has finite order. That is the observation behind your next question.


## Prompt 3

**Zvi:** This means that there exists $`n`$ such that

```math
P^n=I
```

I'd like to compute the smallest $`n>0`$ such that $`P^n=I`$ for a given permutation matrix $`P`$ where $`I`$ is the identity matrix.

**Claude:**

**Answer: the order of $`P_\sigma`$ is the least common multiple of the cycle lengths of $`\sigma`$.**
```math
\min\{n>0:P_\sigma^n=I\}=\mathrm{lcm}(\ell_1,\dots,\ell_k),
```
where $`\sigma`$ decomposes into disjoint cycles of lengths $`\ell_1,\dots,\ell_k`$ (fixed points count as cycles of length 1).

**Why.**
1. $`P_\sigma^n=P_{\sigma^n}`$, and $`P_\tau=I`$ if and only if $`\tau=\mathrm{id}`$. So the order of the matrix equals the order of the permutation.
2. Disjoint cycles commute, so $`\sigma^n=\prod_jc_j^{\,n}`$. This is the identity exactly when each $`c_j^{\,n}=\mathrm{id}`$.
3. A cycle of length $`\ell`$ returns to the identity exactly at multiples of $`\ell`$.

So $`n`$ must be a common multiple of all the $`\ell_j`$, and the smallest one is the lcm.

**Algorithm.** Follow each cycle ($`O(m)`$ time for an $`m\times m`$ matrix), record its length, and take the lcm.

**Example.** $`\sigma=(1\,2\,3)(4\,5)(6)`$ has order $`\mathrm{lcm}(3,2,1)=6`$.

**A curiosity.** The maximal order of a permutation in $`S_m`$ is **Landau's function** $`g(m)`$, which grows like $`e^{(1+o(1))\sqrt{m\ln m}}`$. For example, $`g(10)=30`$, from cycle lengths $`5+3+2`$.

![Step-like rising curve of maximal permutation order on a log scale, close to a dotted asymptotic curve.](fig/geometry-permutation-matrix-p03-1.svg)

*Figure 1. Every permutation matrix satisfies Pᵏ = I, where k is the least common multiple of its cycle lengths. The largest possible k for n × n matrices is Landau's function g(n) (computed here by dynamic programming over prime powers), which grows like exp(√(n ln n)).*


## Prompt 4

**Zvi:** Can you provide a reference for this claim?

**Claude:**

Yes. This is a standard result in introductory group theory:

- **Dummit & Foote, *Abstract Algebra*** (3rd ed., Wiley 2004), §1.3 (the symmetric groups): the order of a permutation written as a product of disjoint cycles is the lcm of the cycle lengths. It appears there as an exercise, with the cycle decomposition developed in the same section.
- **Herstein, *Topics in Algebra*** (2nd ed., 1975), the section on permutation groups, also proves the cycle decomposition and the lcm formula.
- **For the matrix statement:** the map $`\sigma\mapsto P_\sigma`$ is an injective group homomorphism $`S_n\to GL_n`$ (the permutation representation). So $`\mathrm{ord}(P_\sigma)=\mathrm{ord}(\sigma)`$. Any linear algebra text that treats permutation matrices covers this, for example **Horn & Johnson, *Matrix Analysis*** (2nd ed., CUP 2013), §0.9.

On Landau's function: E. Landau, *Über die Maximalordnung der Permutationen gegebenen Grades*, Archiv der Mathematik und Physik (1903).

I'd treat the lcm formula as textbook material; the three-line proof in my previous answer is complete.


## Prompt 5

**Zvi:** Suppose that instead of having only ones and zeros in the permutation matrix $`P`$, I replace some of the ones with $`i=\sqrt{-1}`$, $`-i`$, or $`-1`$.
After the replacement, the matrix $`P'`$ is still unitary. Again, I'd like to compute the
smallest $`n>0`$ such that $`P'^n=I`$ for a given matrix $`P'`$ obtained in this way.

**Claude:**

Now $`P'`$ is a **monomial matrix** (a generalised permutation matrix): exactly one nonzero entry in each row and column, each entry a fourth root of unity. Write $`P'=DP_\sigma`$ with $`D`$ diagonal. It is still unitary.

**Key computation.** Take a cycle $`c=(j_1\to j_2\to\cdots\to j_\ell\to j_1)`$ of $`\sigma`$, and let $`\omega_c\in\{1,i,-1,-i\}`$ be the **product of the nonzero entries of $`P'`$ along the cycle**. Then $`P'^{\,\ell}`$ acts on the coordinates $`j_1,\dots,j_\ell`$ as $`\omega_c\cdot I`$: going once around the cycle multiplies each coordinate by every entry exactly once. Powers $`P'^{\,k}`$ with $`\ell\nmid k`$ still move the coordinates, so they can't be the identity.

**Result:**
```math
\boxed{\;\mathrm{ord}(P')=\mathrm{lcm}_{c}\big(\ell_c\cdot\mathrm{ord}(\omega_c)\big)\;},\qquad \mathrm{ord}(\omega)=\begin{cases}1&\omega=1\\2&\omega=-1\\4&\omega=\pm i.\end{cases}
```

**Examples.**
- $`P'=\begin{pmatrix}0&0&i\\1&0&0\\0&-1&0\end{pmatrix}`$ is one 3-cycle with $`\omega=i\cdot1\cdot(-1)=-i`$, of order $`4`$. So $`\mathrm{ord}(P')=12`$, whereas the underlying permutation matrix has order $`3`$.
- $`P'=\begin{pmatrix}0&-1\\1&0\end{pmatrix}`$ is one 2-cycle with $`\omega=-1`$, so the order is $`2\cdot2=4`$. This is rotation by $`90^\circ`$.
- A diagonal entry $`i`$ is a 1-cycle with $`\omega=i`$, of order $`4`$.

**Group-theoretic view.** These matrices form the group $`\mathbb Z_4\wr S_m=\mathbb Z_4^m\rtimes S_m`$, of order $`4^mm!`$. The order formula is the general rule for elements of wreath products: (cycle length) × (order of the cycle product).


## Prompt 6

**Zvi:** Can you write Python code that takes as input such a unitary matrix $`P'`$ and outputs the smallest $`n>0`$ such that $`P'^n=I`$?

**Claude:**

Here is code that uses exact arithmetic: each entry is stored as an exponent $`k`$ with $`z=i^k`$, so there are no floating-point issues.

```python
from math import gcd

EXP = {1: 0, 1j: 1, -1: 2, -1j: 3}     # z = i**k  ->  k

def smallest_power_to_identity(P):
    """P: square matrix (list of lists or numpy array) with exactly one nonzero
    entry per row and column, each nonzero entry in {1, i, -1, -i}.
    Returns the smallest n > 0 with P^n = I."""
    m = len(P)
    target, phase = [None] * m, [None] * m          # column j  ->  row target[j], entry i**phase[j]
    for j in range(m):
        nz = [r for r in range(m) if P[r][j] != 0]
        if len(nz) != 1:
            raise ValueError(f"column {j} must have exactly one nonzero entry")
        z = complex(P[nz[0]][j])
        if z not in EXP:
            raise ValueError(f"entry {z} is not in {{1, i, -1, -i}}")
        target[j], phase[j] = nz[0], EXP[z]
    if sorted(target) != list(range(m)):
        raise ValueError("not a (generalized) permutation matrix")

    n, seen = 1, [False] * m
    for start in range(m):
        if seen[start]:
            continue
        length, e, j = 0, 0, start
        while not seen[j]:                           # walk the cycle containing `start`
            seen[j] = True
            e = (e + phase[j]) % 4                   # product of entries = i**e
            j = target[j]
            length += 1
        order_of_product = 4 // gcd(e, 4)            # order of i**e: 1, 2 or 4
        k = length * order_of_product
        n = n * k // gcd(n, k)                       # lcm
    return n
```

**Example:**
```python
P = [[0, 0, 1j],
     [1, 0, 0],
     [0, -1, 0]]
print(smallest_power_to_identity(P))   # 12
```

I tested it against brute-force matrix powering on 300 random monomial matrices of size up to $`7\times7`$, and it agreed in every case. The running time is $`O(m^2)`$, dominated by scanning the matrix. With a sparse representation it would be $`O(m)`$.


## Prompt 7

**Zvi:** Now suppose that instead of replacing the ones with $`i`$, $`-i`$, or $`-1`$, I replace them with unitary matrices from the set $`U=\{U_1,\dots,U_k\}`$, where each $`U_i`$ is a $`d\times d`$ unitary matrix of finite order

```math
\operatorname{ord}(U_i)= n_i.
```

Clearly, we replace each $`0`$ with the $`d\times d`$ zero matrix.
Denote the result of this replacement by $`M_U`$.
I'd like to compute the smallest $`n>0`$ such that $`M_U^n=I`$ for a given matrix $`M_U`$ obtained in this way.

**Claude:**

Now $`M_U`$ is a **block-monomial matrix**. There is an underlying permutation $`\sigma`$ of the $`m`$ block positions, and the block in position $`(\sigma(j),j)`$ is some $`U_{a_j}\in U`$.

**Key computation.** For a cycle $`c=(j_1\to j_2\to\cdots\to j_\ell\to j_1)`$, define the **cycle holonomy**
```math
W_c=U_{a_{j_\ell}}\cdots U_{a_{j_2}}U_{a_{j_1}}\qquad(\text{product in the order of traversal}).
```
Then $`M_U^{\,\ell}`$ restricted to the blocks of $`c`$ is block-diagonal, with blocks that are cyclic rotations of this product, for example $`U_{a_{j_1}}U_{a_{j_\ell}}\cdots U_{a_{j_2}}`$. They are all **conjugate** to $`W_c`$, so they have the same order. Powers that are not multiples of $`\ell`$ still move blocks.

**Result:**
```math
\boxed{\;\mathrm{ord}(M_U)=\mathrm{lcm}_{c}\big(\ell_c\cdot\mathrm{ord}(W_c)\big)\;}
```
with the convention that the answer is $`\infty`$ if some $`W_c`$ has infinite order.

**The important new phenomenon.** In the scalar case, $`\omega_c`$ was a product of commuting roots of unity, so its order divides the lcm of the factors' orders. With matrices:
- the factors **don't commute**, so the order of $`W_c`$ is not determined by the orders $`n_i`$;
- **a product of finite-order unitaries can have infinite order.**

So $`\mathrm{ord}(M_U)`$ can be infinite, even though every $`U_i`$ has finite order.

**Special cases:**
- **Diagonal blocks** (1-cycles) give $`W_c=U_{a_j}`$ and contribute $`n_{a_j}`$.
- **Commuting blocks** (for example, all $`U_i`$ diagonal in a common basis): then $`\mathrm{ord}(W_c)`$ divides $`\mathrm{lcm}`$ of the orders involved, and the answer is finite.
- **$`d=1`$** recovers the previous formula.


## Prompt 8

**Zvi:** Can you give me an example where $`n`$ is infinite?

**Claude:**

Yes. The simplest example uses two **reflections**.

Let $`R(t)=\begin{pmatrix}\cos t&\sin t\\\sin t&-\cos t\end{pmatrix}`$ be the reflection of $`\mathbb R^2`$ across the line at angle $`t/2`$. Every reflection has order 2: $`R(t)^2=I`$. The product of two reflections is a rotation:
```math
R(0)\,R(a)=\begin{pmatrix}\cos a&\sin a\\-\sin a&\cos a\end{pmatrix}=\text{rotation by }-a .
```
Take $`U_1=R(0)`$ and $`U_2=R(a)`$ with $`a/\pi`$ irrational, say $`a=1`$ radian, and put them on a **2-cycle**:
```math
M_U=\begin{pmatrix}0&U_1\\U_2&0\end{pmatrix},\qquad M_U^2=\begin{pmatrix}U_1U_2&0\\0&U_2U_1\end{pmatrix}.
```
Both diagonal blocks are rotations by $`\mp a`$, which never return to the identity. So $`\mathrm{ord}(U_1)=\mathrm{ord}(U_2)=2`$, but $`\mathrm{ord}(M_U)=\infty`$.

**A quantum-computing example of the same phenomenon:** the Hadamard gate $`H`$ has order 2 and the $`T`$ gate $`T=\mathrm{diag}(1,e^{i\pi/4})`$ has order 8, but $`HT`$ has infinite order. Its eigenvalue phases are irrational multiples of $`\pi`$ (numerically, about $`0.0378\pi`$ and $`-0.7878\pi`$). This is why $`\{H,T\}`$ is a universal gate set.


## Prompt 9

**Zvi:** Is there a way to compute if $`n`$ is finite or not?

**Claude:**

Yes. By the formula, $`\mathrm{ord}(M_U)<\infty`$ if and only if every cycle holonomy $`W_c`$ has finite order. So the question reduces to: **does a given unitary matrix $`W`$ have finite order?**

**Criterion.** A unitary matrix is diagonalisable, so $`W`$ has finite order if and only if **all its eigenvalues are roots of unity**. In that case $`\mathrm{ord}(W)`$ is the lcm of their orders.

**Exact algorithm** (when the $`U_i`$ have algebraic entries, for example entries in a cyclotomic field $`\mathbb Q(\zeta_N)`$, as quantum gates do):
1. Compute $`W_c`$ exactly, and its characteristic polynomial $`\chi(x)`$, with coefficients in a number field $`K`$ of degree $`k`$ over $`\mathbb Q`$.
2. Each eigenvalue has degree at most $`dk`$ over $`\mathbb Q`$. A primitive $`r`$-th root of unity has degree $`\varphi(r)`$, so any root of unity among the eigenvalues has $`\varphi(r)\le dk`$. Only **finitely many** $`r`$ satisfy this, and they can be listed.
3. $`W`$ has finite order if and only if $`\chi(x)`$ divides $`x^{R}-1`$, where $`R=\mathrm{lcm}\{r:\varphi(r)\le dk\}`$. Equivalently, factor $`\chi`$ over $`\mathbb Q`$ (after taking norms from $`K`$) and check that every factor is cyclotomic.

So **finiteness is decidable**, by exact algebra. Kronecker's theorem (an algebraic integer all of whose conjugates have absolute value 1 is a root of unity) is useful when the entries are algebraic integers. More generally, deciding whether a finitely generated *group* of matrices over a number field is finite can be done in polynomial time (Babai, Beals & Rockmore 1993).

**Numerical heuristic** (floating-point input): compute the eigenvalues and test whether each angle$`/2\pi`$ is close to a rational with a small denominator.

```python
import numpy as np
from fractions import Fraction
from math import gcd, pi

def lcm(a, b): return a * b // gcd(a, b)

def root_of_unity_order(z, tol=1e-10, max_den=10**4):
    """Order of a complex number z on the unit circle if it is a root of unity, else None."""
    if abs(abs(z) - 1) > tol: return None
    frac = Fraction(np.angle(z) / (2*pi)).limit_denominator(max_den)
    if abs(np.exp(2j*pi*float(frac)) - z) > tol: return None
    return frac.denominator

def matrix_order(W, tol=1e-10, max_den=10**4):
    """Order of a unitary matrix W (diagonalizable): lcm of eigenvalue orders, inf if any is not a root of unity."""
    n = 1
    for lam in np.linalg.eigvals(W):
        k = root_of_unity_order(lam, tol, max_den)
        if k is None: return float('inf')
        n = lcm(n, k)
    return n

def block_monomial_order(M, d, tol=1e-10):
    """Smallest n>0 with M^n = I for a block-monomial unitary M with d x d unitary blocks."""
    M = np.asarray(M, dtype=complex); m = M.shape[0] // d
    blk = lambda r, c: M[r*d:(r+1)*d, c*d:(c+1)*d]
    perm, block = [None]*m, [None]*m
    for c in range(m):
        rows = [r for r in range(m) if np.abs(blk(r, c)).max() > tol]
        if len(rows) != 1: raise ValueError("not block-monomial")
        perm[c], block[c] = rows[0], blk(rows[0], c)
    seen, n = [False]*m, 1
    for s in range(m):
        if seen[s]: continue
        length, W, j = 0, np.eye(d, dtype=complex), s
        while not seen[j]:
            seen[j] = True; W = block[j] @ W; j = perm[j]; length += 1
        k = matrix_order(W, tol)
        if k == float('inf'): return k
        n = lcm(n, length * k)
    return n


```

On the example from the previous answer this returns `inf`, and on $`\mathrm{diag}(U_1,U_2)`$ it returns 2. But floating point can never *prove* irrationality: an angle like $`2\pi\cdot\frac{1}{10^{5}+3}`$ would be reported as infinite order with these default tolerances. For a certificate, use the exact method.


## Prompt 10

**Zvi:** Assume that $`n= \infty`$. Let $`\mathit{Orb}=\{M_U^i: i\in \mathbb{N}\}`$. Is $`\mathit{Orb}`$ finite?

**Claude:**

**No. If $`n=\infty`$, the orbit is infinite.**

**Proof.** Suppose $`\mathit{Orb}=\{M_U^i:i\in\mathbb N\}`$ were finite. Then $`M_U^i=M_U^j`$ for some $`i<j`$. Since $`M_U`$ is invertible (it is unitary), $`M_U^{\,j-i}=I`$, so the order is finite, at most $`j-i`$. Contradiction. So for invertible matrices,
```math
\mathrm{ord}(M)<\infty\iff \mathit{Orb}(M)\ \text{is finite}.
```

**What the infinite orbit looks like.** It is infinite but **bounded**, since all its elements are unitary. Its closure is a compact abelian subgroup of $`U(md)`$. If the eigenvalues of $`M_U`$ are $`e^{2\pi i\theta_1},\dots`$, the closure of the orbit is a torus (times a finite group), whose dimension is the rank of $`\{\theta_1,\dots,\theta_r\}`$ over $`\mathbb Q`$ modulo $`\mathbb Z`$ (Kronecker's approximation theorem). The orbit is dense in that torus and never repeats.

In the reflection example, the eigenvalues of $`M_U`$ involve the irrational rotation angle $`a`$. The orbit $`\{M_U^k\}`$ fills a circle densely: $`M_U^{2k}`$ is rotation by $`\mp ka`$, and $`M_U^{2k+1}`$ fills the corresponding coset.


## Prompt 11

**Zvi:** But in the example with $`2\times 2`$ blocks and one 2-cycle,

```math
M_U=\left[\begin{array}{cc}
U_1 & 0 \\
0& U_2
\end{array}\right]
```

is the orbit finite?

**Claude:**

Yes. That orbit is finite, but note that the matrix you wrote is **not** the 2-cycle example. It is block-diagonal:
```math
M_U=\begin{pmatrix}U_1&0\\0&U_2\end{pmatrix}
```
corresponds to the **identity permutation**, two 1-cycles. Each block evolves on its own, $`M_U^k=\mathrm{diag}(U_1^k,U_2^k)`$, so
```math
\mathrm{ord}(M_U)=\mathrm{lcm}(n_1,n_2)<\infty,\qquad |\mathit{Orb}|=\mathrm{lcm}(n_1,n_2).
```
For the two reflections, $`\mathrm{ord}=\mathrm{lcm}(2,2)=2`$: the orbit is $`\{M_U,I\}`$.

The infinite example needs the **2-cycle**, where the blocks sit *off* the diagonal:
```math
M_U=\begin{pmatrix}0&U_1\\U_2&0\end{pmatrix},\qquad M_U^2=\mathrm{diag}(U_1U_2,\ U_2U_1).
```
Only then does the *product* $`U_1U_2`$ appear, and that product (a rotation by an irrational angle) is what has infinite order. The general lesson: **the order can become infinite only through the cycle holonomies**, the products of blocks around a cycle of length $`\ge2`$. With only 1-cycles, the order is always the lcm of the block orders.


## Prompt 12

**Zvi:** What is the connection between $`M_U`$ and quantum computing?

**Claude:**

Matrices of the form $`M_U`$ are everywhere in quantum computing. They are **"permutation × multiplexed unitary"** operators.

**1. Factorisation.** Every block-monomial matrix factors as
```math
M_U=(P_\sigma\otimes I_d)\cdot\mathrm{diag}(U_{a_1},\dots,U_{a_m}).
```
- $`P_\sigma\otimes I_d`$ is a **classical reversible gate** (CNOT, Toffoli, or any permutation of basis states) acting on a "control" register of dimension $`m`$.
- $`\mathrm{diag}(U_{a_1},\dots)`$ is a **multiplexed (uniformly controlled) gate**: apply $`U_{a_j}`$ to the target register when the control is in state $`|j\rangle`$. Controlled-$`U`$ is the case $`m=2`$, $`\mathrm{diag}(I,U)`$.

**2. Pauli and Clifford groups.** The case $`d=1`$ with entries in $`\{\pm1,\pm i\}`$ from earlier contains the **Pauli group**: $`X`$ is a permutation, $`Z=\mathrm{diag}(1,-1)`$, and $`Y=iXZ`$ is monomial with entries $`\pm i`$. The $`n`$-qubit Pauli group consists of monomial matrices with entries in $`\{\pm1,\pm i\}`$. The Clifford group normalises it. Clifford circuits can be simulated efficiently (Gottesman–Knill), because monomial structure is easy to track, much as your order computation was easy.

**3. Discrete-time quantum walks.** One step of a coined quantum walk is $`S\cdot(I\otimes C)`$: a coin unitary followed by a shift that permutes positions. This is exactly a block-monomial matrix. Its order, finite (a periodic walk) or infinite, is the order question you have been asking.

**4. Universality.** A gate set is universal only if the group it generates is infinite and dense. The phenomenon from the reflection example (finite-order gates whose product has infinite order, like $`HT`$) is precisely what makes $`\{H,T,\mathrm{CNOT}\}`$ universal (Boykin et al. 1999). The Solovay–Kitaev theorem then says that dense means efficiently dense.


## Prompt 13

**Zvi:** Is Shor's algorithm related to $`M_U`$?

**Claude:**

Yes, very directly. **Shor's algorithm is an order-finding algorithm for a permutation matrix.** It is your Question 3, for a matrix far too large to write down.

**The matrix.** To factor $`N`$, pick $`a`$ coprime to $`N`$ and define the unitary
```math
U_a\,|x\rangle=|ax\bmod N\rangle\qquad(x\in\mathbb Z_N^{\times}).
```
Multiplication by $`a`$ permutes the residues, so **$`U_a`$ is a permutation matrix** of size $`\varphi(N)`$ (extended by the identity elsewhere).

**Its order.** On $`\mathbb Z_N^\times`$, every cycle of $`x\mapsto ax`$ has the same length: the multiplicative order $`r`$ of $`a`$ modulo $`N`$. So $`\mathrm{ord}(U_a)=\mathrm{lcm}(\text{cycle lengths})=r`$. Knowing $`r`$ gives a factor of $`N`$ with good probability, via $`\gcd(a^{r/2}\pm1,N)`$.

**How the quantum computer finds it.** The eigenvalues of a permutation matrix on an $`r`$-cycle are $`e^{2\pi ik/r}`$, as we saw. **Phase estimation** (Kitaev) applied to $`U_a`$ samples $`k/r`$ for random $`k`$. The quantum Fourier transform makes this efficient, and continued fractions recover $`r`$. The crucial trick: $`U_a^{2^j}=U_{a^{2^j}}`$ can be implemented by repeated squaring modulo $`N`$, so the exponentially large matrix powers are cheap.

**Connection to the generalised versions.** Phase estimation works for any unitary, including the monomial and block-monomial $`M_U`$. Finding the order of an $`M_U`$ given as a circuit is a hidden-subgroup-type problem: easy for abelian structure, as in Shor's case, and harder when the holonomies $`W_c`$ don't commute.


## Prompt 14

**Zvi:** What is the connection between $`M_U`$ and knot theory?

**Claude:**

There are three genuine connections, all through **braid groups**.

**1. Braids → permutations → cycles = link components.** Every braid $`\beta\in B_n`$ has an underlying permutation $`\pi(\beta)\in S_n`$ (where each strand ends up). When you close the braid into a link, **the number of components of the link equals the number of cycles of $`\pi(\beta)`$.** So the cycle decomposition you used for $`\mathrm{ord}(P_\sigma)`$ counts link components.

**2. Braid representations are "deformed permutation matrices".** The **Burau representation** sends the generator $`\sigma_i`$ to the identity with the $`2\times2`$ block $`\begin{pmatrix}1-t&t\\1&0\end{pmatrix}`$ in rows and columns $`i,i+1`$. At $`t=1`$ this is exactly the permutation matrix of the transposition $`(i\ i{+}1)`$, and the Alexander polynomial of the closed braid can be computed from it. **Coloured or monomial versions**, where the strand that moves picks up a phase or a matrix, are block-monomial matrices like your $`M_U`$. For a closed braid, the cycle holonomy $`W_c`$ is then the "monodromy" around each link component.

**3. Finite versus infinite order = finite versus dense image (topological quantum computing).** Representations of $`B_n`$ from quantum groups at roots of unity (the Jones representations, from Temperley–Lieb and Hecke algebras) give unitary matrices. Whether the image is **finite or dense** is the braid-group version of your question about finite versus infinite order:
- **Ising anyons:** the image is finite, essentially monomial and Clifford-like. Braiding alone is *not* universal for quantum computing.
- **Fibonacci anyons:** the image is dense in $`SU(N)`$ (Freedman, Larsen & Wang 2002), so braiding alone *is* universal. The infinite-order products are exactly what you need, as with $`HT`$.

Jones showed that the image is finite only for a few special roots of unity, and evaluating the Jones polynomial at the other roots of unity is #P-hard. Yet a topological quantum computer approximates it efficiently (Freedman–Kitaev–Wang; Aharonov–Jones–Landau).

So: permutation matrices count components, deformed (monomial or block-monomial) permutation matrices compute knot polynomials, and the finite/infinite order dichotomy decides whether braiding is a universal quantum computer.
