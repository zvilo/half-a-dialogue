# Helly and Carathéodory Theorems

*High-Dimensional Geometry — Helly and Carathéodory Theorems*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I'd like to talk about the Helly and Carathéodory theorems.

**ChatGPT:**

Imagine a triangle drawn on a sheet of paper. Keep the three sides as separate closed segments. Every pair meets, yet no point belongs to all three. Now erase the sides and retain just the vertices. Their centroid lies in the filled triangle, yet no pair of vertices can generate it by taking a weighted average.

These two experiments explain why the number three appears twice.

* **Helly.** If a finite family of convex sets in $\mathbb R^d$ has empty intersection, some subfamily of at most $d+1$ already has empty intersection.
* **Carathéodory.** If $x\in\mathrm{conv}(S)$ in $\mathbb R^d$, then $x\in\mathrm{conv}(T)$ for some $T\subseteq S$ of size at most $d+1$.

Helly gives you a short explanation of failure. Carathéodory gives you a short recipe for success. The triangle shows both bounds are sharp in the plane. In dimension $d$, use the facets and the vertices of a $d$-simplex respectively. Its centroid has all $d+1$ barycentric coordinates positive, whereas every proper face forces at least one coordinate to vanish.

## Prompt 2

**Zvi:** I'd like to know whether those theorems depend on the geometry; can they be true in Riemannian space when replacing the concept of a straight line with that of a geodesic?

**ChatGPT:**

Yes. We should first decide which part of a geodesic plays the role of a segment. I will use a shortest path between the endpoints and, if several exist, require a convex set to contain all of them. The geodesic hull is the intersection of all such convex supersets.

On an open hemisphere of the unit sphere, draw the ray from the sphere’s center through each point and intersect it with the tangent plane at the pole. Great circles lie in planes through the center, so their short arcs become straight segments. This projection transfers both theorems to the hemisphere, even though distances are distorted.

Now allow the whole sphere. On the ordinary two-sphere take four open hemispheres with inward normals at the vertices of a regular tetrahedron centered at zero. Any three contain the antipode of the omitted normal, since distinct unit normals have dot product $-1/3$. All four would require four positive dot products whose sum is zero. That is impossible.

Thus a common hemisphere supports the planar bound of three. On the entire sphere even four individually convex regions can defeat it.

## Prompt 3

**Zvi:** So the central point is the uniqueness of the line or geodesic. That is, as long as there is a unique geodesic connecting any two points, do the theorems remain true?

**ChatGPT:**

Uniqueness settles which segment to include. To see what else is needed, try proving Helly for **open** convex sets in a complete, uniquely minimizing Riemannian $d$-manifold without boundary.

Fix a point $p$ in a nonempty intersection. Slide every $x$ in that intersection toward $p$ along its segment. Convexity keeps the motion inside. Completeness in finite dimensions makes closed bounded balls compact, so minimizing segments with converging endpoints have convergent subsequences, and uniqueness forces the same limit. The motion is therefore continuous. Every nonempty intersection contracts to a point, as does the whole manifold.

Suppose a minimal empty subfamily has $m\ge 3$ members. Every proper subfamily meets. Its nerve, the complex recording which subfamilies meet, is precisely the boundary of an $(m-1)$-simplex. By the nerve theorem the union has the homology of a sphere of dimension $m-2$. An open subset of this contractible noncompact $d$-manifold ($d>0$) has no homology in degrees $d$ or higher. Hence $m-2<d$, giving $m\le d+1$.

That argument uses topology, continuity and dimension. It gives no recipe for discarding points from a representation of $x$. Hyperbolic space is a useful place to examine that second issue.

## Prompt 4

**Zvi:** In your counterexample, you use hyperbolic space, but there are notions of hyperbolic convexity, hyperbolic subspaces, and so on. In fact, I think that in hyperbolic space $\mathbb{H}^d$ both theorems have equivalent versions that hold in $\mathbb{H}^d$.

**ChatGPT:**

Both versions hold in $\mathbb H^d$. Hyperbolic space would be an invalid counterexample. Your insistence on using its own convexity is decisive here.

Represent a point on the hyperboloid by $(t,u)$ with $t^2-\|u\|^2=1$ and $t>0$. The Klein map sends it to $u/t$ in the open unit ball. A hyperbolic line is cut out by a two-dimensional linear plane through the origin. Intersect that plane with $t=1$ and you get an ordinary line. Consequently the map takes each geodesic segment **onto** the Euclidean segment joining its images.

For a bijection $K$ with this property in both directions,

$$
K\left(\bigcap_i C_i\right)=\bigcap_i K(C_i),\qquad
K(\mathrm{conv}_{\mathbb H} S)=\mathrm{conv}_{\mathbb R} K(S).
$$

The second identity follows by mapping convex supersets forward and backward. No points escape through the boundary because the open ball is convex. Apply Euclidean Helly to the first identity and Euclidean Carathéodory to the second. The same simplex examples fit inside a small ball, so both bounds are sharp.

There is a subtlety worth keeping. Along a diameter, hyperbolic distance $s$ from the origin corresponds to Klein coordinate $\tanh s$. The midpoint at distance $s/2$ generally does not map to half the endpoint coordinate. The proof needs the segment as a set, without its speed.

## Prompt 5

**Zvi:** Of course, I said to replace straight lines by geodesics, and so on. So now I ask again whether it is true: the central point is the uniqueness of the line or geodesic. That is, as long as there is a unique geodesic connecting any two points, do the theorems remain true?

**ChatGPT:**

Let me separate three precise claims.

1. **Unique segments alone give a uniform finite bound.** False. In the Hilbert space $\ell^2$, take $n$ coordinate vectors. Their average needs all $n$ because deleting vector $i$ forces coordinate $i$ to vanish. The $n$ opposite facets of their simplex also form a minimal empty family. This works for every $n$.
2. **In fixed finite dimension, unique minimizers give the open-set Helly bound under the Riemannian hypotheses above.** Yes, by the contraction argument. The infinite-dimensional example says nothing against this.
3. **The same contraction proves a $d+1$ bound for arbitrary geodesic hulls.** It does not. Here is the precise difficulty. Starting with $S_0=S$, form $S_{k+1}$ by joining all pairs in $S_k$. The increasing union is convex, since any two of its points occur together at some finite stage. It is exactly the hull. A construction at stage $k$ may involve $2^k$ leaves. We need a way to shorten the construction while keeping its output fixed.

A chart that straightens all segments supplies that reduction. Uniqueness gives us a well-defined construction at each stage. I have not established a universal fixed-dimensional Riemannian hull bound from uniqueness, and the Hilbert example is no counterexample to that narrower conjecture. Your next suggestion about means will let us prove a precise support bound for a different construction.

## Prompt 6

**Zvi:** You are mixing up Radon's theorem and Carathéodory's theorem.

**ChatGPT:**

I did conflate two different jobs for affine dependence. Here is how to tell them apart even when the algebra looks identical.

**Radon** starts with $d+2$ points and asks us to *find* a point common to the convex hulls of two disjoint nonempty groups. Choose a nonzero dependence $\sum_i a_i p_i=0$ with $\sum_i a_i=0$, possible because the lifted vectors $(p_i,1)$ lie in $\mathbb R^{d+1}$. Move the negative terms to the other side and divide by the common positive mass. The two convex combinations now agree. Assign any unused points arbitrarily to complete the partition.

**Carathéodory** starts with a *prescribed* point $x=\sum_i w_i p_i$, where all retained weights are positive and sum to one. If there are more than $d+1$ terms, use such a dependence and set

$$
s=\min_{a_i>0}\frac{w_i}{a_i},\qquad w_i'=w_i-sa_i.
$$

No weight goes negative. At least one becomes zero. Both the total weight and $x$ stay fixed. Repeat until at most $d+1$ terms remain.

For a square, Radon can discover the crossing of the diagonals. If you hand me a point a little to the left of that crossing, producing the crossing again would fail your Carathéodory problem.

## Prompt 7

**Zvi:** Can you replace “linear combination” (which uses straight lines) with “Riemannian center of mass” (Karcher mean)?

**ChatGPT:**

Yes, and your proposal tells us **where to do the linear algebra**. Work at the point we want to preserve.

On a Hadamard manifold, meaning a complete simply connected Riemannian manifold of nonpositive sectional curvature, let $x$ minimize

$$
F(y)=\tfrac12\sum_i w_i d(y,p_i)^2,\qquad w_i\ge0,\quad \sum_i w_i=1.
$$

For finite data the minimum exists and is unique. Squared distance grows at infinity and is strongly convex along geodesics. Its first variation gives

$$
\nabla F(x)=-\sum_i w_i\log_x(p_i)=0.
$$

Here $\log_x(p_i)$ is the initial velocity of the segment run in one unit of time. Zero lies in the convex hull of these velocities in the ordinary vector space $T_xM$. Apply Carathéodory there. At most $d+1$ velocities with new weights still balance to zero. Strong convexity turns that balance back into the same unique mean. The new weights may differ from the original ones.

Why distinguish this from the whole hull? Take $\mathbb H^2\times\mathbb R$. Choose $A,B$ at hyperbolic distance $r>0$ from $O$ on perpendicular rays, and let $M$ be their midpoint. Write $m=d(O,M)$. Let $C$ lie opposite $M$ through $O$ at distance $m$. Lift $A,B$ to height $1$ and $C$ to height $-1$. Two successive midpoints give $(M,1)$ and then $(O,0)$.

For $(O,0)$ to be a single weighted mean, vertical balance forces weight $1/2$ on $C$. Horizontal symmetry forces $1/4$ each on $A,B$. The positive horizontal contribution along the bisector is $r/(2\sqrt2)$, while the opposing contribution is $m/2$. They differ. In curvature $-1$, the hyperboloid midpoint gives $\tanh m=\tanh r/\sqrt2$, so strict concavity of $\tanh$ on positive arguments yields $m<r/\sqrt2$.

We have a hull point that no single choice of weights on these three points produces as a mean. This disproves equality of the two constructions. It does not disprove a bound on the number of hull generators.

## Prompt 8

**Zvi:** So, in Einstein's world, where time travel is possible, the laws don't hold.

**ChatGPT:**

A closed timelike curve would undermine a global ordering of events by a strictly increasing time coordinate. Follow such a curve once and that coordinate would have to be larger than itself. That is a genuine obstruction, but it concerns causality.

Even flat Minkowski spacetime, with no closed timelike curves, shows why the preceding proof needs revision. In units with light speed one, the interval $-t^2+\|u\|^2$ takes both signs and vanishes on nonzero lightlike vectors. Minimizing it over all events for a single observation already gives infimum $-\infty$ along the time axis. Our squared-distance argument fails before time travel enters the picture.

Yet Minkowski spacetime also has an underlying affine space. Ordinary affine convex sets there obey Helly and Carathéodory with bound five in four dimensions. And a spacelike slice may carry a positive definite metric to which Riemannian arguments apply. General relativity admits some solutions with closed timelike curves. Their existence in a model settles neither of those convexity questions.

## Prompt 9

**Zvi:** I want to know whether it is possible to generalize LP to all spaces with unique geodesics.

**ChatGPT:**

We can formulate an optimization problem everywhere you suggest. To retain the familiar guarantees of linear programming, we must decide which properties to preserve.

Call $f$ geodesically convex when $f(\gamma(t))\le(1-t)f(\gamma(0))+tf(\gamma(1))$ along constant-speed minimizing segments. Minimize such an $f$ subject to $g_i(x)\le0$ with each $g_i$ geodesically convex. The feasible set contains the segment between any two feasible points. If a better point existed, moving even a little toward it would improve the objective. So every local minimum is global.

Demanding **equality** along every segment is much stronger. For a smooth function it forces the Hessian to vanish, hence its gradient is parallel. In hyperbolic space of dimension at least two a nonzero parallel field is impossible. Its curvature pairing with an orthogonal direction would have to vanish, contradicting negative sectional curvature. Only constants survive that definition of affine objective.

One LP idea does transfer beautifully. Suppose the constraints are feasible but adding $f<t$ makes them infeasible. Whenever Helly applies with bound $d+1$, any small infeasibility witness must include $f<t$. Thus at most $d$ original constraints already certify that the value cannot fall below $t$. This gives a short certificate for each threshold. Finding it efficiently is a separate algorithmic problem.

## Prompt 10

**Zvi:** Can you relate Lie algebras and Hadamard manifolds?

**ChatGPT:**

A concrete bridge is the space of symmetric positive definite matrices. Think of each matrix as a nonsingular covariance matrix. An invertible change of coordinates acts by $P\mapsto GPG^\top$. Every $P$ is reached from $I$ by taking $G=P^{1/2}$, and the transformations fixing $I$ are orthogonal. Thus the space is $GL(n,\mathbb R)/O(n)$.

Differentiate the action at the identity. The velocity is $X+X^\top$. Skew-symmetric matrices generate rotations that fix $I$, while symmetric matrices give every tangent direction. With bracket $[X,Y]=XY-YX$, two symmetric directions have a skew-symmetric bracket. Their failure to commute carries geometric information.

With the affine-invariant metric $\langle U,V\rangle_P=\mathrm{tr}(P^{-1}UP^{-1}V)$ this is a Hadamard manifold. Its segment is

$$
P^{1/2}(P^{-1/2}QP^{-1/2})^tP^{1/2},\qquad 0\le t\le1.
$$

For diagonal matrices each diagonal entry interpolates geometrically. Halfway from $\mathrm{diag}(1,9)$ to $\mathrm{diag}(4,1)$ we get $\mathrm{diag}(2,3)$. Taking logarithms of the diagonal entries turns this whole family into a Euclidean flat. General Hadamard manifolds need not have a transitive symmetry group, so this Lie algebra description uses extra symmetry.

## Prompt 11

**Zvi:** Why not use the geodesic distance as the objective function?

**ChatGPT:**

Distance is an excellent objective if you have a target. Given a nonempty closed convex feasible set $C$ in a Hadamard manifold, minimizing $d(p,x)$ over $C$ gives the unique metric projection of $p$. Squaring the distance preserves the minimizer and removes the kink at $p$.

Indeed, if two distinct points $u,v$ both achieved distance $R$, their feasible midpoint $m$ would satisfy

$$
d(p,m)^2\le R^2-\tfrac14 d(u,v)^2<R^2.
$$

That contradiction proves uniqueness. Existence follows in finite dimensions by restricting the search to a compact ball through any feasible candidate.

What if you want a direction instead of a target? In the Euclidean plane put the target at $(T,0)$. Rationalization gives

$$
\sqrt{(T-x)^2+y^2}-T
=\frac{-2Tx+x^2+y^2}{\sqrt{(T-x)^2+y^2}+T}\longrightarrow -x.
$$

The subtracted constant changes no optimizer for finite $T$. A distant target therefore recovers a directional objective in the limit. On unbounded sets, passing to the limit can lose the minimizer entirely.

## Prompt 12

**Zvi:** What is the relationship between Busemann functions, LP on Hadamard Manifolds, and machine learning?

**ChatGPT:**

The limit you just motivated has a name. For a unit-speed ray $\gamma$ define

$$
b_\gamma(x)=\lim_{T\to\infty}\bigl(d(x,\gamma(T))-T\bigr).
$$

The triangle inequality makes the expression decrease with $T$ and bounds it below by $-d(x,\gamma(0))$. In a Hadamard manifold each distance function is convex along geodesics, so the finite pointwise limit is convex too. Along the ray, $b_\gamma(\gamma(s))=-s$. Its sublevel sets are horoballs.

Consider a hierarchy embedded in the hyperbolic upper half-plane. For the upward ray $(0,e^T)$, the score is $b(x,y)=-\log y$. The points $(0,2)$ and $(100,2)$ tie despite their separation. The score records progress toward one ideal endpoint and discards transverse information. That is both its usefulness as a feature and its limitation.

For fixed ideal directions, compute a vector of such scores for each observation. A linear classifier on these fixed features can be trained by ordinary convex methods. Alternatively, impose upper bounds on several scores when locating a new point. Their intersection is geodesically convex. Learning the directions themselves changes the optimization problem, and reversing a score inequality can destroy convexity. These distinctions matter when translating the analogy into a learning algorithm.

## Prompt 13

**Zvi:** Can you give me an example of hyperbolic programming?

**ChatGPT:**

Let us solve both problems that go by this name.

**Optimization in hyperbolic space.** In the upper half-plane with metric $(dx^2+dy^2)/y^2$, minimize $-\log y$ in the closed hyperbolic ball of radius $\log 2$ about $(0,1)$. The distance formula gives

$$
\cosh d((0,1),(x,y))=\frac{x^2+y^2+1}{2y}\le \frac54.
$$

Completing the square yields $x^2+(y-5/4)^2\le(3/4)^2$. The highest point is $(0,2)$, so the optimum is $-\log 2$. The Euclidean center of the drawn disk differs from its hyperbolic center.

![The feasible disk has bottom height one half, Euclidean center at five quarters, hyperbolic center at one, and optimum at two.](figures/helly-horoball.svg)

**Hyperbolic polynomial programming.** Take $p(t,x,y)=t^2-x^2-y^2$. It is hyperbolic in direction $(1,0,0)$ because shifting $t$ by $s$ gives real roots $s=-t\pm\sqrt{x^2+y^2}$. The closed cone on the positive side is $t\ge\sqrt{x^2+y^2}$. Minimize $t$ subject to this cone and $x+y=2$. Since $4\le2(x^2+y^2)$, the optimum is $\sqrt2$, attained at $x=y=1$.

The second example is a second-order cone program in a real vector space. Its name refers to real roots of a polynomial. The first uses the metric of a curved plane.

## Prompt 14

**Zvi:** From what I understand, the critical points are an unblocked direction and the uniqueness of geodesics. Therefore, LP cannot be generalized to finite fields. The question is, what does it mean to have a Galois closure of a finite field?

**ChatGPT:**

An unblocked direction along which cost decreases indefinitely is precisely what can prevent a finite optimum. A bounded triangle has no such direction and supports perfectly good linear programs. The obstacle over a finite field is more basic. No total order compatible with field addition and multiplication exists. We would need $1>0$, hence $p$ copies of $1$ would sum to something positive, yet in characteristic $p$ their sum is zero.

We can still solve linear equations over $\mathbb F_2$ and minimize the ordinary integer number of nonzero coordinates of a solution. For $x_1+x_2+x_3=1$ modulo two, the possible weights are one and three. The minimum is one. The cost lives in an ordered set outside the field.

A **Galois closure** is relative to an extension. For $\mathbb F_{q^n}/\mathbb F_q$ the polynomial $X^{q^n}-X$ splits in the larger field with every element as a root. Its derivative is $-1$, so the roots are distinct. The extension is already Galois, with cyclic group generated by $x\mapsto x^q$ of order $n$. Its Galois closure is itself.

If you mean adjoining *every* algebraic element, that gives the algebraic closure $\bigcup_{n\ge1}\mathbb F_{q^n}$ inside a fixed algebraic closure. Two stages fit inside the stage indexed by their least common multiple. This supplies all algebraic roots while preserving the same characteristic and the same obstruction to ordering.

## Prompt 15

**Zvi:** Are there similar theorems in graph theory?

**ChatGPT:**

Trees give an especially clean answer. Call a vertex set convex if it contains every shortest path between its vertices. In a tree the nonempty convex sets are exactly the connected subtrees.

**Helly number two.** Root the tree. Each nonempty subtree has a unique vertex nearest the root, its top. In a finite pairwise intersecting family choose a subtree whose top $a$ is deepest. For any other subtree choose a shared vertex $z$. Both tops lie on the root-to-$z$ path. The other top is at or above $a$, so the path from it to $z$ contains $a$. Thus every subtree contains $a$. The proof actually finds a common vertex.

**Carathéodory number at most two.** Fix one generator $s$. The union of paths from $s$ to all other generators, including the trivial path to itself, is connected and lies inside every connected set containing the generators. It is exactly their hull. Each of its vertices therefore needs at most two generators.

Now take the complete graph $K_n$. Every pair still has a unique shortest path, a single edge. Every vertex subset is convex. The $n$ sets obtained by deleting one different vertex each have empty total intersection, although every $n-1$ meet. The Helly number grows to $n$, while the Carathéodory number drops to one because each set equals its hull.

That is a useful test of your original intuition. Unique shortest paths coexist with arbitrarily large Helly numbers in graphs. A tree supplies an extra fact the proof uses explicitly. The ancestors of a vertex are totally ordered along one path.

[Dialogue index](README.md)
