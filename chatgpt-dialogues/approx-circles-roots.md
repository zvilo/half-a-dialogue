# Circles and Roots

*Approximation — Circles and Roots*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** We are given a homogeneous linear recurrence

$$

a_{n+1}=\sum_{k=0}^{m} \alpha_{k}a_{n-k},

$$

where $\alpha_{k}\in \mathbb{R}$ for all $k\in \{0,1,\dots,m\}$. 
 Let's look at the sequence of polynomials over the complex numbers, $z\in \mathbb{C}$,

$$

    P_{m}(z)=\sum_{i=0}^{m} a_{2m-i}z^i.

$$
 
 Calculate the maximum radius of a circle centered at the origin that contains no roots of the polynomial $P_m(z)$. 
 For example, for the Fibonacci sequence

$$

F_{n+1}=F_n+F_{n-1}

$$

if

$$

 P_{8}(z)= 987+610z+377z^2+233z^3+144z^4+89z^5+55z^6+34z^7+21z^8,

$$

then the circle centered at the origin of the complex plane with radius equal to the golden ratio, $r=\phi\approx1.618$, does not contain any roots of the polynomial $P_{8}(z)$.

**ChatGPT:**

For a nonconstant polynomial with no zero at the origin, the largest root-free **open disk** has radius $R=\min_{P(z)=0}|z|$. The boundary touches a root. If the boundary must also be empty, $R$ is the supremum. In your example I get $R\approx1.6180407900$, only $0.0000068013$ above $\phi$. There is a reason the roots crowd around $\phi$: if the coefficients were a perfect geometric progression with ratio $1/\phi$, the reversed sum would be a finite geometric series, with roots on the circle of radius $\phi$. Fibonacci's second characteristic root perturbs those positions. I checked the numerical result by isolating all eight roots in rational rectangles of width at most $10^{-10}$ in each coordinate. Bounding $u^2+v^2$ on each rectangle gives $1.61804078995<R<1.61804079008$, proving that even the closed disk of radius $\phi$ is empty. The figure shows how small the margin is.

## Prompt 2

**Zvi:** Now assume that we have a $k$-dimensional linear recurrence of vectors $v_{n}=(a^1_{n},\dots,a^k_{n})$, i.e., there exists a matrix $A$ such that

$$

    v_{n+1}:=A v_{n}

$$

What is the maximum radius of a circle centered at the origin that contains no roots of the polynomials $P^i_m(z)$? First, explain the question and then propose the solution.

**ChatGPT:**

Compute $v_j=A^jv_0$ up to $j=2m$ and use coordinate $i$ to build $P_m^i$. You are asking for a single disk that works for *all* coordinates, so take the minimum over the union of their roots. A nonzero constant coordinate polynomial imposes no restriction, a zero at the origin precludes every positive radius, and an identically zero coordinate polynomial vanishes everywhere. The initial vector matters because it determines which spectral modes appear in each coordinate.

## Prompt 3

**Zvi:** Suppose that I'd like to find an empty square centered at the origin instead of an empty circle.

**ChatGPT:**

Write a root as $u+iv$. It enters the open square $(-s,s)^2$ as soon as $s>\max(|u|,|v|)$. Hence the largest open square has half-side $s_*=\min_{P(z)=0}\max(|\Re z|,|\Im z|)$ and side length $2s_*$. For your eight roots this half-side is about $1.23946$, attained by the pair near $1.23946\pm1.04009i$.

![Fibonacci polynomial roots with circle, square and magnified radial differences](figures/fibonacci-root-radii.svg)

*The dashed square and solid circle touch different pairs of roots at their limiting sizes (the circle shown is φ, visually indistinguishable at this scale). The second panel resolves the difference.*

## Prompt 4

**Zvi:** Should we just look at the roots of the polynomial in the $L_{\infty}$ norm instead of $L_{2}$?

**ChatGPT:**

Yes, with the coordinate axes fixed. This is precisely the $\ell_\infty$ distance from the origin to the nearest root. It also explains why the identity of the first root hit can change when the disk is replaced by a square: roots near a diagonal have smaller maximum coordinate relative to their Euclidean length.

## Prompt 5

**Zvi:** I think you are wrong. For example, if the biggest root of the polynomial is $1$ or $i$, then the unit square as well as the unit disc are empty and we do not need to divide by $\frac{1}{\sqrt{2}}$

**ChatGPT:**

You are right about the absence of a conversion factor. For a root at $1$ or $i$, both norms equal one. The root that matters is the *nearest* in the chosen norm. For a single root at $(1+i)/\sqrt2$, the disk radius is one and the axis-parallel square's half-side is $1/\sqrt2$. Both examples follow directly from the same pointwise formula.

## Prompt 6

**Zvi:** Suppose I want to remove the assumption that the squares are axis-parallel. Do you have an idea how to solve this problem for a general square?

**ChatGPT:**

For a square of orientation $\theta$ rotate every root by $-\theta$ and compute $s(\theta)=\min_z\|e^{-i\theta}z\|_\infty$. Maximize this on $[0,\pi/2]$. There is a finite exact search once the roots are known: each root contributes four signed sinusoidal coordinate branches. Split the interval at all branch intersections and stationary points. On each remaining interval the active branch and its monotonicity are fixed, so an endpoint attains the maximum. A grid search is simpler, with error at most $\max|z|$ times the angular grid spacing.

## Prompt 7

**Zvi:** Let $C$ be a symmetric convex set centered at the origin. Let $\alpha>0$. Then we can define the set

$$

    \alpha C = \{ \alpha (x,y) : (x,y)\in C \}

$$

Now I'd like to find the maximal $\alpha$ such that $\alpha C$ contains no roots. Can you give an algorithm?

**ChatGPT:**

If $C$ is a bounded centrally symmetric convex body containing zero in its interior, use its gauge $p_C(z)=\inf\{t>0:z\in tC\}$. Scaling converts containment into the test $p_C(z)<\alpha$. Evaluate the gauge at all roots and take the minimum. For a polygon specified by inequalities $a_j\cdot x\le1$, the gauge is simply $\max_j a_j\cdot z$. This recovers both earlier answers and can be implemented without a geometric intersection routine.

[Dialogue index](README.md)
