# Cayley–Hamilton Theorem

*Algebra — Cayley–Hamilton Theorem*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the Cayley–Hamilton theorem?

**Claude:**

The Cayley–Hamilton theorem says that every square matrix satisfies its own characteristic equation.

**Statement.** Let $`A`$ be an $`n\times n`$ matrix over a commutative ring (for example, real or complex numbers), with characteristic polynomial
```math
p(\lambda)=\det(\lambda I-A)=\lambda^n+c_{n-1}\lambda^{n-1}+\cdots+c_1\lambda+c_0 .
```
Then
```math
p(A)=A^n+c_{n-1}A^{n-1}+\cdots+c_1A+c_0I=0 .
```

**Example.** For $`A=\begin{pmatrix}a&b\\c&d\end{pmatrix}`$, $`p(\lambda)=\lambda^2-(a+d)\lambda+(ad-bc)`$, and indeed
```math
A^2-(\mathrm{tr}\,A)A+(\det A)I=0 .
```

**Why it's true (a sketch).** For diagonalizable $`A=PDP^{-1}`$, $`p(A)=P\,p(D)\,P^{-1}`$, and $`p(D)`$ is diagonal with entries $`p(\lambda_i)=0`$. Since diagonalizable matrices are dense (over $`\mathbb{C}`$), and $`p(A)`$ depends continuously on $`A`$, it holds for all matrices. A purely algebraic proof uses the adjugate: $`(\lambda I-A)\,\mathrm{adj}(\lambda I-A)=p(\lambda)I`$, and comparing coefficients of powers of $`\lambda`$ gives $`p(A)=0`$. (The tempting "proof" $`p(A)=\det(AI-A)=\det0=0`$ is wrong, because it substitutes a matrix into a determinant of matrices.)

**Consequences**
- Every power $`A^m`$ with $`m\ge n`$ is a linear combination of $`I,A,\dots,A^{n-1}`$.
- If $`\det A\ne0`$, then $`A^{-1}=-\frac{1}{c_0}\big(A^{n-1}+c_{n-1}A^{n-2}+\cdots+c_1I\big)`$.
- The minimal polynomial of $`A`$ divides $`p`$.


## Prompt 2

**Zvi:** Suppose I have a square matrix $`A`$ of real numbers, and I wish to compute a formula for the general powers of $`A`$, i.e., we wish to compute

```math
A^n
```

for general $`n\in \mathbb{R}`$ if it exists. Can you explain how to do it and what the relationship is with the Cayley–Hamilton theorem?

**Claude:**

Yes. For integer $`n`$ the Cayley–Hamilton theorem reduces the problem to a finite computation; for non-integer $`n`$, you need a definition of $`A^n`$, which exists under conditions on the eigenvalues.

**Integer powers via Cayley–Hamilton.** Since $`p(A)=0`$, every power $`A^n`$ is a polynomial in $`A`$ of degree less than $`k`$ (the size of $`A`$):
```math
A^n=\sum_{j=0}^{k-1}c_j(n)\,A^j .
```
To find the $`c_j(n)`$: divide $`\lambda^n`$ by $`p(\lambda)`$, $`\lambda^n=q(\lambda)p(\lambda)+r(\lambda)`$, and then $`A^n=r(A)`$. If $`p`$ has distinct roots $`\lambda_1,\dots,\lambda_k`$, the remainder is determined by interpolation: $`r(\lambda_i)=\lambda_i^n`$, so (Lagrange–Sylvester)
```math
A^n=\sum_{i=1}^{k}\lambda_i^n\prod_{j\ne i}\frac{A-\lambda_jI}{\lambda_i-\lambda_j}.
```
With repeated eigenvalues, the interpolation conditions include derivatives, $`r^{(m)}(\lambda_i)=\frac{d^m}{d\lambda^m}\lambda^n\big|_{\lambda_i}`$, which produce terms like $`n\lambda_i^{n-1}`$.

**Real (non-integer) powers.** The same formula defines $`A^n`$ for real $`n`$, *provided* $`\lambda_i^n`$ is defined, which needs a choice of logarithm: $`\lambda^n=e^{n\log\lambda}`$. The standard choice is the *principal power*: if $`A`$ has no eigenvalues on the closed negative real axis $`(-\infty,0]`$, then
```math
A^n=e^{n\log A},
```
using the principal matrix logarithm, is well defined, real if $`A`$ is real, and satisfies $`A^{n}A^{m}=A^{n+m}`$. Then the Sylvester formula above, with principal powers $`\lambda_i^n`$, computes it.

**When it fails.** If $`A`$ has a negative eigenvalue, a real $`A^{1/2}`$ may not exist (for example, $`A=-1`$ as a $`1\times1`$ matrix). If $`A`$ is singular, $`A^n`$ for $`n<0`$ doesn't exist. Non-diagonalizable matrices need the derivative conditions.

**The relationship with Cayley–Hamilton:** it guarantees that any analytic function of $`A`$, including $`A^n`$, is a polynomial in $`A`$ of degree less than $`k`$, with coefficients determined by the values (and derivatives) of the function at the eigenvalues. Higham's *Functions of Matrices* (2008) treats this systematically.


## Prompt 3

**Zvi:** So, if I have a linear recurrence $`V_n=A V_{n-1}`$, where

```math
V_n=(v_{1,n},\dots,v_{k,n})
```

and $`A`$ is a $`k\times k`$ matrix, then we can use the Cayley–Hamilton theorem to solve the recurrence.

**Claude:**

Yes, exactly. The recurrence $`V_n=AV_{n-1}`$ has the solution $`V_n=A^nV_0`$, and Cayley–Hamilton gives $`A^n`$ in closed form.

**Two equivalent ways**
1. **Through $`A^n`$:** compute $`A^n=\sum_{j=0}^{k-1}c_j(n)A^j`$ as in the previous answer, then $`V_n=\sum_jc_j(n)A^jV_0`$.
2. **Through a scalar recurrence:** Cayley–Hamilton says $`A^k+c_{k-1}A^{k-1}+\cdots+c_0I=0`$. Multiplying by $`A^{n-k}V_0`$:
   ```math
   V_n+c_{k-1}V_{n-1}+\cdots+c_0V_{n-k}=0 .
   ```
   So *each coordinate* $`v_{i,n}`$ satisfies the same scalar linear recurrence of order $`k`$, with the characteristic polynomial of $`A`$. Its solution is $`v_{i,n}=\sum_j\beta_{ij}\lambda_j^n`$ (for distinct eigenvalues), with constants fixed by $`V_0,AV_0,\dots,A^{k-1}V_0`$.

**Example.** The Fibonacci recurrence in vector form: $`\binom{F_{n+1}}{F_n}=\begin{pmatrix}1&1\\1&0\end{pmatrix}\binom{F_n}{F_{n-1}}`$. The characteristic polynomial is $`\lambda^2-\lambda-1`$, so each coordinate satisfies $`F_{n+1}=F_n+F_{n-1}`$, and $`F_n=\frac{\varphi^n-\psi^n}{\sqrt5}`$.

So Cayley–Hamilton decouples a vector recurrence into scalar recurrences of the same order, all sharing the characteristic polynomial of $`A`$.

![A spiral of points winding inwards from an orange starting square.](fig/algebra-cayley-hamilton-theorem-p03-1.svg)

*Figure 1. Iterating a 2 × 2 linear recurrence. Because A satisfies its characteristic polynomial A² = tr(A)A − det(A)I (Cayley–Hamilton; the residual printed is rounding error), every coordinate of Vₙ obeys the scalar recurrence xₙ = tr(A)xₙ₋₁ − det(A)xₙ₋₂; complex eigenvalues of modulus below 1 give this inward spiral.*


## Prompt 4

**Zvi:** Now I'd like to solve the recurrence

```math
V_n=A V_{n-1}+B V_{n-2}
```

So the  Cayley–Hamilton theorem does not exactly fit. We need to extend it. Can you do that?

**Claude:**

Yes. The standard way is to reduce the second-order matrix recurrence to a first-order one of double size, and then the extension of Cayley–Hamilton follows.

**Reduction.** Let $`W_n=\binom{V_n}{V_{n-1}}\in\mathbb{R}^{2k}`$. Then
```math
W_n=\underbrace{\begin{pmatrix}A&B\\I&0\end{pmatrix}}_{M}W_{n-1},
```
a first-order recurrence with the $`2k\times2k`$ **block companion matrix** $`M`$. So $`W_n=M^nW_1`$.

**The characteristic polynomial of $`M`$.** Using block elimination (Schur complement),
```math
\det(\lambda I_{2k}-M)=\det\begin{pmatrix}\lambda I-A&-B\\-I&\lambda I\end{pmatrix}=\det\big(\lambda^2I-\lambda A-B\big).
```
This is the determinant of the **matrix polynomial** $`P(\lambda)=\lambda^2I-\lambda A-B`$, a scalar polynomial of degree $`2k`$.

**Extended Cayley–Hamilton.** Applying Cayley–Hamilton to $`M`$: if $`\det P(\lambda)=\lambda^{2k}+d_{2k-1}\lambda^{2k-1}+\cdots+d_0`$, then $`M^{2k}+\cdots+d_0I=0`$, and so each coordinate of $`V_n`$ satisfies the scalar recurrence
```math
v_{i,n}+d_{2k-1}v_{i,n-1}+\cdots+d_0v_{i,n-2k}=0 .
```
The solutions are combinations of $`\lambda^n`$ for the $`2k`$ roots of $`\det P(\lambda)=0`$ (with polynomial factors for repeated roots).

**Eigenvectors.** If $`P(\lambda)v=0`$ (so $`v\in\ker P(\lambda)`$), then $`V_n=\lambda^nv`$ solves the recurrence: $`\lambda^nv=A\lambda^{n-1}v+B\lambda^{n-2}v`$ is equivalent to $`P(\lambda)v=0`$. So the "eigenvalues" of the recurrence are the roots of $`\det(\lambda^2I-\lambda A-B)`$.


## Prompt 5

**Zvi:** Can you give a reference for this extension?

**Claude:**

The standard reference is the theory of **matrix polynomials** (also called $`\lambda`$-matrices):

- I. Gohberg, P. Lancaster and L. Rodman, *Matrix Polynomials* (Academic Press, 1982; reprinted by SIAM in its Classics series, 2009). It treats linearization by companion matrices, spectral theory, and solutions of higher-order linear difference and differential equations with matrix coefficients.
- P. Lancaster, *Lambda-Matrices and Vibrating Systems* (Pergamon, 1966), the classical source for applications to mechanical vibrations ($`M\ddot x+C\dot x+Kx=0`$).
- F. Tisseur and K. Meerbergen, "The Quadratic Eigenvalue Problem", *SIAM Review* 43(2), 2001, a survey of the quadratic case $`\det(\lambda^2M+\lambda C+K)=0`$, with many applications.

The key result I used, $`\det(\lambda I-M)=\det P(\lambda)`$ for the block companion matrix, is the "linearization" theorem in Gohberg–Lancaster–Rodman.


## Prompt 6

**Zvi:** Can you extend it to a general case?

```math
V_n=A_1 V_{n-1}+A_2 V_{n-2}+...+A_r V_{n-r}
```


**Claude:**

Yes. For $`V_n=A_1V_{n-1}+A_2V_{n-2}+\cdots+A_rV_{n-r}`$ with $`k\times k`$ matrices $`A_j`$:

**Linearization.** Let $`W_n=(V_n,V_{n-1},\dots,V_{n-r+1})^T\in\mathbb{R}^{rk}`$. Then $`W_n=MW_{n-1}`$ with the block companion matrix
```math
M=\begin{pmatrix}A_1&A_2&\cdots&A_{r-1}&A_r\\I&0&\cdots&0&0\\0&I&\cdots&0&0\\\vdots&&\ddots&&\vdots\\0&0&\cdots&I&0\end{pmatrix}\in\mathbb{R}^{rk\times rk}.
```

**Characteristic polynomial.**
```math
\det(\lambda I-M)=\det\Big(\lambda^rI-\sum_{j=1}^r\lambda^{r-j}A_j\Big)=:\det P(\lambda),
```
a polynomial of degree $`rk`$.

**Generalized Cayley–Hamilton.** $`M`$ satisfies $`\det P(M)=0`$ (as a scalar polynomial evaluated at $`M`$), so each coordinate of $`V_n`$ satisfies the scalar recurrence of order $`rk`$ whose characteristic polynomial is $`\det P(\lambda)`$.

**Explicit solution.** For each root $`\lambda`$ of $`\det P(\lambda)`$ and $`v\in\ker P(\lambda)`$, $`V_n=\lambda^nv`$ is a solution. If there are $`rk`$ such independent solutions (the generic case, with distinct roots), the general solution is
```math
V_n=\sum_{i=1}^{rk}\gamma_i\,\lambda_i^n\,v_i,
```
with the $`\gamma_i`$ determined by the $`r`$ initial vectors $`V_0,\dots,V_{r-1}`$. With repeated roots, Jordan chains of $`P`$ give solutions with polynomial factors $`n^m\lambda^n`$.

**A related identity.** There's also a matrix-valued Cayley–Hamilton theorem for the polynomial $`P`$ itself: $`M`$ satisfies the *matrix* equation $`M^r-\sum_jA_j'M^{r-j}=0`$ in a suitable block sense, and the theory of "solvents" (matrices $`S`$ with $`S^r-\sum_jA_jS^{r-j}=0`$) gives factorizations $`P(\lambda)=Q(\lambda)(\lambda I-S)`$. That's the matrix analogue of factoring out a root.


## Prompt 7

**Zvi:** Will the following reduction work?

```math
p(x)=\det(x^r I -\sum_{j=1}^{r} A_{j} x^{r-j})
```

then find the roots of $`p(x)=0`$?

**Claude:**

Yes, that's exactly the right reduction, and it works because of the linearization identity.

1. Form $`p(x)=\det\big(x^rI-\sum_{j=1}^rA_jx^{r-j}\big)`$, a scalar polynomial of degree $`rk`$.
2. Find its roots $`\lambda_1,\dots,\lambda_{rk}`$.
3. For each root, find $`v_i\in\ker P(\lambda_i)`$, where $`P(x)=x^rI-\sum_jA_jx^{r-j}`$.
4. The general solution is $`V_n=\sum_i\gamma_i\lambda_i^nv_i`$, with $`\gamma_i`$ from the initial conditions.

**Why it works.** $`p(x)`$ is the characteristic polynomial of the block companion matrix $`M`$, and its roots are the eigenvalues of $`M`$.

**Cautions**
1. **Repeated roots** need extra solutions of the form $`n^m\lambda^n`$, from Jordan chains of $`P`$. Repeated roots are more common for matrix polynomials than one might expect, because of structure (for example, symmetric coefficient matrices).
2. **Singular leading coefficient.** If the recurrence were $`A_0V_n=\sum A_jV_{n-j}`$ with $`A_0`$ singular, $`p`$ would have degree less than $`rk`$, with "infinite eigenvalues". In your form the leading coefficient is $`I`$, so this doesn't arise.
3. **Numerics.** Computing roots of $`\det P(x)`$ by expanding the determinant into coefficients is numerically unstable for large $`rk`$. It's better to compute the eigenvalues of $`M`$ directly with a QR-type algorithm.


## Prompt 8

**Zvi:** Solving systems of differential equations and solving systems of recursive equations use the same ideas. Can you translate the general Cayley–Hamilton theorem  
```math
p(x)=\det(x^r I -\sum_{j=1}^{r} A_{j} x^{r-j})
```

to the area of solving linear systems of differential equations?

**Claude:**

Yes. The translation is direct: replace the shift $`V_n\mapsto V_{n+1}`$ by differentiation $`x\mapsto\dot x`$, and powers $`\lambda^n`$ by exponentials $`e^{\lambda t}`$.

**The system.** An $`r`$-th order linear system of ODEs with constant matrix coefficients:
```math
x^{(r)}(t)=A_1x^{(r-1)}(t)+A_2x^{(r-2)}(t)+\cdots+A_rx(t),\qquad x(t)\in\mathbb{R}^k .
```

**Linearization.** Let $`y=(x^{(r-1)},\dots,\dot x,x)^T\in\mathbb{R}^{rk}`$. Then $`\dot y=My`$ with the same block companion matrix $`M`$ as before, and $`y(t)=e^{Mt}y(0)`$.

**Characteristic polynomial.** Trying $`x(t)=e^{\lambda t}v`$:
```math
\lambda^re^{\lambda t}v=\sum_jA_j\lambda^{r-j}e^{\lambda t}v\iff P(\lambda)v=0,\qquad P(\lambda)=\lambda^rI-\sum_{j=1}^rA_j\lambda^{r-j},
```
and $`\det P(\lambda)=\det(\lambda I-M)`$, the same polynomial as for the recurrence.

**General solution** (distinct roots):
```math
x(t)=\sum_{i=1}^{rk}\gamma_i\,e^{\lambda_it}\,v_i,
```
with $`v_i\in\ker P(\lambda_i)`$, and terms $`t^me^{\lambda t}`$ for repeated roots.

**Cayley–Hamilton for the exponential.** Since $`\det P(M)=0`$, the exponential $`e^{Mt}`$ is a polynomial in $`M`$ of degree less than $`rk`$ with coefficients $`c_j(t)`$ determined by $`e^{\lambda_it}`$ at the eigenvalues, exactly as $`M^n`$ was for the recurrence.

**The dictionary**

| Recurrences | Differential equations |
|---|---|
| shift $`V_n\mapsto V_{n+1}`$ | derivative $`x\mapsto\dot x`$ |
| $`V_n=M^nV_0`$ | $`y(t)=e^{Mt}y(0)`$ |
| solutions $`\lambda^nv`$ | solutions $`e^{\lambda t}v`$ |
| stability: $`\|\lambda_i\|<1`$ | stability: $`\mathrm{Re}\,\lambda_i<0`$ |
| $`z`$-transform | Laplace transform |

The example from mechanics is $`M\ddot x+C\dot x+Kx=0`$ (mass, damping, stiffness), with $`P(\lambda)=\lambda^2M+\lambda C+K`$, the quadratic eigenvalue problem.


## Prompt 9

**Zvi:** What are the eigenvalues and eigenvectors of $`M`$?

**Claude:**

For the block companion matrix
```math
M=\begin{pmatrix}A_1&A_2&\cdots&A_r\\I&0&\cdots&0\\&\ddots&&\vdots\\0&\cdots&I&0\end{pmatrix},
```
**eigenvalues:** the $`rk`$ roots (with multiplicity) of
```math
\det P(\lambda)=\det\Big(\lambda^rI-\sum_{j=1}^r\lambda^{r-j}A_j\Big)=0 .
```

**Eigenvectors:** for each eigenvalue $`\lambda`$ and each $`v\in\ker P(\lambda)`$, the vector
```math
w=\begin{pmatrix}\lambda^{r-1}v\\\lambda^{r-2}v\\\vdots\\\lambda v\\v\end{pmatrix}
```
is an eigenvector: $`Mw=\lambda w`$. To check, the block rows $`2,\dots,r`$ of $`Mw`$ just shift the components ($`\lambda^{r-j}v\mapsto\lambda^{r-j+1}v`$), and the first block row gives $`\sum_jA_j\lambda^{r-j}v=\lambda^rv`$, which is exactly $`P(\lambda)v=0`$.

**Geometric multiplicity.** The eigenspace of $`M`$ for $`\lambda`$ has the same dimension as $`\ker P(\lambda)`$, at most $`k`$. So $`M`$ can have eigenvalues of geometric multiplicity up to $`k`$, which an ordinary $`rk\times rk`$ companion matrix of a scalar polynomial can't (its eigenspaces are always one-dimensional).

**Left eigenvectors** have a similar structure, built from $`u\in\ker P(\lambda)^T`$, and they're used to compute the coefficients $`\gamma_i`$ from initial conditions.


## Prompt 10

**Zvi:** The kernel for ordinary differential equations is $`e^{At}`$, while the kernel for solving recursive equations is $`A^n`$. I'd like to know what happens if I use the kernel

```math
\frac{1}{1-A}= \sum_{n=0}^{\infty} A^n
```


**Claude:**

The series $`\sum_{n=0}^\infty A^n=(I-A)^{-1}`$ is the **resolvent**, or the generating function of the powers of $`A`$. It plays a different role from the two kernels you mention: instead of evolving a solution forward one step or one time unit, it sums the whole future.

**Convergence.** The Neumann series converges iff the spectral radius satisfies $`\rho(A)<1`$. Then $`(I-A)^{-1}=\sum_nA^n`$.

**What it computes.** For the recurrence $`V_n=AV_{n-1}`$,
```math
\sum_{n=0}^{\infty}V_n=\sum_nA^nV_0=(I-A)^{-1}V_0,
```
the total accumulated over all time. Examples:
- *Markov chains:* for the transient part $`Q`$ of a chain, $`N=(I-Q)^{-1}`$ is the fundamental matrix: $`N_{ij}`$ is the expected number of visits to $`j`$ starting from $`i`$ before absorption.
- *Economics:* in Leontief's input–output model, $`(I-A)^{-1}`$ gives the total production needed to satisfy final demand, including all indirect requirements.
- *Graphs:* for an adjacency matrix $`A`$ and small $`t`$, $`\sum_nt^nA^n=(I-tA)^{-1}`$ counts walks of all lengths weighted by $`t^{\text{length}}`$; this is Katz centrality.

**With a parameter.** The more flexible object is $`(I-zA)^{-1}=\sum_nz^nA^n`$, the generating function of the sequence $`A^n`$. Its poles are at $`z=1/\lambda_i`$, so the generating function encodes the eigenvalues, and partial fractions recover $`A^n`$.

**Relation to the other kernels.** All three are functions of $`A`$: $`A^n`$ (discrete time), $`e^{tA}`$ (continuous time), and $`(I-zA)^{-1}`$, which is the $`z`$-transform of the first and, via $`(sI-A)^{-1}=\int_0^\infty e^{-st}e^{tA}\,dt`$, the Laplace transform of the second.


## Prompt 11

**Zvi:** So the kernel

```math
\frac{1}{1-A}= \sum_{n=0}^{\infty} A^n
```

allows us to write recursive equations on the tail of the sequence?

**Claude:**

Yes. The tail of the sequence satisfies simple recursive relations, and the resolvent computes it.

**Tail sums.** Define $`T_n=\sum_{m=n}^{\infty}V_m`$. With $`V_m=A^mV_0`$ and $`\rho(A)<1`$:
```math
T_n=\sum_{m\ge n}A^mV_0=A^n(I-A)^{-1}V_0 .
```

**Recursive relations for the tail**
1. $`T_n=V_n+T_{n+1}`$ (by definition), so $`V_n=T_n-T_{n+1}`$: the sequence is the backward difference of its tail.
2. $`T_n=AT_{n-1}`$: the tail satisfies the *same* recurrence as the sequence, because $`(I-A)^{-1}`$ commutes with $`A`$.
3. $`(I-A)T_n=V_n`$: each term of the sequence is obtained from the tail by applying $`I-A`$.

**Interpretation.** The resolvent turns a "forward" recursion into a statement about the remaining future. That's the mathematics behind discounted sums in economics ($`\sum\beta^tu_t`$), expected future rewards in reinforcement learning (the Bellman equation $`V=R+\gamma PV`$, solved by $`V=(I-\gamma P)^{-1}R`$), and absorbing Markov chains (expected remaining visits).

**In the generating-function picture,** if $`G(z)=\sum_nV_nz^n=(I-zA)^{-1}V_0`$, then the tail sums are coefficients of $`\frac{G(1)-zG(z)}{1-z}`$, so the tail is encoded by evaluating the generating function at $`z=1`$, where it converges if $`\rho(A)<1`$.


## Prompt 12

**Zvi:** Is the kernel

```math
\frac{1}{1-A}= \sum_{n=0}^{\infty} A^n
```

related to hyperbolic geometry?

**Claude:**

There are real connections, through the kernel $`\frac{1}{1-z\bar w}`$ and its square, but "hyperbolic" means several different things here, so let me separate them.

**1. Reproducing kernels on the disk and hyperbolic geometry.** On the unit disk $`\mathbb{D}`$:
- the **Szegő kernel** of the Hardy space $`H^2`$ is $`S(z,w)=\frac{1}{1-z\bar w}=\sum_n z^n\bar w^n`$, your series with $`A=z\bar w`$;
- the **Bergman kernel** of the Bergman space $`A^2`$ is $`K(z,w)=\frac{1}{\pi(1-z\bar w)^2}`$.

The Bergman kernel on the diagonal gives the hyperbolic metric: the Bergman metric $`ds^2=\partial\bar\partial\log K(z,z)`$ is, up to a constant factor, the Poincaré metric $`\frac{4|dz|^2}{(1-|z|^2)^2}`$, whose geodesics are the arcs orthogonal to the boundary circle. So $`\frac{1}{1-z\bar w}`$ and its square are directly tied to hyperbolic geometry of the disk. And your next suggestion, the kernel $`\frac{1}{(1-A)^2}`$, is the Bergman-type kernel.

**2. Möbius transformations.** The map $`z\mapsto\frac1{1-z}`$ is a Möbius transformation of order 3 ($`z\mapsto\frac1{1-z}\mapsto1-\frac1z\mapsto z`$), an elliptic element of $`PSL(2,\mathbb{Z})`$, the modular group, which acts by isometries on the hyperbolic plane.

**3. "Hyperbolic" in dynamics.** A linear map $`A`$ is called hyperbolic if it has no eigenvalues on the unit circle. Then the space splits into stable and unstable subspaces, and $`(I-A)^{-1}`$ exists (since 1 isn't an eigenvalue). But for the series $`\sum A^n`$ to converge we need all eigenvalues inside the circle, which is the purely contracting case, a special hyperbolic case.

**4. Hyperbolic matrices in $`SL(2,\mathbb{R})`$**, with $`|\mathrm{tr}|>2`$, correspond to hyperbolic isometries of the hyperbolic plane (translations along a geodesic).

So the strongest connection is the first: the geometric series kernel is the Szegő kernel of the disk, and its square, the Bergman kernel, defines the hyperbolic metric.


## Prompt 13

**Zvi:** What does a hyperbolic differential equation look like?

**Claude:**

A hyperbolic differential equation is a partial differential equation whose solutions propagate along characteristics at finite speed, like waves. The model is the **wave equation**:
```math
\frac{\partial^2u}{\partial t^2}=c^2\Big(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}+\frac{\partial^2u}{\partial z^2}\Big).
```

**Classification of second-order equations in two variables.** For $`a\,u_{xx}+2b\,u_{xy}+c\,u_{yy}+\cdots=0`$, the equation is
- *hyperbolic* if $`b^2-ac>0`$ (wave equation $`u_{tt}-u_{xx}=0`$),
- *parabolic* if $`b^2-ac=0`$ (heat equation $`u_t=u_{xx}`$),
- *elliptic* if $`b^2-ac<0`$ (Laplace equation $`u_{xx}+u_{yy}=0`$).
The names come from the conic sections $`ax^2+2bxy+cy^2=1`$.

**First-order hyperbolic systems.** $`u_t+Au_x=0`$, with $`u\in\mathbb{R}^k`$, is hyperbolic if $`A`$ is diagonalizable with real eigenvalues. Diagonalizing, it decouples into transport equations $`w_t+\lambda_iw_x=0`$, each moving at speed $`\lambda_i`$. The Euler equations of gas dynamics, Maxwell's equations and shallow-water equations are hyperbolic systems.

**Properties**
- *Finite propagation speed:* a disturbance travels at most at the fastest characteristic speed.
- *Well-posed initial-value problem:* data on $`t=0`$ determines the solution.
- *Singularities propagate:* discontinuities travel along characteristics (and, for nonlinear systems, shocks form).

**Connection to the kernels.** For $`u_t+Au_x=0`$, a Fourier transform in $`x`$ gives $`\hat u_t=-ikA\hat u`$, so $`\hat u(t)=e^{-ikAt}\hat u(0)`$: the ODE kernel $`e^{At}`$ again, with real eigenvalues of $`A`$ giving pure oscillations (no growth or decay), which is the algebraic signature of hyperbolicity.


## Prompt 14

**Zvi:** So if the recurrence contains polynomials in $`n`$, can we work with the kernels

```math
\frac{\partial\frac{1}{1-A}}{\partial A } = \sum_{n=0}^{\infty} n A^{n-1} = \frac{1}{(1-A)^2}
```


**Claude:**

Yes. Derivatives of the resolvent generate exactly the powers multiplied by polynomials in $`n`$, which is what recurrences with polynomial terms require.

**The derivative kernels.**
```math
\frac{1}{(1-A)^2}=\sum_{n\ge0}(n+1)A^n,\qquad
\frac{1}{(1-A)^{m+1}}=\sum_{n\ge0}\binom{n+m}{m}A^n .
```
Since $`\binom{n+m}{m}`$ is a polynomial in $`n`$ of degree $`m`$, and the polynomials $`\binom{n+m}{m}`$ for $`m=0,1,2,\dots`$ form a basis of all polynomials in $`n`$, any sum $`\sum_nq(n)A^n`$ with $`q`$ a polynomial is a linear combination of these kernels. (These are the same binomial coefficients as in the iterated sums: summing a sequence $`m`$ times corresponds to multiplying its generating function by $`\frac1{(1-z)^m}`$.)

**Where they're used**
1. **Non-homogeneous recurrences with polynomial forcing:** $`V_n=AV_{n-1}+q(n)F`$. The generating function is $`G(z)=(I-zA)^{-1}\big(V_0+\sum_nq(n)z^nF\big)`$, and $`\sum_nq(n)z^n`$ is a combination of $`\frac{1}{(1-z)^{m+1}}`$. Partial fractions then give $`V_n`$ as a combination of $`\lambda_i^n`$ and polynomials in $`n`$.
2. **Repeated eigenvalues:** when $`A`$ has a Jordan block, $`A^n`$ contains terms $`\binom{n}{m}\lambda^{n-m}`$, which correspond to higher-order poles $`\frac{1}{(1-z\lambda)^{m+1}}`$ of the generating function.
3. **Moments of visit counts:** in Markov chains, $`(I-Q)^{-2}`$ gives second moments of the number of steps before absorption.

So the kernels $`(1-A)^{-m-1}`$ handle polynomials in $`n`$ in the *forcing* or in the *solution*. But they don't handle polynomial *coefficients* multiplying the matrices, which is your next question and a genuinely different problem.


## Prompt 15

**Zvi:** What about the following case?

```math
V_n=P_1(n)A_1 V_{n-1}+P_2(n)A_2 V_{n-2}+...+P_r(n)A_r V_{n-r}
```


**Claude:**

This is a genuine step up: with polynomial coefficients $`P_j(n)`$, the recurrence is no longer translation-invariant in $`n`$, so the methods based on $`A^n`$ and eigenvalues no longer apply directly.

**What changes**
- There's no fixed companion matrix: the linearization gives $`W_n=M(n)W_{n-1}`$ with $`n`$-dependent $`M(n)`$, and the solution is the ordered product $`W_n=M(n)M(n-1)\cdots M(1)W_0`$, which has no simple closed form in general, because the $`M(n)`$ don't commute.
- Even scalar examples show the difference: $`v_n=nv_{n-1}`$ gives $`v_n=n!\,v_0`$, growing faster than any $`\lambda^n`$; $`v_n=\frac1nv_{n-1}`$ gives $`\frac{v_0}{n!}`$.

**Methods that work**
1. **Generating functions become differential equations.** Multiplying by $`z^n`$ and summing, a coefficient $`n`$ becomes $`z\frac{d}{dz}`$. So a recurrence with polynomial coefficients turns into a linear ODE with polynomial coefficients for the generating function $`G(z)=\sum V_nz^n`$. Such sequences are called **holonomic** or **P-recursive**, and their generating functions **D-finite**. For fast-growing sequences, the exponential generating function $`\sum V_n\frac{z^n}{n!}`$ is often the better choice.
2. **Closed-form solutions when they exist.** For scalar recurrences, Petkovšek's algorithm Hyper (1992) finds all hypergeometric solutions (those with $`v_{n+1}/v_n`$ a rational function of $`n`$). For systems, there are generalizations (for example, by Abramov and Barkatou).
3. **Asymptotics.** The Birkhoff–Trjitzinsky theory gives the asymptotic form of solutions: combinations of $`(n!)^{\mu}\lambda^nn^{\alpha}(\log n)^k`$ and similar terms, with the parameters read off from the degrees and leading coefficients of the $`P_j`$.
4. **Special functions.** Many classical cases are three-term recurrences for orthogonal polynomials (Hermite, Legendre, Laguerre), Bessel functions and hypergeometric functions, so solutions are expressible in those families.

**A simple special case.** If the recurrence is first order with commuting coefficients, $`V_n=P(n)AV_{n-1}`$ with scalar polynomial $`P`$, then $`V_n=\Big(\prod_{m=1}^nP(m)\Big)A^nV_0`$, and the product of $`P`$ values can be written with Gamma functions through the roots of $`P`$: $`\prod_{m=1}^n(m-\rho)=\frac{\Gamma(n+1-\rho)}{\Gamma(1-\rho)}`$.

So the step from constant to polynomial coefficients is the step from "linear algebra of one matrix" to "differential equations with polynomial coefficients", and the Cayley–Hamilton approach survives only in special commuting cases.
