# Fixed Points

*Recursion and Induction — Fixed Points*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what the fixed points of a function $`f:\mathbb{R}\rightarrow \mathbb{R}`$ are?

**Claude:**

A fixed point of a function $`f:\mathbb{R}\to\mathbb{R}`$ is a number $`x^*`$ with
```math
f(x^*)=x^* .
```
Graphically, it's a point where the graph of $`f`$ meets the diagonal line $`y=x`$.

**Examples**
- $`f(x)=x^2`$: fixed points $`0`$ and $`1`$.
- $`f(x)=\cos x`$: one fixed point, $`x^*\approx0.739085`$ (the Dottie number), found by pressing "cos" repeatedly on a calculator.
- $`f(x)=x+1`$: no fixed points.
- $`f(x)=x`$: every point is fixed.

**Iteration and stability.** Fixed points are where iteration $`x_{n+1}=f(x_n)`$ can come to rest. If $`f`$ is differentiable at $`x^*`$:
- $`|f'(x^*)|<1`$: the fixed point is *attracting*; nearby iterates converge to it.
- $`|f'(x^*)|>1`$: it's *repelling*.
- $`|f'(x^*)|=1`$: the linear test is inconclusive.

**Existence theorems**
- *Intermediate value theorem:* if $`f:[a,b]\to[a,b]`$ is continuous, it has a fixed point (apply the IVT to $`f(x)-x`$). This is the one-dimensional Brouwer fixed-point theorem.
- *Banach's contraction principle:* if $`|f(x)-f(y)|\le q|x-y|`$ with $`q<1`$ on a complete set mapped into itself, there's exactly one fixed point, and iteration converges to it from any starting point.

Fixed points connect directly to recursion: a recursive definition is a fixed point of the equation that defines it, as the $`Y`$ combinator makes explicit.


## Prompt 2

**Zvi:** Can you explain what the Möbius transformation is?

**Claude:**

A Möbius transformation (or linear fractional transformation) is a function of the complex plane of the form
```math
f(z)=\frac{az+b}{cz+d},\qquad a,b,c,d\in\mathbb{C},\quad ad-bc\ne0 .
```

**Properties**
- It's defined on the extended complex plane, the Riemann sphere $`\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}`$, with $`f(-d/c)=\infty`$ and $`f(\infty)=a/c`$.
- It's a bijection of the Riemann sphere, and conformal (angle-preserving).
- It maps circles and lines to circles and lines (lines are circles through $`\infty`$).
- Every Möbius transformation is a composition of translations $`z\mapsto z+b`$, rotations and dilations $`z\mapsto az`$, and the inversion $`z\mapsto1/z`$.

**Matrix representation.** Associate to $`f`$ the matrix $`\begin{pmatrix}a&b\\c&d\end{pmatrix}`$. Composition of transformations corresponds to matrix multiplication, and scalar multiples give the same map. So the Möbius group is $`PGL(2,\mathbb{C})\cong PSL(2,\mathbb{C})`$.

**Where they appear.** Complex analysis (automorphisms of the disk and the half-plane), hyperbolic geometry (isometries of the hyperbolic plane and 3-space), special relativity (the Lorentz group acts on the celestial sphere by Möbius transformations), continued fractions, and the modular group $`PSL(2,\mathbb{Z})`$ in number theory.


## Prompt 3

**Zvi:** What are the fixed points of the Möbius transformation?

**Claude:**

Fixed points satisfy $`\frac{az+b}{cz+d}=z`$, that is,
```math
cz^2+(d-a)z-b=0 .
```

**Case $`c\ne0`$:** two fixed points (counted with multiplicity),
```math
z_\pm=\frac{(a-d)\pm\sqrt{(a-d)^2+4bc}}{2c}=\frac{(a-d)\pm\sqrt{(a+d)^2-4(ad-bc)}}{2c}.
```
**Case $`c=0`$:** then $`f(z)=\frac{a}{d}z+\frac{b}{d}`$ is affine, and $`\infty`$ is a fixed point; there's one more finite fixed point $`\frac{b}{d-a}`$ if $`a\ne d`$, and none if $`a=d`$, $`b\ne0`$ (a pure translation, with $`\infty`$ as a double fixed point).

**Matrix view.** A point $`z`$ corresponds to the vector $`(z,1)^T`$ up to scaling, and $`f(z)=z`$ exactly when $`(z,1)^T`$ is an *eigenvector* of the matrix. So fixed points are eigenvectors, and they're determined by the eigenvalues $`\lambda_1,\lambda_2`$.

**Classification** (normalize $`ad-bc=1`$, so $`\lambda_1\lambda_2=1`$, $`\tau=a+d`$):
- **Parabolic:** $`\tau^2=4`$, one double fixed point (conjugate to a translation).
- **Elliptic:** $`\tau\in(-2,2)`$ real, two fixed points, rotation around them.
- **Hyperbolic:** $`\tau`$ real, $`|\tau|>2`$: two fixed points, one attracting and one repelling.
- **Loxodromic:** $`\tau`$ not real: two fixed points, spiraling motion.

The multiplier at the fixed point whose eigenvector has eigenvalue $`\lambda_i`$ is $`f'(z_i)=\lambda_j/\lambda_i`$, so the fixed point associated with the larger eigenvalue is attracting.


## Prompt 4

**Zvi:** Consider the case 
```math
f_0(x)=\frac{1}{a x +b},
```

where

```math
4a+b^2>0.
```
 What are the fixed points?

**Claude:**

Here $`f_0(x)=\frac{1}{ax+b}`$, so in the general form $`(a',b',c',d')=(0,1,a,b)`$. The fixed points satisfy
```math
x=\frac{1}{ax+b}\iff ax^2+bx-1=0,
```
so, for $`a\ne0`$,
```math
x_\pm=\frac{-b\pm\sqrt{b^2+4a}}{2a}.
```
The condition $`4a+b^2>0`$ is exactly what makes the discriminant positive, so there are **two distinct real fixed points**. (If $`a=0`$, the map is constant, $`x\mapsto1/b`$, with one fixed point $`1/b`$.)

**Through eigenvalues.** The matrix is $`M=\begin{pmatrix}0&1\\a&b\end{pmatrix}`$, with characteristic polynomial $`\lambda^2-b\lambda-a=0`$ and eigenvalues $`\lambda_\pm=\frac{b\pm\sqrt{b^2+4a}}{2}`$. The eigenvector for $`\lambda`$ is $`(1,\lambda)^T\sim(1/\lambda,1)^T`$, so the fixed points are $`x=1/\lambda_\pm`$, which agrees with the formula above after rationalizing.

**Stability.** $`f_0'(x)=-\frac{a}{(ax+b)^2}=-ax^2`$ at a fixed point. Equivalently, $`f_0'(x_\pm)=\lambda_\mp/\lambda_\pm`$. The fixed point $`1/\lambda`$ for the eigenvalue of larger absolute value is attracting, and the other is repelling.

**Example: $`a=b=1`$.** $`f_0(x)=\frac{1}{x+1}`$, with fixed points $`\frac{-1\pm\sqrt5}{2}`$. The positive one, $`\frac{\sqrt5-1}{2}=1/\varphi\approx0.618`$, is attracting: iterating from $`x=1`$ gives $`\frac12,\frac23,\frac35,\frac58,\dots`$, ratios of consecutive Fibonacci numbers, converging to $`1/\varphi`$. That's the continued fraction $`\cfrac{1}{1+\cfrac{1}{1+\cdots}}`$.

![Two cobweb diagrams: an orange staircase spiralling into the intersection of the blue curve with the dotted diagonal.](fig/recursion-fixed-points-p04-1.svg)

*Figure 1. Cobweb diagrams of fixed-point iteration. Left: cos x, converging to 0.7391. Right: the Möbius map 1/(1 + x), whose iterates are the convergents of a continued fraction and converge to the attracting fixed point 1/φ; the other fixed point, −φ, is repelling.*


## Prompt 5

**Zvi:** Now define

```math
f_0(x)=\frac{1}{a x +b}.
```

Using it, we define the sequence of recursive functions

```math
f_{n+1}(x)=f_{n}(f_0(x)).
```

Assume that

```math
4a+b^2>0.
```
 What are the fixed points of $`f_{n}`$?

**Claude:**

Since $`f_{n+1}=f_n\circ f_0`$ with $`f_0`$ itself the first term, $`f_n=f_0^{\circ(n+1)}`$, the $`(n+1)`$-fold composition. In matrix terms, $`f_n`$ corresponds to $`M^{n+1}`$ with $`M=\begin{pmatrix}0&1\\a&b\end{pmatrix}`$.

**Fixed points of $`f_n`$.** These are eigenvectors of $`M^{n+1}`$. Since $`M`$ has distinct eigenvalues $`\lambda_\pm`$ (because $`4a+b^2>0`$), $`M^{n+1}`$ has eigenvalues $`\lambda_\pm^{n+1}`$ with the same eigenvectors. Two cases:

1. **$`\lambda_+^{n+1}\ne\lambda_-^{n+1}`$:** $`M^{n+1}`$ has the same two eigenvectors as $`M`$, so $`f_n`$ has exactly the same two fixed points as $`f_0`$:
   ```math
   x_\pm=\frac{-b\pm\sqrt{b^2+4a}}{2a}\qquad\text{for every } n .
   ```
2. **$`\lambda_+^{n+1}=\lambda_-^{n+1}`$:** then $`M^{n+1}`$ is a scalar matrix and $`f_n`$ is the identity: every point is fixed. Since $`\lambda_\pm`$ are real and distinct, this happens only if $`\lambda_+=-\lambda_-`$, that is $`b=0`$, and $`n+1`$ even. Indeed, for $`b=0`$, $`f_0(x)=\frac{1}{ax}`$ and $`f_0(f_0(x))=x`$.

**Explicit form of $`f_n`$.** Writing $`M^{n+1}=\begin{pmatrix}p_n&q_n\\r_n&s_n\end{pmatrix}`$, we have $`f_n(x)=\frac{p_nx+q_n}{r_nx+s_n}`$. The entries satisfy the linear recurrence $`u_{k+1}=bu_k+au_{k-1}`$ (from $`M^{k+1}=M\cdot M^k`$), a generalized Fibonacci recurrence. For $`a=b=1`$:
```math
f_n(x)=\frac{F_nx+F_{n+1}}{F_{n+1}x+F_{n+2}} .
```

**Dynamics.** Since $`f_n'(x_\pm)=(\lambda_\mp/\lambda_\pm)^{n+1}`$, the attracting fixed point becomes more strongly attracting as $`n`$ grows, and $`f_n(x)\to x_{\text{attr}}`$ for every $`x`$ except the repelling fixed point: the whole line collapses to one point.


## Prompt 6

**Zvi:** Can you generalize this?

**Claude:**

Yes, in several directions.

**1. Any Möbius map and its iterates.** For $`f(z)=\frac{az+b}{cz+d}`$ with matrix $`A`$, the iterate $`f^{\circ n}`$ has matrix $`A^n`$. If $`A`$ is diagonalizable with eigenvalues $`\lambda_1\ne\lambda_2`$, conjugating by the map that sends the fixed points to $`0`$ and $`\infty`$ turns $`f`$ into $`z\mapsto kz`$ with $`k=\lambda_1/\lambda_2`$, so
```math
f^{\circ n}=g^{-1}\circ(z\mapsto k^nz)\circ g .
```
Fixed points of $`f^{\circ n}`$: the two fixed points of $`f`$, unless $`k^n=1`$, in which case $`f^{\circ n}`$ is the identity. So **periodic points other than fixed points exist only in the elliptic case with $`k`$ a root of unity**, where every point is periodic. If $`A`$ isn't diagonalizable (parabolic case), $`f`$ is conjugate to $`z\mapsto z+1`$, and $`f^{\circ n}`$ has only the one fixed point.

**2. Higher dimensions: projective maps.** A matrix $`A\in GL(d+1)`$ acts on projective space $`\mathbb{P}^d`$ by $`[v]\mapsto[Av]`$. Fixed points are eigenvectors, and iterates converge to the dominant eigenvector: this is the *power method* of numerical linear algebra, and the convergence of $`f_n`$ in the previous answer is its one-dimensional case.

**3. Continued fractions.** Compositions of maps $`x\mapsto\frac{1}{a_kx+b_k}`$ with *varying* coefficients give general continued fractions, and their convergence is studied through products of the matrices $`\begin{pmatrix}0&1\\a_k&b_k\end{pmatrix}`$. With random coefficients, Furstenberg's theory of random matrix products gives convergence almost surely.

**4. Matrix Riccati equations.** The fixed-point equation $`ax^2+bx-1=0`$ is a scalar Riccati equation. Its matrix version, $`XAX+XB-CX-D=0`$, appears in control theory, and its solutions correspond to invariant subspaces of a $`2d\times2d`$ matrix, which is the exact analogue of "fixed points are eigenvectors".


## Prompt 7

**Zvi:** Can you write this in matrix form?

**Claude:**

Yes. Represent a point $`x`$ by the vector $`\binom{x}{1}`$ up to scaling. Then $`f_0(x)=\frac{1}{ax+b}`$ corresponds to
```math
M=\begin{pmatrix}0&1\\a&b\end{pmatrix},\qquad M\binom{x}{1}=\binom{1}{ax+b}\sim\binom{\frac{1}{ax+b}}{1}.
```

**Iterates.** $`f_n=f_0^{\circ(n+1)}`$ corresponds to $`M^{n+1}`$.

**Fixed points as eigenvectors.**
```math
M\binom{x}{1}=\lambda\binom{x}{1}\iff 1=\lambda x,\ \ ax+b=\lambda,
```
so $`\lambda^2-b\lambda-a=0`$ and $`x=1/\lambda`$.

**Diagonalization.** With $`P=\begin{pmatrix}1/\lambda_+&1/\lambda_-\\1&1\end{pmatrix}`$ (columns are the eigenvectors),
```math
M=P\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}P^{-1},\qquad
M^{n+1}=P\begin{pmatrix}\lambda_+^{n+1}&0\\0&\lambda_-^{n+1}\end{pmatrix}P^{-1}.
```
This gives $`f_n`$ explicitly, and shows at once that its fixed points are the columns of $`P`$ (unless $`\lambda_+^{n+1}=\lambda_-^{n+1}`$).

**Cayley–Hamilton.** Since $`M^2=bM+aI`$, every power reduces to $`M^{k}=u_kM+au_{k-1}I`$ with $`u_{k+1}=bu_k+au_{k-1}`$, $`u_0=0`$, $`u_1=1`$. For $`a=b=1`$, $`u_k=F_k`$ and
```math
M^{k}=\begin{pmatrix}F_{k-1}&F_k\\F_k&F_{k+1}\end{pmatrix},
```
which recovers the Fibonacci formula for $`f_n`$.


## Prompt 8

**Zvi:** What happens if, instead of complex numbers, I use the quaternions?

**Claude:**

Over the quaternions $`\mathbb{H}`$, Möbius transformations still make sense, but non-commutativity changes the fixed-point problem in an interesting way.

**Quaternionic Möbius maps.** For $`a,b,c,d\in\mathbb{H}`$, define
```math
f(x)=(ax+b)(cx+d)^{-1},
```
with the order of multiplication mattering. These act on $`\mathbb{H}\cup\{\infty\}\cong S^4`$, and they're exactly the orientation-preserving conformal maps of 4-dimensional space; the group is $`PSL(2,\mathbb{H})`$, which is isomorphic to $`SO^+(5,1)`$, the isometry group of hyperbolic 5-space (Wilker's paper of 1993 develops this formalism).

**Fixed points.** $`f(x)=x`$ becomes $`ax+b=x(cx+d)`$, that is
```math
xcx+xd-ax-b=0,
```
a quadratic equation in which $`x`$ appears on both sides of the coefficients. Such equations can have 0, 1, 2, or infinitely many solutions.

**Your map $`f_0(x)=(ax+b)^{-1}`$ with real $`a,b`$.** Since real numbers commute with quaternions, the fixed-point equation is $`ax^2+bx-1=0`$ with real coefficients. A quaternion $`x=t+\mathbf{v}`$ (real part $`t`$, vector part $`\mathbf{v}`$) satisfies a real quadratic exactly when:
- $`\mathbf{v}=0`$ and $`t`$ is a real root, or
- $`\mathbf{v}\ne0`$, the quadratic has non-real complex roots $`\alpha\pm i\beta`$, $`t=\alpha`$ and $`|\mathbf{v}|=\beta`$.

So:
- **If $`4a+b^2>0`$:** only the two real fixed points $`x_\pm`$; nothing new.
- **If $`4a+b^2<0`$:** the two complex fixed points become a whole **2-sphere** of quaternionic fixed points, $`\{\alpha+\mathbf{v}:|\mathbf{v}|=\beta\}`$, since every unit pure quaternion $`\mathbf{u}`$ satisfies $`\mathbf{u}^2=-1`$, just like $`i`$. (This is the same phenomenon as $`x^2+1=0`$ having infinitely many quaternion solutions, as Niven showed in 1941.)

**With genuinely quaternionic coefficients**, the eigenvector picture still works, but eigenvalues must be treated with care: for a quaternionic matrix, eigenvalues come in similarity classes (spheres) rather than single numbers, and the dynamics of iterates can rotate in directions that have no complex analogue. That's a nice place to look for unknown territory: for example, how the fixed points of the iterates $`f^{\circ n}`$ behave when $`a,b`$ don't commute.
