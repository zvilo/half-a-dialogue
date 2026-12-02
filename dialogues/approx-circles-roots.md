# Circles and Roots

*Approximation — Circles and Roots*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** We are given a homogeneous linear recurrence

```math
a_{n+1}=\sum_{k=0}^{m} \alpha_{k}a_{n-k},
```

where $`\alpha_{k}\in \mathbb{R}`$ for all $`k\in \{0,1,\dots,m\}`$.

Let's look at the sequence of polynomials over the complex numbers, $`z\in \mathbb{C}`$,

```math
P_{m}(z)=\sum_{i=0}^{m} a_{2m-i}z^i.
```


Calculate the maximum radius of a circle centered at the origin that contains no roots of the polynomial $`P_m(z)`$.

For example, for the Fibonacci sequence

```math
F_{n+1}=F_n+F_{n-1}
```

if

```math
P_{8}(z)= 987+610z+377z^2+233z^3+144z^4+89z^5+55z^6+34z^7+21z^8,
```

then the circle centered at the origin of the complex plane with radius equal to the golden ratio, $`r=\phi\approx1.618`$, does not contain any roots of the polynomial $`P_{8}(z)`$.

**Claude:**

To avoid a clash of letters, let me write $`d`$ for the order of the recurrence and $`N`$ for the degree of the polynomial (in your Fibonacci example $`d=2`$ and $`N=8`$):
```math
P_N(z)=\sum_{i=0}^{N}a_{2N-i}z^i=a_{2N}+a_{2N-1}z+\dots+a_Nz^N .
```
The maximal empty radius is $`r_N=\min\{|z|:\ P_N(z)=0\}`$. Computing it exactly means finding the root of smallest modulus (for example, as eigenvalues of the companion matrix). But there's a clean asymptotic answer and a rigorous bracket.

**Asymptotics: the roots crowd onto the circle $`|z|=\lambda`$.** Suppose the characteristic polynomial has a simple dominant root $`\lambda>0`$, strictly larger in modulus than the others, and $`a_n=c\lambda^n+\sum_jc_j\mu_j^n`$ with $`c\ne0`$. With $`G_N(w)=1+w+\dots+w^N=\dfrac{1-w^{N+1}}{1-w}`$,
```math
P_N(z)=c\,\lambda^{2N}G_N\Big(\frac z\lambda\Big)+\sum_jc_j\mu_j^{2N}G_N\Big(\frac z{\mu_j}\Big).
```
The first term vanishes at $`z=\lambda\omega`$ for the non-trivial $`(N+1)`$-th roots of unity $`\omega`$; the other terms are smaller by a factor of order $`(|\mu|/\lambda)^N`$ near $`|z|=\lambda`$. So the $`N`$ roots lie close to the points $`\lambda e^{2\pi ik/(N+1)}`$, $`k=1,\dots,N`$, and
```math
r_N=\lambda\Big(1+O\big((|\mu|/\lambda)^N\big)\Big)\longrightarrow\lambda .
```

**Rigorous bracket (Eneström–Kakeya).** If all coefficients are positive, every root satisfies
```math
\min_i\frac{c_i}{c_{i+1}}\le|z|\le\max_i\frac{c_i}{c_{i+1}},\qquad c_i=a_{2N-i},
```
so for Fibonacci, all roots of $`P_8`$ lie in $`\frac{55}{34}\le|z|\le\frac{34}{21}`$, i.e. $`1.6176\le|z|\le1.6190`$.

**Your example, computed.** For $`P_8`$, the root moduli lie between $`1.6180408`$ and $`1.6182623`$, so the disk of radius $`\varphi=1.6180340`$ is indeed empty, with a margin of only $`7\times10^{-6}`$.

**A subtlety worth knowing.** Whether the disk of radius exactly $`\varphi`$ is empty depends on the **parity of $`N`$**. In my computations for $`N=2,\dots,15`$: for even $`N`$ all roots lie just *outside* $`|z|=\varphi`$, and for odd $`N`$ all roots lie just *inside* (for $`N=9`$, the smallest modulus is $`\varphi-9\times10^{-5}`$). The deviation shrinks like $`\varphi^{-2N}`$ (since $`|\mu|/\lambda=1/\varphi^2`$), and its sign alternates because $`\mu=-1/\varphi`$ is negative. So the statement "radius $`\varphi`$ is empty" is true for $`N=8`$ but not for every $`N`$; what's true for every $`N`$ is that $`r_N\to\varphi`$ extremely fast.

![Left: blue roots on a ring of radius about 1.618 around an orange empty disc. Right: log-scale deviations from phi falling linearly with N, even and odd N in two colours.](fig/approx-circles-roots-p01-1.svg)

*Figure 1. Roots of $`P_N(z)=\sum_i a_{2N-i}z^i`$ built from Fibonacci numbers. They lie very close to the circle $`|z|=\varphi`$, at the points $`\varphi e^{2\pi ik/(N+1)}`$, so the largest root-free disc centred at 0 (orange) has radius $`r_N\to\varphi`$. The deviation shrinks like $`\varphi^{-2N}`$ and alternates in sign with $`N`$, as the dialogue found: for even $`N`$ the disc of radius $`\varphi`$ is empty, for odd $`N`$ it is not.*


## Prompt 2

**Zvi:** Now assume that we have a $`k`$-dimensional linear recurrence of vectors $`v_{n}=(a^1_{n},\dots,a^k_{n})`$, i.e., there exists a matrix $`A`$ such that

```math
v_{n+1}:=A v_{n}
```

What is the maximum radius of a circle centered at the origin that contains no roots of the polynomials $`P^i_m(z)`$? First, explain the question and then propose the solution.

**Claude:**

**The question.** Now there are $`k`$ sequences, one for each coordinate of $`v_n=A^nv_0`$, and for each coordinate $`i`$ we form the polynomial
```math
P^i_N(z)=\sum_{j=0}^Na^i_{2N-j}z^j .
```
We want the largest $`r`$ such that the disk $`|z|< r`$ contains no root of any of the $`k`$ polynomials: $`r_N=\min_i\min\{|z|:P^i_N(z)=0\}`$.

**Reduction to the scalar case.** Each coordinate satisfies a scalar linear recurrence: by Cayley–Hamilton, $`\chi_A(A)=0`$, so every coordinate sequence satisfies the recurrence whose characteristic polynomial is $`\chi_A`$ (or a divisor of it, the minimal polynomial of that coordinate sequence). Explicitly, if $`A`$ is diagonalizable with eigenvalues $`\lambda_1,\dots,\lambda_k`$,
```math
a^i_n=\sum_jc_{ij}\lambda_j^n .
```
So the previous analysis applies coordinate by coordinate.

**Solution**
1. **Exact:** compute the roots of each $`P^i_N`$ (companion-matrix eigenvalues) and take the smallest modulus over all $`i`$. Cost $`O(kN^3)`$, or less with specialized root finders.
2. **Asymptotic:** if $`A`$ has a simple dominant eigenvalue $`\rho>0`$ (for example, by Perron–Frobenius, when $`A`$ is a primitive non-negative matrix) and coordinate $`i`$ has a non-zero component along its eigenvector, then the roots of $`P^i_N`$ cluster near the circle $`|z|=\rho`$, and $`r_N\to\rho`$, the spectral radius.

**Check.** For $`A=\begin{pmatrix}2&1&0\\1&1&1\\0&1&3\end{pmatrix}`$, $`v_0=(1,0,0)`$ and $`N=25`$, the three coordinates give smallest root moduli $`3.53204`$, $`3.53208`$, $`3.53209`$, and the spectral radius is $`\rho=3.53209`$.

**Caveats**
- A coordinate with zero component along the dominant eigenvector sees the next eigenvalue instead.
- If the dominant eigenvalues form a complex pair, the clean picture breaks: in an experiment with $`a_n=1.5^n\cos n+0.3\cdot0.5^n`$, the roots scattered over a wide annulus (moduli from about 1.0 to 7.3 for $`N=30`$), with no convergence to the circle of radius 1.5.


## Prompt 3

**Zvi:** Suppose that I'd like to find an empty square centered at the origin instead of an empty circle.

**Claude:**

For a square centered at the origin with axis-parallel sides, the natural measure is the $`L_\infty`$ norm: the open square of half-side $`s`$ is $`\{z=x+iy:\ \max(|x|,|y|)< s\}`$. So the largest empty square has half-side
```math
s^*=\min_j\|z_j\|_\infty=\min_j\max\big(|\mathrm{Re}\,z_j|,|\mathrm{Im}\,z_j|\big),
```
over the roots $`z_j`$.

**Algorithm.** Compute the roots as before and take the minimum of $`\max(|x_j|,|y_j|)`$. Cost: root finding plus $`O(N)`$.

**A quick bound from the circle.** If you already know the empty radius $`r`$, the square of half-side $`r/\sqrt2`$ is inscribed in the empty disk, so it's empty too: $`s^*\ge r/\sqrt2`$. This is just a lower bound, which I'll come back to.

**For the Fibonacci polynomials**, the roots are near $`\varphi e^{2\pi ik/(N+1)}`$, so $`s^*`$ is determined by the root closest to a diagonal direction, and as $`N\to\infty`$, $`s^*\to\varphi/\sqrt2`$, since some roots approach the diagonals. For finite $`N`$ it depends on the angles $`2\pi k/(N+1)`$.


## Prompt 4

**Zvi:** Should we just look at the roots of the polynomial in the $`L_{\infty}`$ norm instead of $`L_{2}`$?

**Claude:**

Yes, exactly. "Largest empty disk" and "largest empty axis-parallel square" are the same question in two norms:
```math
r^*=\min_j\|z_j\|_2,\qquad s^*=\min_j\|z_j\|_\infty .
```

**How they relate.** For any $`z\in\mathbb{C}`$, $`\dfrac{\|z\|_2}{\sqrt2}\le\|z\|_\infty\le\|z\|_2`$. Taking minima over the roots:
```math
\frac{r^*}{\sqrt2}\le s^*\le r^*.
```
- The lower end is attained when the closest root is on a diagonal, like $`\frac{r^*}{\sqrt2}(1+i)`$.
- The upper end is attained when the closest root is on an axis, like $`r^*`$ or $`ir^*`$, and no other root is "closer in $`L_\infty`$."

So $`r^*/\sqrt2`$ is a safe bound that needs only the disk computation, and the exact answer comes from the $`L_\infty`$ norms of the roots.


## Prompt 5

**Zvi:** I think you are wrong. For example, if the biggest root of the polynomial is $`1`$ or $`i`$, then the unit square as well as the unit disc are empty and we do not need to divide by $`\frac{1}{\sqrt{2}}`$

**Claude:**

You're right that in your example nothing should be divided by $`\sqrt2`$: if the root closest to the origin is $`1`$ or $`i`$ (and the others are farther in $`L_\infty`$), then $`s^*=r^*=1`$, and both the unit square and the unit disk are empty. That's the upper end of the range $`r^*/\sqrt2\le s^*\le r^*`$.

The factor $`\frac1{\sqrt2}`$ is only the **worst case**: it's what you're guaranteed from the disk alone, when you don't know where the roots are. The exact answer never needs it: compute $`s^*=\min_j\|z_j\|_\infty`$ directly. For roots at $`1`$ or $`i`$ that gives 1; for a root at $`\frac{1+i}{\sqrt2}`$ (modulus 1, on the diagonal) it gives $`\frac1{\sqrt2}`$. So I'd keep the $`\sqrt2`$ only as a bound, not as part of the answer.

One small wording point: it's the root **closest** to the origin (smallest modulus) that determines the empty disk or square, not the biggest one.


## Prompt 6

**Zvi:** Suppose I want to remove the assumption that the squares are axis-parallel. Do you have an idea how to solve this problem for a general square?

**Claude:**

Yes. A square of half-side $`s`$ centered at 0 and rotated by $`\theta`$ contains $`z`$ in its interior iff $`\|e^{-i\theta}z\|_\infty< s`$. So we want
```math
s^{**}=\max_{\theta\in[0,\pi/2)}\ \min_j\ f_j(\theta),\qquad f_j(\theta)=\|e^{-i\theta}z_j\|_\infty=|z_j|\max\big(|\cos(\varphi_j-\theta)|,|\sin(\varphi_j-\theta)|\big),
```
where $`z_j=|z_j|e^{i\varphi_j}`$. (Squares are invariant under rotation by $`\pi/2`$, so $`\theta\in[0,\pi/2)`$ suffices.)

**Structure.** Each $`f_j`$ oscillates between $`|z_j|/\sqrt2`$ (root at a corner direction) and $`|z_j|`$ (root at the middle of an edge), with maxima at $`\theta\equiv\varphi_j\pmod{\pi/2}`$. We need the highest point of the **lower envelope** $`\min_jf_j`$.

**Algorithm.** The maximum of the lower envelope occurs either at a local maximum of one function, or where two functions cross:
1. Candidates: $`\theta=\varphi_j\bmod\frac\pi2`$ for each $`j`$, and all crossing angles of pairs $`f_j=f_l`$ (each pair crosses finitely many times per period; the crossings come from solving $`|z_j||\cos(\cdot)|=|z_l||\sin(\cdot)|`$ and similar equations, which reduce to $`\tan`$ equations).
2. Evaluate $`\min_jf_j(\theta)`$ at each candidate and take the best.

Naively this is $`O(N^2)`$ candidates times $`O(N)`$ evaluations, $`O(N^3)`$. Computing the lower envelope directly (a Davenport–Schinzel-type envelope of functions crossing a bounded number of times) brings it to about $`O(N\log N)`$.

**Bounds.** A rotated square still contains the disk of radius $`s`$, so $`s^{**}\le r^*`$, and $`s^{**}\ge s^*\ge r^*/\sqrt2`$ since $`\theta=0`$ is allowed.

**A simplification for real polynomials.** Roots come in conjugate pairs, so the configuration is symmetric about the real axis, and you only need to consider half of the roots.


## Prompt 7

**Zvi:** Let $`C`$ be a symmetric convex set centered at the origin. Let $`\alpha>0`$. Then we can define the set

```math
\alpha C = \{ \alpha (x,y) : (x,y)\in C \}
```

Now I'd like to find the maximal $`\alpha`$ such that $`\alpha C`$ contains no roots. Can you give an algorithm?

**Claude:**

Yes. The key notion is the **gauge** (Minkowski functional) of $`C`$:
```math
\|z\|_C=\inf\{\alpha>0:\ z\in\alpha C\}.
```
If $`C`$ is convex, symmetric and contains a neighborhood of 0, this is a **norm**, and $`C`$ is its unit ball. The disk gives $`\|\cdot\|_2`$, the square gives $`\|\cdot\|_\infty`$, the diamond gives $`\|\cdot\|_1`$.

**The answer.** $`\alpha C`$ contains no roots in its interior iff $`\|z_j\|_C\ge\alpha`$ for all roots, so
```math
\alpha^*=\min_j\|z_j\|_C .
```

**Algorithm**
1. Compute the roots $`z_1,\dots,z_N`$ (companion-matrix eigenvalues).
2. Compute the gauge of each root:
   - **Polygon** $`C=\{z:\ |\langle n_l,z\rangle|\le h_l,\ l=1,\dots,L\}`$: $`\|z\|_C=\max_l|\langle n_l,z\rangle|/h_l`$, cost $`O(L)`$.
   - **Ellipse** $`C=\{z^TMz\le1\}`$: $`\|z\|_C=\sqrt{z^TMz}`$.
   - **General $`C`$ given by a membership oracle**: bisection on $`\alpha`$ along the ray through $`z_j`$.
3. Return the minimum. Cost: root finding plus $`N`$ gauge evaluations.

**Variant without computing roots.** If root-finding accuracy is a concern, use the **argument principle**: the number of zeros inside $`\alpha C`$ is $`\frac{1}{2\pi i}\oint_{\partial(\alpha C)}\frac{P'(z)}{P(z)}dz`$, which can be evaluated along the boundary. Then binary search on $`\alpha`$ for the largest value with zero count. This certifies emptiness directly.

**With rotations** (as in the square case): maximize $`\min_j\|e^{-i\theta}z_j\|_C`$ over $`\theta`$, using the lower-envelope method from before.
