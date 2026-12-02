# Arc Length of a Curve

*Approximation — Arc Length of a Curve*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the way we compute the length of a curve?

**Claude:**

The idea is to approximate the curve by polygons and take the limit.

**Definition (by polygons).** Let $`r:[a,b]\to\mathbb{R}^n`$ be a continuous curve. For a partition $`a=t_0< t_1< \dots< t_k=b`$, the inscribed polygon has length $`\sum_i\|r(t_i)-r(t_{i-1})\|`$. The **length** of the curve is the supremum over all partitions:
```math
L=\sup_{\text{partitions}}\sum_{i=1}^k\|r(t_i)-r(t_{i-1})\| .
```
Refining a partition can only increase the sum (triangle inequality), so the supremum is also the limit as the mesh goes to 0. A curve with finite length is called **rectifiable**.

**The formula.** If $`r`$ is continuously differentiable, each chord is approximately $`r'(t_i)\,\Delta t_i`$, so
```math
L=\int_a^b\|r'(t)\|\,dt .
```
For a graph $`y=f(x)`$: $`L=\int_a^b\sqrt{1+f'(x)^2}\,dx`$.

**Examples**
- Circle of radius $`R`$, $`r(t)=(R\cos t,R\sin t)`$: $`\|r'\|=R`$, so $`L=2\pi R`$. Archimedes bounded $`\pi`$ exactly this way, with inscribed and circumscribed 96-gons.
- Parabola $`y=x^2`$ on $`[0,1]`$: $`L=\int_0^1\sqrt{1+4x^2}\,dx=\frac{\sqrt5}{2}+\frac14\ln(2+\sqrt5)\approx1.4789`$.

**Properties.** The length doesn't depend on the parametrization (substitution in the integral), and it's additive over pieces.

**Non-rectifiable curves exist.** The Koch snowflake is continuous but has infinite length: each iteration multiplies the length by $`4/3`$. Brownian paths are also non-rectifiable.


## Prompt 2

**Zvi:** The definition of the length of the curve assumes we are working with $`L_2`$, but there is no reason to prefer $`L_2`$ to a general norm. Can you extend the definition for a general norm?

**Claude:**

Yes. Nothing in the definition requires the Euclidean norm. For any norm $`\|\cdot\|`$ on $`\mathbb{R}^n`$, define
```math
L_{\|\cdot\|}(r)=\sup_{\text{partitions}}\sum_i\|r(t_i)-r(t_{i-1})\|,
```
and for $`C^1`$ curves the same argument gives
```math
L_{\|\cdot\|}(r)=\int_a^b\|r'(t)\|\,dt .
```
(The proof uses only the triangle inequality and continuity of the norm, and all norms on $`\mathbb{R}^n`$ are equivalent, so rectifiability doesn't depend on the norm, though the length does.)

**Examples**
- **$`L_1`$:** $`\|r'\|_1=\sum_i|x_i'(t)|`$, so the $`L_1`$ length is the sum of the total variations of the coordinates. For a monotone curve from $`(0,0)`$ to $`(1,1)`$ it's always 2 ("taxicab" length).
- **$`L_\infty`$:** $`\|r'\|_\infty=\max_i|x_i'(t)|`$.
- **Normed planes and "$`\pi`$."** Measure the unit circle of a norm in that same norm. For $`L_1`$ and $`L_\infty`$, the unit "circle" is a square, and its circumference is 8, so "$`\pi`$" $`=4`$. For $`L_p`$, the value $`\pi_p`$ is minimized at $`p=2`$, where it equals the usual $`\pi`$. **Gołąb's theorem** says that in every normed plane, the unit circle's circumference (in its own norm) is between 6 and 8, with 6 for the affinely regular hexagon and 8 for the parallelogram.

**Connection to geometry.** A norm that varies from point to point (a smoothly varying family of norms on tangent spaces) gives Finsler geometry; when the norms come from inner products, Riemannian geometry. Length is always $`\int\|r'(t)\|_{r(t)}dt`$.


## Prompt 3

**Zvi:** We wanted to calculate the arc length of a curve according to $`L_1`$ or $`L_\infty`$ for the following functions:

-

```math
r(t)=\left(\cos(m t),\sin(n t)\right)
```


-

```math
r(t)=\left(t,t^n\right)
```


Usually, when we compute the length of a curve

```math
r(t)=\left(x_1(t),..,x_n(t)\right)
```

the formula is

```math
L = \int_a^b \|\mathbf{r}'(t)\|_{2}\, dt.
```


However, it is possible to compute the length of a curve in any norm. The formula for computing the length of the curve $`r(t)`$ in the $`L_p`$ norm is

```math
L = \int_a^b \|\mathbf{r}'(t)\|_{p}\, dt
```


We wanted to calculate the arc length of a curve according to $`L_1`$ or $`L_\infty`$ for the following functions:

-

```math
r(t)=\left(\cos(m t),\sin(n t)\right)
```


-

```math
r(t)=\left(t,t^n\right)
```
 Can you solve the equation

```math
m |\sin{m t}|= n |\cos{n t}|
```

You can assume that $`m\mid n`$.

-  In previous prompts, we discussed the length of a curve. I'd like to extend it to the area of a surface. First, I'd like you to define a surface and then write a formula for computing it, similar to the length of a curve.

-  If I would like to extend this definition to a general dimension, i.e., instead of having length and area, we would have a volume of dimension $`d`$, the cross product is no longer useful. Can you define it in general dimension using a generalization of the cross product?

**Claude:**

Let me take your requests in order: the two curves, the equation, then surfaces and higher dimensions.

## 1. $`r(t)=(\cos mt,\ \sin nt)`$, $`t\in[0,2\pi]`$

$`r'(t)=(-m\sin mt,\ n\cos nt)`$, with $`m,n`$ positive integers.

**$`L_1`$ length.** Since $`\int_0^{2\pi}|\sin mt|\,dt=\int_0^{2\pi}|\cos nt|\,dt=4`$ for positive integers,
```math
L_1=\int_0^{2\pi}\big(m|\sin mt|+n|\cos nt|\big)dt=4(m+n).
```

**$`L_\infty`$ length.**
```math
L_\infty=\int_0^{2\pi}\max\big(m|\sin mt|,\ n|\cos nt|\big)dt,
```
so we need the switching points where $`m|\sin mt|=n|\cos nt|`$.

**Solving $`m|\sin mt|=n|\cos nt|`$ with $`m\mid n`$.** Write $`n=km`$ and $`u=mt`$. The equation becomes
```math
|\sin u|=k\,|\cos ku| .
```
Use the Chebyshev polynomial $`T_k`$, with $`\cos ku=T_k(\cos u)`$. Squaring and writing $`c=\cos u`$:
```math
1-c^2=k^2\,T_k(c)^2,
```
a polynomial equation in $`c`$ of degree $`2k`$, even, so of degree $`k`$ in $`c^2`$. So the switching points are explicit algebraic values of $`\cos u`$.

- **$`k=1`$ ($`m=n`$):** $`|\sin u|=|\cos u|`$, so $`u=\frac\pi4+j\frac\pi2`$. Over each quarter period, $`\int_0^{\pi/2}\max(\sin u,\cos u)\,du=2\int_{\pi/4}^{\pi/2}\sin u\,du=\sqrt2`$, and $`u`$ runs over $`4m`$ quarter periods, so\
$`\displaystyle L_\infty=4\sqrt2\,m .`$\
For $`m=n=1`$ this is the $`L_\infty`$ length of the Euclidean unit circle, $`4\sqrt2\approx5.657`$.
- **$`k=2`$ ($`n=2m`$):** $`T_2(c)=2c^2-1`$, so $`1-c^2=4(2c^2-1)^2`$, i.e. $`16c^4-15c^2+3=0`$:\
$`\displaystyle c^2=\frac{15\pm\sqrt{33}}{32}\approx0.6483,\ 0.2893 .`$\
For $`m=1`$, $`n=2`$ (a figure-eight Lissajous curve), the eight switching points in $`[0,2\pi]`$ are $`t\approx0.635,\ 1.003,\ 2.139,\ 2.507,\ 3.777,\ 4.145,\ 5.280,\ 5.648`$. Between them the integrand is either $`|\sin t|`$ or $`2|\cos2t|`$, both with elementary antiderivatives, so $`L_\infty`$ is a finite sum of values of $`\cos`$ and $`\sin`$ at these points. Numerically, $`L_\infty\approx8.5167`$ (compare $`L_1=12`$ and the Euclidean $`L_2\approx9.4294`$).
- **General $`k`$:** solve the degree-$`k`$ polynomial in $`c^2`$, then sum elementary integrals between consecutive roots.

## 2. $`r(t)=(t,\ t^n)`$, $`t\in[0,1]`$

$`r'(t)=(1,\ nt^{n-1})`$.

- **$`L_1`$:** $`\int_0^1(1+nt^{n-1})\,dt=2`$, as for every monotone curve from $`(0,0)`$ to $`(1,1)`$.
- **$`L_\infty`$:** $`\max(1,nt^{n-1})`$ switches at $`t^*=n^{-1/(n-1)}`$. Using $`(t^*)^n=t^*/n`$:\
$`\displaystyle L_\infty=t^*+\big(1-(t^*)^n\big)=1+\Big(1-\frac1n\Big)n^{-1/(n-1)} .`$\
For $`n=2`$: $`t^*=\frac12`$ and $`L_\infty=1.25`$. As $`n\to\infty`$, $`L_\infty\to2`$: the curve approaches the path along the bottom and right edges of the square, whose $`L_\infty`$ length is $`1+1`$.

## 3. Surface area

**A parametrized surface** is a map $`r:D\to\mathbb{R}^3`$, $`D\subset\mathbb{R}^2`$, $`r(u,v)=(x(u,v),y(u,v),z(u,v))`$, continuously differentiable with $`r_u`$ and $`r_v`$ linearly independent (so the surface has a tangent plane everywhere).

**The formula.** A small rectangle $`du\times dv`$ maps approximately to the parallelogram spanned by $`r_u\,du`$ and $`r_v\,dv`$, whose area is $`\|r_u\times r_v\|\,du\,dv`$. So
```math
A=\iint_D\|r_u\times r_v\|\,du\,dv=\iint_D\sqrt{EG-F^2}\,du\,dv,
```
with $`E=r_u\cdot r_u`$, $`F=r_u\cdot r_v`$, $`G=r_v\cdot r_v`$ (the first fundamental form). Example: the sphere $`r=(R\sin u\cos v,R\sin u\sin v,R\cos u)`$ has $`\|r_u\times r_v\|=R^2\sin u`$, so $`A=4\pi R^2`$.

**A warning: the polygon definition fails for surfaces.** For curves, length is the supremum over inscribed polygons. For surfaces, the analogous supremum over inscribed polyhedra can be **infinite**: Schwarz's lantern is a sequence of inscribed triangulations of a cylinder whose areas tend to infinity, because the triangles can become nearly perpendicular to the surface. So surface area must be defined through the tangent-plane formula (or measure theory), not by inscribed polyhedra.

## 4. $`d`$-dimensional volume in general dimension

For a parametrized $`d`$-dimensional surface $`r:D\subset\mathbb{R}^d\to\mathbb{R}^n`$ with Jacobian matrix $`J=\big(r_{u_1},\dots,r_{u_d}\big)`$ ($`n\times d`$):
```math
\mathrm{Vol}_d=\int_D\sqrt{\det\big(J^TJ\big)}\;du_1\cdots du_d .
```
$`J^TJ`$ is the **Gram matrix** of the tangent vectors, $`(r_{u_i}\cdot r_{u_j})`$, and $`\sqrt{\det}`$ is the $`d`$-dimensional volume of the parallelepiped they span.

**The generalized cross product** is the **wedge product** $`r_{u_1}\wedge\dots\wedge r_{u_d}`$, an element of $`\Lambda^d\mathbb{R}^n`$ whose coordinates are the $`d\times d`$ minors of $`J`$. Its norm is
```math
\|r_{u_1}\wedge\dots\wedge r_{u_d}\|=\sqrt{\det(J^TJ)}=\sqrt{\sum_{I}\big(\det J_I\big)^2},
```
summing over all choices $`I`$ of $`d`$ rows (Cauchy–Binet). Special cases:
- $`d=1`$: $`\|r'\|`$, the arc length formula.
- $`d=2`$, $`n=3`$: the three $`2\times2`$ minors are the components of $`r_u\times r_v`$, giving the surface area formula.
- $`d=n-1`$: the minors form a vector (the Hodge dual of the wedge), a cross product of $`n-1`$ vectors in $`\mathbb{R}^n`$, normal to the hypersurface.

In geometric measure theory this is the **area formula**: the $`d`$-dimensional Hausdorff measure of the image equals $`\int_D J_r`$, with Jacobian $`J_r=\sqrt{\det(J^TJ)}`$.

For other norms, as in your $`L_1`$ and $`L_\infty`$ lengths, surface "area" is much subtler: in a normed space there are several inequivalent definitions of area (Busemann's, Holmes–Thompson's), all agreeing in the Euclidean case.

![Left: the diamond, circle and square unit balls. Right: a circle and two Lissajous curves with their lengths in three norms.](fig/approx-arc-length-curve-p03-1.svg)

*Figure 1. Arc length depends on the norm used to measure the velocity. For the curves r(t) = (cos mt, sin nt) the L₁ length is exactly 4(m + n); the L₂ and L∞ lengths (computed numerically here) satisfy L∞ ≤ L₂ ≤ L₁, as the unit balls on the left suggest.*
