# Polynomials in Many Variables

*High-Dimensional Geometry — Polynomials in Many Variables*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain the fundamental theorem of algebra over the complex numbers $\mathbb{C}$ and over $\mathbb{R}$?

**ChatGPT:**

Over $\mathbb C$, a nonconstant polynomial of degree $d$ has exactly $d$ roots **counted with multiplicity**. The heart of the theorem is existence of a first root. Once $p(a)=0$, division gives $p(z)=(z-a)q(z)$ and induction does the rest.

Here is a short proof of existence using Liouville’s theorem. If $p$ never vanished, $1/p$ would be entire. The leading term of $p$ dominates at large radius, so $1/p$ tends to zero there. On the remaining closed disk it is continuous and bounded. A bounded entire function is constant, contradicting the degree of $p$.

Over $\mathbb R$, the polynomial $x^2+1$ already rules out universal existence of a real root. What survives is a complete factorization into real linear factors and irreducible real quadratics. Real coefficients give $p(\bar z)=\overline{p(z)}$, so a nonreal root $a+ib$ arrives with its conjugate, of the same multiplicity. Together they contribute

$$
(x-a-ib)(x-a+ib)=(x-a)^2+b^2.
$$

That factor stays positive on the real line. For example, $(x-2)^2(x^2+1)$ has four complex roots with multiplicity and just one distinct real root. An odd degree forces at least one real root because conjugate pairs consume an even number of degrees.

## Prompt 2

**Zvi:** Now what about two-variable polynomials, i.e., $P(x,y)$?

**ChatGPT:**

Let’s try to use the same proof strategy. Regard $P$ as a polynomial in $y$ whose coefficients depend on $x$. If its degree in $y$ is $m>0$, then for each complex $x$ where the leading coefficient is nonzero we get $m$ values of $y$, counted with multiplicity. Only finitely many $x$ are exceptional. Already we have infinitely many solutions. If $P$ depends only on $x$, each root gives a whole vertical line.

Consider $P(x,y)=xy-1$. Each nonzero $x$ gives exactly one $y=1/x$. At $x=0$ the equation becomes $-1=0$. The missing fiber matters. Over the reals it separates the graph into two branches. Over the complex numbers we can move continuously from $x=1$ to $x=-1$ along a semicircle avoiding zero, carrying $y=1/x$ with us.

The real picture can change even more dramatically. The equations $x^2+y^2=c$ for $c=-1,0,1$ give the empty set, a point and a circle. The degree was two throughout. So we have several successors to the one-variable root count. We can count intersections with another curve, count connected pieces, or ask what shape each piece has.

## Prompt 3

**Zvi:** What about Bézout's theorem and John Milnor's theorem?

**ChatGPT:**

Bézout counts what happens when you add a second equation. Milnor bounds how much topology can already occur in the first.

**Bézout.** Two complex projective plane curves of degrees $m,n$ with no common curve component have total intersection multiplicity $mn$. For a concrete check, intersect $y=x^2$ with $y=x^2+1$. There is no affine solution. In homogeneous coordinates the equations are $YZ=X^2$ and $YZ=X^2+Z^2$. They force $Z=X=0$, leaving $[0:1:0]$. In the chart $Y=1$ the first equation gives $Z=X^2$. The difference of the equations then gives $X^4=0$. All four intersections are concentrated at that one point at infinity.

**Milnor.** In the formulation of John Milnor’s *On the Betti Numbers of Real Varieties* (1964), for a real algebraic set in $\mathbb R^n$ defined by polynomial equations of degrees at most $d\ge1$, the sum of Betti numbers with field coefficients is bounded by

$$
\sum_i b_i\le d(2d-1)^{n-1}.
$$

In the plane a quartic therefore has a bound of $28$. Try the quartic $(x^2+y^2-1)(x^2+y^2-4)=0$. Its two disjoint circles give $b_0=2$ and $b_1=2$, for a total of four. The bound allows considerable slack. More importantly for your question, deforming a circle into a dented oval can preserve both Betti numbers while destroying convexity.

## Prompt 4

**Zvi:** The simplest connected components of the zero set are boundaries of convex sets. Is there a theorem that describes when all connected components of the zero set are boundaries of convex sets?

**ChatGPT:**

Yes, for smooth compact plane curves there is a test you can apply directly to the polynomial. Suppose $F=0$ is compact and $\nabla F\ne0$ everywhere on it. Each connected component is a simple closed smooth curve. Such a curve bounds a convex region exactly when its signed curvature does not change sign. The sign may differ from one component to another.

Compute the polynomial

$$
K=F_{xx}F_y^2-2F_{xy}F_xF_y+F_{yy}F_x^2.
$$

Why this expression? The vector $v=(-F_y,F_x)$ is tangent, and $K=v^\top(\mathrm{Hess}\,F)v$. Differentiating $F(\gamma(s))=0$ twice along a unit-speed parametrization gives $\nabla F\cdot\gamma''=-K/\|\nabla F\|^2$. Hence curvature toward the side $F<0$ is $K/\|\nabla F\|^3$. Check whether $K$ takes both signs on any one component.

For a revealing example take $F=x^4-x^2+y^2-1$. The two graphs $y=\pm\sqrt{1+x^2-x^4}$ join at their endpoints into one regular oval. At $(0,1)$ we get $K=-8$, while at a horizontal extremity where $y=0$ we get $K=2F_x^2>0$. You can see the dent without calculus. The points $(\pm1/\sqrt2,\sqrt5/2)$ lie on the curve, but their midpoint lies above the oval.

Regularity matters. Squaring the equation of a circle makes its gradient vanish on the whole circle without changing the set. Remove repeated factors before treating a failed gradient test as evidence about the geometry.

## Prompt 5

**Zvi:** What about SINR diagrams?

**ChatGPT:**

A signal-to-interference-plus-noise ratio (SINR) diagram gives us a natural way to turn an inequality into a polynomial boundary problem. Let station $j$ at $s_j$ transmit with power $p_j>0$. Write $r_j=\|x-s_j\|$, take noise $N\ge0$, threshold $\beta>0$ and path-loss exponent two. Away from station locations, station 1 is received when

$$
\frac{p_1}{r_1^2}\ge\beta\left(N+\sum_{j\ne1}\frac{p_j}{r_j^2}\right).
$$

Multiplying by the positive product of all squared distances gives $F\le0$, with

$$
F=\beta N\prod_j r_j^2+
\beta\sum_{j\ne1}p_j\prod_{k\ne j}r_k^2
-p_1\prod_{k\ne1}r_k^2.
$$

For $m$ stations the degree is at most $2m$. The same trick works for positive even integer exponents. Check transmitter locations separately because the original expression is singular there. Also check which zeros actually separate reception from failure.

Two stations already show why the inequality matters. Put them at $(0,0)$ and $(2,0)$ with zero noise. Let $c=\beta p_2/p_1$. The condition becomes

$$
(c-1)(x^2+y^2)+4x-4\le0.
$$

For $c=2$ we get the disk $(x+2)^2+y^2\le8$. For $c=1$ we get $x\le1$. For $c=1/2$ we get the exterior $(x-4)^2+y^2\ge8$. The exterior contains $(4,3)$ and $(4,-3)$ but excludes their midpoint. The boundary is still a circle. A theorem about the convexity of an oval alone cannot tell a receiver which side has coverage.

## Prompt 6

**Zvi:** What about hyperbolic convexity?

**ChatGPT:**

Let’s keep your two stations on the real axis and allow receivers only in the upper half-plane $y>0$ with metric $ds^2=(dx^2+dy^2)/y^2$. A region is hyperbolically convex if the geodesic segment between any two of its points stays inside it. The geodesics here are vertical lines and semicircles centered on the real axis.

Look again at the three boundaries. Both circles have centers on the real axis, and the line $x=1$ is vertical. Inside this model each boundary is a complete hyperbolic line. Both closed sides of such a line are geodesically convex. One proof is to send the line to the imaginary axis by a hyperbolic isometry. Along any upper semicircle the horizontal coordinate varies monotonically from one endpoint of a segment to the other, so a segment with endpoints on the same side cannot cross that axis.

In particular the exterior from our last calculation has become a hyperbolic half-plane. The Euclidean counterexample used a point below the real axis. Even with both endpoints above it, a straight chord can enter the forbidden disk while the geodesic goes around it.

We kept the original Euclidean signal formula and changed the paths used to test its region. Replacing the distances in the propagation law would be a different physical model. The real-axis stations are ideal boundary points at infinite hyperbolic distance.

## Prompt 7

**Zvi:** In the case of polynomials, it is better to study the upper half-plane as a model of hyperbolic geometry, since in the Poincaré disk we have to use Möbius transformations acting on the polynomials. When the polynomials have real coefficients, the real axis is an axis of symmetry in the complex plane.

**ChatGPT:**

The upper half-plane does make the symmetry easy to read. For a real-coefficient polynomial $p(z)$, reflection across the real axis pairs the nonreal roots. A small distinction will matter in the next step. The roots of a single nonzero holomorphic polynomial are isolated. For an entire oval we need a real equation in two coordinates, such as $F(x,y)=|p(x+iy)|^2-c=0$. This particular $F$ is even in $y$. An arbitrary real bivariate polynomial need not have that symmetry. For example, $y-1=0$ reflects to $y+1=0$.

The disk is still available without losing algebraicity. Under $w=(z-i)/(z+i)$ the inverse is $z=i(1+w)/(1-w)$. For degree $d$,

$$
q(w)=(1-w)^d p\left(i\frac{1+w}{1-w}\right)
$$

is a polynomial. Inside the disk the denominator never vanishes, and the level equation becomes $|q(w)|^2=c|1-w|^{2d}$. The price is a less transparent formula. Real-axis reflection corresponds to $w\mapsto1/\bar w$ wherever defined, so paired roots generally sit on opposite sides of the unit circle.

For the curvature calculation I would stay in your half-plane. It keeps the height $y$ visible, and height is exactly what corrects the Euclidean curvature.

## Prompt 8

**Zvi:** I'd like to understand when Milnor's zero region is the boundary of a hyperbolically convex set.

**ChatGPT:**

Interpret the zero region as $Z=\{(x,y):y>0,\ F(x,y)=0\}$. Milnor’s bound addresses its topology. We can answer your geometric question exactly for a compact regular oval in the half-plane. Choose the sign of $F$ so that $F<0$ immediately inside the oval. With $K$ from our fourth exchange, the criterion is

$$
\boxed{yK-F_y(F_x^2+F_y^2)\ge0\quad\text{everywhere on the oval}.}
$$

**Where does the extra term come from?** Orient the curve with its interior on the left. Its Euclidean inward unit normal is $n=-\nabla F/\|\nabla F\|$. Write the unit tangent as $(\cos\theta,\sin\theta)$, so $n_y=\cos\theta$. For Euclidean arclength $s$, the hyperbolic unit tangent is $y(\cos\theta,\sin\theta)$. In the orthonormal frame $y\partial_x,y\partial_y$, moving horizontally rotates the frame toward the vertical at rate $\cos\theta$ per unit hyperbolic length. Thus the signed geodesic curvature is

$$
k_H=y\frac{d\theta}{ds}+\cos\theta
=y\,k_E+n_y
=\frac{yK-F_y\|\nabla F\|^2}{\|\nabla F\|^3}.
$$

As a sign check, at the top of a geodesic semicircle of radius $R$ we get $R(1/R)-1=0$. To see why the local sign suffices globally, map the half-plane into the Klein disk by

$$
(x,y)\longmapsto
\left(\frac{2x}{x^2+y^2+1},\frac{x^2+y^2-1}{x^2+y^2+1}\right).
$$

This smooth bijection takes geodesics to chords. At each point the curve and its tangent geodesic have the same velocity when suitably parametrized. Their acceleration difference transforms by the derivative alone because the second-derivative terms cancel. Thus bending toward the interior relative to the geodesic becomes bending toward the interior relative to a straight line. The Euclidean simple-closed-curve criterion now applies.

**Try an ellipse.** Set $F=x^2/4+(y-2)^2-1$. At the top $(0,3)$ its Euclidean inward curvature is $1/4$, so $k_H=3/4-1=-1/4$. The enclosed disk fails the test.

![A geodesic between two points on the ellipse rises above its top. The enlarged view shows the gap at the vertical axis.](figures/polynomial-geodesic.svg)

We can verify that failure independently. The points $(\pm\sqrt3,5/2)$ satisfy $F=0$. Their geodesic lies on $x^2+y^2=37/4$. At $x=0$ it reaches $\sqrt{37}/2>3$, outside the ellipse. In fact $F$ there is $(\sqrt{37}/2-2)^2-1>0$.

For a whole family $x^2/a^2+(y-h)^2/b^2=1$ with $h>b>0$, parametrize by $(a\cos t,h+b\sin t)$. Put $L^2=a^2\sin^2t+b^2\cos^2t$. Substitution gives

$$
k_H=\frac{a}{L^3}\bigl[bh+(b^2-a^2)\sin^3t\bigr].
$$

The minimum of the bracket is $bh-|b^2-a^2|$. So the exact condition is $bh\ge |a^2-b^2|$. For our ellipse, raising the center from height two to height three restores hyperbolic convexity without changing its degree, topology or Euclidean shape.

For several compact regular components, test each with its own inward side. If the intended region is a particular sublevel set, holes or disconnected pieces can still prevent global convexity. For singular or unbounded sets the Klein map still gives a direct test of the region by straight segments, even when the curvature formula is unavailable.

[Dialogue index](README.md)
