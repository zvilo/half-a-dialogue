# Helly and Carathéodory Theorems

*High-Dimensional Geometry — Helly and Carathéodory Theorems*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I'd like to talk about the Helly and Carathéodory theorems.

**Claude:**

These are two of the three classical theorems of combinatorial convexity. The third, Radon's theorem, connects them.

**Carathéodory's theorem (1907).** If $`x\in\mathrm{conv}(X)`$ for $`X\subseteq\mathbb R^d`$, then $`x`$ is a convex combination of at most $`d+1`$ points of $`X`$.
- *Proof idea:* if $`x=\sum_{i=1}^k\lambda_ix_i`$ with $`k\ge d+2`$, the points are affinely dependent: $`\sum\mu_ix_i=0`$ with $`\sum\mu_i=0`$ and $`\mu\neq0`$. Move along $`\lambda-t\mu`$ until one coefficient hits zero.
- *Meaning:* convex hulls are unions of simplices, and $`d+1`$ is the "dimension" of convex combinations.

**Radon's theorem (1921).** Any $`d+2`$ points in $`\mathbb R^d`$ can be split into two groups whose convex hulls intersect.
- Example: four points in the plane form either a triangle with a point inside, or a quadrilateral whose diagonals cross.

**Helly's theorem (1913/1923).** Let $`C_1,\dots,C_N`$ be convex sets in $`\mathbb R^d`$, with $`N\ge d+1`$. If **every $`d+1`$** of them have a common point, then **all** of them have a common point.
- *Proof from Radon:* by induction, pick a point in each $`(N-1)`$-fold intersection and apply Radon to these points.
- *Infinite families* need compactness.

**Why $`d+1`$ is sharp.** In $`\mathbb R^d`$, the $`d+1`$ facet-hyperplanes of a simplex (or the facets as convex sets) have every $`d`$ intersecting, but not all $`d+1`$.

**Why these theorems matter:**
- **Linear programming:** an optimal solution is determined by at most $`d`$ constraints (a basis). Helly is why LP-type algorithms (Seidel, Clarkson, Sharir–Welzl) work in linear expected time in fixed dimension.
- **Statistics:** centrepoints and Tukey depth.
- **Colourful and fractional versions:** Bárány's colourful Carathéodory, the fractional Helly theorem, Tverberg's theorem. These lead to $`\varepsilon`$-nets and to learning theory, through VC dimension.
- **Topological Helly** (Helly 1930): the theorem holds for any family whose intersections are empty or contractible (homology cells). It doesn't need convexity at all, only topology. This will be important for your next question.

![Left: four overlapping translucent discs with their common region in black. Right: a blue convex hull of eight points with an orange triangle containing a star.](fig/geometry-helly-caratheodory-theorems-p01-1.svg)

*Figure 1. Helly's theorem (left): in the plane, if every three of a finite family of convex sets intersect, they all intersect. Carathéodory's theorem (right): any point in the convex hull of points in ℝᵈ is a convex combination of at most d + 1 of them. Both rest on straight segments being unique, which is what the dialogue tests in other geometries.*


## Prompt 2

**Zvi:** I'd like to know whether those theorems depend on the geometry; can they be true in Riemannian space when replacing the concept of a straight line with that of a geodesic?

**Claude:**

Yes, they depend on the geometry, and in an instructive way. Let me separate three settings.

**1. In $`\mathbb R^d`$ they depend only on the affine structure, not on the metric.** Any norm gives the same convex sets, because straight lines don't depend on the norm. So the theorems are about *which curves count as "lines"*, not about distances.

**2. On the sphere (non-unique geodesics) Helly fails.** On the circle $`S^1`$ ($`d=1`$), take three closed arcs of length $`0.9\pi`$ centred at $`0^\circ,120^\circ,240^\circ`$. Each arc is geodesically convex (shorter than $`\pi`$). Every two of them intersect, since the half-lengths $`81^\circ+81^\circ>120^\circ`$. But no point lies in all three, because every point is at least $`120^\circ`$ from one of the centres. So the Helly number is at least $`3>d+1=2`$. The problem is topological: the arcs cover a circle, and the "nerve" of the cover has a hole.

**3. Riemannian manifolds with unique geodesics (Hadamard manifolds).** These are complete, simply connected, with non-positive curvature: hyperbolic space $`\mathbb H^d`$, the space of positive definite matrices, and so on. Geodesics between any two points are unique, and geodesically convex sets are defined exactly as in $`\mathbb R^d`$.
- **Helly holds, with number $`d+1`$.** A Hadamard manifold is diffeomorphic to $`\mathbb R^d`$ (Cartan–Hadamard). Geodesically convex sets and their intersections are contractible. So the **topological Helly theorem** applies (for finite families of closed convex sets).
- **In constant curvature ($`\mathbb H^d`$), everything holds.** In the Beltrami–Klein model, hyperbolic geodesics are straight chords of the ball. So hyperbolic convex sets *are* Euclidean convex sets in the ball, and Helly, Radon and Carathéodory all hold verbatim with the same numbers.
- **In variable curvature, Carathéodory is the delicate one.** The proof uses *linear dependence*, which has no analogue. Geodesic "triangles" are not flat, so the convex hull of three points need not be a 2-dimensional surface. The hull is the result of iterating "add all geodesic segments", and the standard argument breaks down.

**Summary:** Helly is essentially *topological* and survives in uniquely geodesic manifolds. Carathéodory (and Radon) are *linear* and need more.


## Prompt 3

**Zvi:** So the central point is the uniqueness of the line or geodesic. That is, as long as there is a unique geodesic connecting any two points, do the theorems remain true?

**Claude:**

For **Helly**, yes. For **Carathéodory**, uniqueness alone is not enough.

**Helly: uniqueness is (essentially) sufficient.** Let $`M`$ be a complete Riemannian $`d`$-manifold in which any two points are joined by exactly one geodesic. Then:
1. That geodesic must be minimising (a minimising one always exists by completeness), so there are no conjugate points. So $`\exp_p`$ is a diffeomorphism and $`M\cong\mathbb R^d`$.
2. Geodesics depend continuously on their endpoints, so every geodesically convex set is contractible: slide it to one of its points along geodesics. Intersections of convex sets are convex.
3. By the topological Helly theorem, a finite family of closed convex sets with every $`d+1`$ intersecting has a common point.

So the Helly number is $`d+1`$. Hyperbolic space is an instance, and there it also follows directly from the Klein model.

**Carathéodory: you need geodesics to be "straight lines".** In $`\mathbb R^d`$ and $`\mathbb H^d`$, Carathéodory holds because geodesic convex hulls are unions of geodesic simplices, which are *totally geodesic* pieces of planes. In the Klein model this is literally linear algebra. By **Beltrami's theorem**, the Riemannian metrics whose geodesics can be mapped to straight lines (projectively flat metrics) are exactly the metrics of **constant curvature**. In variable curvature:
- the convex hull of three points is generally not a 2-dimensional surface;
- the linear-dependence argument has no analogue.

I don't know a theorem guaranteeing Carathéodory number $`d+1`$ in general Hadamard manifolds, and I wouldn't expect one. In fact, describing convex hulls of finite sets in variable negative curvature is a known difficulty in comparison geometry.

So my answer to "is uniqueness the central point?":
- **For Helly, yes:** uniqueness gives contractibility, and topology does the rest.
- **For Carathéodory, no:** what matters is *flatness* (projective flatness), which is much rarer.


## Prompt 4

**Zvi:** In your counterexample, you use hyperbolic space, but there are notions of hyperbolic convexity, hyperbolic subspaces, and so on. In fact, I think that in hyperbolic space $`\mathbb{H}^d`$ both theorems have equivalent versions that hold in $`\mathbb{H}^d`$.

**Claude:**

We agree about $`\mathbb H^d`$. In hyperbolic space both theorems hold with the same numbers. Use hyperbolic convexity (geodesic segments), hyperbolic half-spaces (bounded by totally geodesic hyperplanes) and hyperbolic convex hulls. The cleanest proof is the Beltrami–Klein model: it maps $`\mathbb H^d`$ to the open unit ball so that geodesics become straight chords. Then:
- hyperbolic convex sets are exactly the Euclidean convex sets inside the ball;
- hyperbolic convex hulls are Euclidean convex hulls;
- Helly, Radon and Carathéodory transfer immediately, with numbers $`d+1`$, $`d+2`$ and $`d+1`$.

To be precise about my examples: the counterexample (three arcs) was on the **circle**, where geodesics are not unique. I mentioned hyperbolic space as the case where everything *works*. The case where I said Carathéodory is delicate is **variable** curvature. There, no Klein-type model exists (by Beltrami's theorem, only constant curvature has one), and geodesic triangles are not flat.

So the picture is:
| space | geodesics | Helly | Carathéodory |
|---|---|---|---|
| $`\mathbb R^d`$, $`\mathbb H^d`$ | unique, projectively straight | ✓ ($`d+1`$) | ✓ ($`d+1`$) |
| Hadamard, variable curvature | unique | ✓ ($`d+1`$, topological) | not guaranteed |
| sphere $`S^d`$ | not unique | ✗ | ✗ (hulls are ill-defined) |


## Prompt 5

**Zvi:** Of course, I said to replace straight lines by geodesics, and so on. So now I ask again whether it is true: the central point is the uniqueness of the line or geodesic. That is, as long as there is a unique geodesic connecting any two points, do the theorems remain true?

**Claude:**

Let me answer it as directly as I can, with geodesics replacing lines throughout.

**Claim.** In a complete Riemannian $`d`$-manifold where every two points are joined by a **unique** geodesic:
1. **Helly's theorem holds, with Helly number $`d+1`$** (for finite families of closed geodesically convex sets).
2. **Carathéodory's theorem is not implied**, and neither is Radon's theorem with number $`d+2`$. They hold when the manifold has constant curvature.

**Why uniqueness is enough for Helly.** The manifold is $`\cong\mathbb R^d`$ and convex sets are contractible, so the topological Helly theorem applies. Alternatively, in abstract convexity theory (Levi 1951), the Helly number is at most the Radon number minus 1. But we don't need Radon here, because the topological route gives $`d+1`$ directly.

**Why uniqueness is not enough for Carathéodory.** Carathéodory is a statement about *how convex hulls are built*: every point of the hull lies in a hull of $`d+1`$ points. In $`\mathbb R^d`$ that rests on linear dependence. In a uniquely geodesic manifold:
- the hull of $`k`$ points is built by iterating "connect by geodesics", and it may take many iterations;
- nothing forces a point of the hull to lie in the hull of only $`d+1`$ of the original points.

When geodesics are projectively straight, that is, in constant curvature by Beltrami, the linear proof transfers. Otherwise the standard proof fails, and I know of no general theorem replacing it.

**The conceptual summary:** *Helly is topological, Carathéodory is linear.* Uniqueness of geodesics delivers the topology but not the linearity. If you want a Carathéodory theorem that works in every uniquely geodesic space, you have to change the notion of convex combination. Riemannian centres of mass do exactly that, as we can discuss.


## Prompt 6

**Zvi:** You are mixing up Radon's theorem and Carathéodory's theorem.

**Claude:**

Let me keep them carefully apart. They are different statements, and I used Radon only as a route to Helly, not as a substitute for Carathéodory:

| theorem | statement in $`\mathbb R^d`$ | number | proof uses |
|---|---|---|---|
| **Carathéodory** | a point of $`\mathrm{conv}\,X`$ is a convex combination of $`\le d+1`$ points of $`X`$ | $`d+1`$ | affine dependence |
| **Radon** | any $`d+2`$ points split into two parts with intersecting hulls | $`d+2`$ | affine dependence |
| **Helly** | if every $`d+1`$ convex sets meet, all meet | $`d+1`$ | Radon (or topology) |

**How they relate:**
- **Radon ⇒ Helly**, in any convexity structure: Helly number $`\le`$ Radon number $`-1`$ (Levi 1951).
- **Carathéodory is independent of both**, in abstract convexity spaces. There are convexity spaces with small Helly number and large Carathéodory number, and vice versa. The three numbers are related only by inequalities (Eckhoff, Jamison). In $`\mathbb R^d`$ all three come from affine dependence, which is why they are usually taught together and easily blurred.
- **In a uniquely geodesic manifold:** Helly holds by topology, without Radon. Radon and Carathéodory both need the linear (projective) structure. That is why I grouped them as "the linear ones": they *fail or survive together* in the examples we discussed. They are still different theorems.

If anything in my last answer read as if Radon's theorem were Carathéodory's, this table is the precise version.


## Prompt 7

**Zvi:** Can you replace “linear combination” (which uses straight lines) with “Riemannian center of mass” (Karcher mean)?

**Claude:**

Yes, and it's a very good idea. With the Riemannian centre of mass, **Carathéodory comes back, with number $`d+1`$, in every Hadamard manifold**.

**Definition.** For points $`x_1,\dots,x_k\in M`$ and weights $`w`$ in the simplex $`\Delta_k`$, the **weighted Karcher (Fréchet) mean** is
```math
b(w)=\arg\min_{y\in M}\ \sum_iw_i\,d(y,x_i)^2 .
```
In a Hadamard manifold, $`d(\cdot,x)^2`$ is strictly geodesically convex, so $`b(w)`$ exists and is unique (Karcher 1977). Define the **Karcher hull**
```math
K(X)=\{b(w):w\in\Delta\}.
```
In $`\mathbb R^d`$, $`b(w)=\sum w_ix_i`$ and $`K(X)=\mathrm{conv}\,X`$.

**Theorem (Carathéodory for Karcher hulls).** Every $`b\in K(X)`$ is the Karcher mean, with suitable weights, of at most $`d+1`$ points of $`X`$.

**Proof.** The mean $`b`$ is characterised by the first-order condition
```math
\sum_iw_i\,\log_b(x_i)=0\quad\text{in }T_bM\cong\mathbb R^d,
```
where $`\log_b=\exp_b^{-1}`$. So $`0`$ is a convex combination of the vectors $`v_i=\log_b(x_i)`$. By the *Euclidean* Carathéodory theorem in the tangent space, $`0=\sum_{j\in J}w'_jv_j`$ with $`|J|\le d+1`$. Then $`b`$ is a critical point of the strictly convex function $`\sum_{j\in J}w'_jd(\cdot,x_j)^2`$, hence its unique minimiser. So $`b`$ is the Karcher mean of $`\{x_j\}_{j\in J}`$ with weights $`w'`$. ∎

**The trick:** linearise at the point itself. The tangent space at $`b`$ is a genuine vector space, and the barycentre condition is linear there.

**Caveats:**
- $`K(X)`$ is in general **not geodesically convex**, and it can be smaller than the geodesic convex hull. So this is a different notion of "convex hull", one tailored to averaging. In $`\mathbb H^d`$, Karcher means are *not* the Klein-model linear combinations, though both hulls agree on the edges (the weighted mean of two points lies on their geodesic).
- The same proof works wherever the mean is unique and characterised by the gradient condition: CAT(0) spaces (Sturm 2003), and small enough balls in any Riemannian manifold.
- Jensen's inequality also holds for these barycentres in CAT(0) spaces.

So the "right" generalisation of linear combinations to curved spaces is the barycentre. With it, Carathéodory survives, though Helly-type statements for Karcher hulls would need separate work.


## Prompt 8

**Zvi:** So, in Einstein's world, where time travel is possible, the laws don't hold.

**Claude:**

I'd put it differently. Time travel isn't really what breaks these theorems; the obstruction is non-uniqueness of geodesics, which happens much more commonly in general relativity.

**In flat spacetime (special relativity) everything holds.** Minkowski space is $`\mathbb R^4`$ with an indefinite metric, but its geodesics are straight lines. As we saw, Helly, Radon and Carathéodory depend only on the affine structure, so they hold verbatim, whatever the metric's signature.

**In curved spacetime the problems start well before time travel:**
- **Gravitational lensing** means two events can be joined by *several* light-like geodesics (multiple images of a quasar). So geodesics are not unique, and geodesic convexity becomes ambiguous.
- **Some pairs of events are joined by no geodesic at all.** That happens in de Sitter space, for example, for some spacelike-separated points.
- **Locally things are fine.** Every point of a Lorentzian manifold has a *convex normal neighbourhood* (Whitehead's theorem), in which geodesics are unique and the Euclidean-type theorems can be applied in local coordinates.

**Time travel (closed timelike curves)** adds a *causal* pathology, as in Gödel's universe or inside a rotating Kerr black hole. That breaks the ordering "earlier/later" and related causal-convexity notions (causal diamonds, globally hyperbolic regions). It is not specifically what destroys Helly or Carathéodory. A spacetime with no time travel can still have lensing and non-unique geodesics.

So the accurate statement is: *in a general relativistic spacetime, global Helly-type theorems for geodesic convexity can fail, because geodesics need not exist or be unique. Locally they hold, and in flat spacetime they hold globally.*


## Prompt 9

**Zvi:** I want to know whether it is possible to generalize LP to all spaces with unique geodesics.

**Claude:**

Partly, yes. It depends on which part of LP you want to keep. Let me split LP into its ingredients.

**What generalises: the combinatorial core (LP-type problems).** Sharir–Welzl's LP-type framework needs only:
1. constraints whose intersection is "convex";
2. an objective with a unique minimiser on each feasible set;
3. a bounded **combinatorial dimension**: the number of constraints that determine the optimum.

Helly-type theorems give (3). In a uniquely geodesic $`d`$-manifold, Helly holds with number $`d+1`$. So problems such as *minimise a strictly geodesically convex function (or a Busemann function, see below) over an intersection of geodesically convex sets* are LP-type, with combinatorial dimension $`\le d+1`$. They are solvable in expected linear time in fixed dimension by Clarkson's or Seidel's algorithms, given primitive operations. A concrete example is the smallest enclosing ball (the Riemannian 1-centre) in a Hadamard manifold.

**What generalises: the convex-optimisation view.** Geodesically convex optimisation on Riemannian manifolds is a mature field (Udriste 1994; Zhang & Sra 2016; Boumal 2023). Gradient descent, Newton's method and interior-point ideas extend, with curvature appearing in the convergence rates.

**What does not generalise directly:**
- **Half-spaces.** In $`\mathbb R^d`$ the constraints are half-spaces bounded by hyperplanes. In variable curvature, **totally geodesic hypersurfaces generally don't exist**, so there are no "half-spaces" in the strict sense. Substitutes: sublevel sets of convex functions, such as *horoballs*, the sublevel sets of Busemann functions.
- **Linear objectives.** There is no linear functional. The best analogue is the **Busemann function**, a "distance to a point at infinity".
- **Vertices and the simplex method.** Optima need not lie at vertices (see the example of hyperbolic programming later). The combinatorics of pivoting is gone.
- **Duality.** LP duality uses linearity (Farkas' lemma). Lagrangian duality for geodesically convex problems is subtle and is an active research topic.

**Summary:** in uniquely geodesic spaces, you keep LP's *combinatorial dimension* (Helly) and its *convexity*, but lose half-spaces, vertices, pivoting and clean duality. Hadamard manifolds are the natural setting, and constant curvature ($`\mathbb H^d`$) is the case closest to classical LP.


## Prompt 10

**Zvi:** Can you relate Lie algebras and Hadamard manifolds?

**Claude:**

The bridge is **symmetric spaces of non-compact type**. They are the most important Hadamard manifolds, and they are built entirely from Lie algebras.

**The construction.** Let $`G`$ be a semisimple Lie group (for example $`SL(n,\mathbb R)`$ or $`SO(n,1)`$) and $`K`$ a maximal compact subgroup ($`SO(n)`$). Then $`M=G/K`$ is a Hadamard manifold. At the Lie-algebra level:
- **Cartan decomposition:** $`\mathfrak g=\mathfrak k\oplus\mathfrak p`$, with $`[\mathfrak k,\mathfrak k]\subseteq\mathfrak k`$, $`[\mathfrak k,\mathfrak p]\subseteq\mathfrak p`$ and $`[\mathfrak p,\mathfrak p]\subseteq\mathfrak k`$.
- $`T_oM\cong\mathfrak p`$, and **geodesics** through the base point are $`t\mapsto\exp(tX)\cdot o`$ for $`X\in\mathfrak p`$.
- **Curvature** is a Lie bracket: $`R(X,Y)Z=-[[X,Y],Z]`$ for $`X,Y,Z\in\mathfrak p`$. Sectional curvature $`-\|[X,Y]\|^2\le0`$ (with the normalisation given by the Killing form). Non-positive curvature is *built into* the algebra.
- **Flats:** maximal abelian subalgebras $`\mathfrak a\subseteq\mathfrak p`$ exponentiate to totally geodesic copies of $`\mathbb R^r`$, where $`r`$ is the rank. The **Weyl group** acts on $`\mathfrak a`$ by reflections, and the permutohedra from our earlier discussion reappear as convex hulls of Weyl orbits (Kostant's convexity theorem).

**Examples:**
- $`\mathbb H^n=SO(n,1)/SO(n)`$, of rank 1, with negative curvature.
- $`P_n=GL(n,\mathbb R)/O(n)`$, the positive definite matrices with metric $`\mathrm{tr}\big((A^{-1}dA)^2\big)`$, of rank $`n`$. Its geodesics are $`A^{1/2}e^{tX}A^{1/2}`$. Its Karcher mean is the **matrix geometric mean**, widely used for covariance matrices in statistics, radar and brain–computer interfaces (Bhatia 2007).

**Beyond symmetric spaces.** Heintze (1974) showed that every *homogeneous* negatively curved manifold is a solvable Lie group with a left-invariant metric. Its Lie algebra has a derivation whose eigenvalues all have positive real part. So homogeneous Hadamard manifolds are classified by Lie-algebraic data too.

For our LP discussion: in a symmetric space, geodesics, convexity and Busemann functions are all computable by matrix exponentials. This is the setting where "LP on Hadamard manifolds" is most concrete.


## Prompt 11

**Zvi:** Why not use the geodesic distance as the objective function?

**Claude:**

You can, and it gives a perfectly good convex program. But it plays the role of a *quadratic*, or norm, objective, not a *linear* one. Here is the distinction.

**Distance to a point: convex, like $`\|x-p\|`$.** In a Hadamard manifold, $`x\mapsto d(x,p)`$ is geodesically convex and $`d(x,p)^2`$ is strictly convex. So
```math
\min_{x\in C}d(x,p)
```
over a geodesically convex set $`C`$ has a unique solution: the **projection** of $`p`$ onto $`C`$. That's well posed and LP-type. But it's the analogue of a *least-squares* or projection problem: the optimum is typically on the boundary, but not at a vertex, and the level sets are spheres.

**Maximising distance is non-convex.** $`\max_{x\in C}d(x,p)`$ is a *concave-type* problem: hard in general, with optima at extreme points.

**The analogue of a linear function comes from distance too.** Move $`p`$ to infinity along a geodesic ray $`\gamma`$ and renormalise:
```math
b_\gamma(x)=\lim_{t\to\infty}\big(d(x,\gamma(t))-t\big).
```
This is the **Busemann function**. In $`\mathbb R^d`$, $`b_\gamma(x)=-\langle x,v\rangle+\text{const}`$, which is exactly a linear function. Its level sets are hyperplanes, the limit of spheres of growing radius. In a Hadamard manifold:
- $`b_\gamma`$ is convex and 1-Lipschitz, with $`|\nabla b_\gamma|=1`$ everywhere;
- its level sets are **horospheres**, and its sublevel sets **horoballs**, which are convex.

**So:**
| Euclidean | Hadamard manifold |
|---|---|
| $`\Vert x-p\Vert `$ (projection) | $`d(x,p)`$ |
| linear $`c\cdot x`$ | Busemann $`b_\gamma(x)`$ |
| hyperplane | horosphere (level set of $`b_\gamma`$) |
| half-space | horoball, or a half-space bounded by a totally geodesic hypersurface (when one exists) |

Geodesic distance is exactly the right ingredient. Taking it to infinity is what gives you the linear analogue.


## Prompt 12

**Zvi:** What is the relationship between Busemann functions, LP on Hadamard Manifolds, and machine learning?

**Claude:**

Busemann functions are the bridge between "LP on Hadamard manifolds" and modern **hyperbolic machine learning**. Here is how they connect.

**1. Why hyperbolic geometry in ML at all.** Hierarchical data (trees, taxonomies, social networks) embeds with low distortion into $`\mathbb H^d`$, because hyperbolic volume grows exponentially, like trees. Nickel & Kiela (2017) embedded WordNet in a few hyperbolic dimensions better than in hundreds of Euclidean ones.

**2. Linear models become Busemann models.** Every classical linear tool needs a "linear functional", and in $`\mathbb H^d`$ the natural one is a Busemann function:
- **Classification and SVMs.** Hyperbolic hyperplanes (totally geodesic) give hyperbolic SVMs (Cho et al. 2019) and hyperbolic multinomial logistic regression (Ganea, Bécigneul & Hofmann 2018). An alternative uses horospheres, the level sets of Busemann functions, as decision boundaries.
- **Prototype learning.** "Hyperbolic Busemann learning" (Ghadimi Atigh, Keller-Ressel & Mettes 2021) places class prototypes at *ideal points* on the boundary of the ball and scores examples by Busemann functions. That is a linear classifier in hyperbolic clothing.
- **Dimensionality reduction.** HoroPCA (Chami et al. 2021) projects along horospheres, which are geodesically consistent, generalising PCA's linear projections.

**3. Training is Riemannian convex optimisation.** These models are trained by Riemannian SGD or Adam. Within a convex region, many of the sub-problems are LP-type in the sense we discussed: a Busemann objective over intersections of horoballs or half-spaces, with combinatorial dimension bounded by Helly.

**4. Hadamard manifolds beyond hyperbolic space.** SPD-matrix manifolds (covariance descriptors in vision and EEG) use Karcher means, Riemannian classifiers ("minimum distance to Riemannian mean") and Busemann functions on symmetric spaces.

**The common thread.** LP in $`\mathbb R^d`$ is "linear objective, half-space constraints". The Hadamard analogue is "Busemann objective, horoball or totally geodesic half-space constraints". ML has independently rediscovered exactly these objects as the building blocks of hyperbolic neural networks.


## Prompt 13

**Zvi:** Can you give me an example of hyperbolic programming?

**Claude:**

"Hyperbolic programming" has two meanings. Here is an example of each.

**Meaning 1: optimisation over hyperbolicity cones (Güler 1997; Renegar 2006).** A homogeneous polynomial $`p`$ is *hyperbolic* with respect to a direction $`e`$ if $`t\mapsto p(x-te)`$ has only real roots for every $`x`$. Its *hyperbolicity cone* $`\Lambda_+`$ (the component of $`\{p>0\}`$ containing $`e`$) is convex (Gårding 1959). A hyperbolic program is
```math
\min\ c\cdot x\quad\text{s.t.}\quad Ax=b,\ x\in\Lambda_+ .
```
It includes LP ($`p=\prod x_i`$), second-order cone programming (the Lorentz form $`x_0^2-\sum x_i^2`$) and SDP ($`p=\det`$).

*A small example:* take $`p=e_2(x)=x_1x_2+x_1x_3+x_2x_3`$, hyperbolic with respect to $`(1,1,1)`$, whose cone is $`\{e_1\ge0,\ e_2\ge0\}`$. Solve
```math
\min\ x_1+2x_2\quad\text{s.t.}\quad x_3=1,\ x\in\Lambda_+(e_2).
```
Substitute $`u=x_1+1`$, $`v=x_2+1`$. Then $`e_2\ge0`$ becomes $`uv\ge1`$ (with $`u,v>0`$), and the objective is $`u+2v-3`$. The minimum is at $`u=\sqrt2`$, $`v=1/\sqrt2`$: $`x^*=(\sqrt2-1,\ \tfrac1{\sqrt2}-1,\ 1)`$, with value $`2\sqrt2-3\approx-0.172`$. The optimum lies on the curved boundary of the cone, not at a vertex.

**Meaning 2: "LP" in hyperbolic space (Busemann objective).** In the upper half-plane $`\mathbb H^2=\{y>0\}`$, the Busemann function toward the ideal point $`\infty`$ is $`b(z)=-\log y`$. So "maximise height" is the linear-type objective. Constraints are hyperbolic half-planes, bounded by geodesics (vertical lines and semicircles centred on the real axis).
- *Problem:* maximise $`y`$ subject to $`|z|\le1`$ (inside the unit semicircle) and $`x\ge\frac12`$ (right of the vertical geodesic).
- *Solution:* the height on the semicircle is $`\sqrt{1-x^2}`$, which decreases for $`x\ge\frac12`$. So the optimum is at the corner $`z^*=\frac12+\frac{\sqrt3}{2}i`$, with value $`b=-\log\frac{\sqrt3}2`$.
- *Drop the constraint $`x\ge\frac12`$,* and the optimum moves to $`z^*=i`$, the top of the semicircle: the **middle of an edge**, not a vertex.

This illustrates the earlier point. The combinatorial dimension is still small (here one or two active constraints), but optima need not be vertices. The problem is LP-type, not "simplex-type".


## Prompt 14

**Zvi:** From what I understand, the critical points are an unblocked direction and the uniqueness of geodesics. Therefore, LP cannot be generalized to finite fields. The question is, what does it mean to have a Galois closure of a finite field?

**Claude:**

I agree with the conclusion that LP doesn't extend to finite fields, but the obstruction is a little more basic than geodesics: **finite fields cannot be ordered**. In $`\mathbb F_p`$, $`1+1+\dots+1=0`$, so no ordering compatible with addition exists. Without order there is no "between", hence no convexity, no half-spaces and no LP.

What survives is the *affine* part. Affine subspaces of $`\mathbb F_q^d`$ still satisfy a Helly-type theorem by dimension counting: if every $`d+1`$ of a finite family of affine subspaces meet, all meet. And LP itself works over **any ordered field** ($`\mathbb Q`$, the real algebraic numbers, Puiseux series). The simplex method and duality use only the field operations and the order.

**The algebraic and Galois closure of a finite field.**
- **Every finite extension of $`\mathbb F_q`$ is Galois and cyclic.** $`\mathbb F_{q^n}/\mathbb F_q`$ has Galois group $`\mathbb Z/n`$, generated by the Frobenius $`x\mapsto x^q`$. So the "Galois closure" of a finite extension of a finite field is the extension itself; nothing needs to be added.
- **The algebraic closure** is the union of all finite extensions:
  ```math
  \overline{\mathbb F}_q=\bigcup_{n\ge1}\mathbb F_{q^{n}}=\bigcup_{n}\mathbb F_{q^{n!}},
  ```
  ordered by divisibility: $`\mathbb F_{q^m}\subseteq\mathbb F_{q^n}`$ if and only if $`m\mid n`$. It is countably infinite, yet every element lies in a finite subfield.
- **Its absolute Galois group** is the profinite completion of $`\mathbb Z`$:
  ```math
  \mathrm{Gal}(\overline{\mathbb F}_q/\mathbb F_q)\cong\hat{\mathbb Z}=\varprojlim_n\mathbb Z/n\mathbb Z ,
  ```
  topologically generated by Frobenius.

**Does the closure help with convexity?** No: $`\overline{\mathbb F}_q`$ still has characteristic $`p`$, so it still can't be ordered. Contrast this with the reals. The real closure of an ordered field (Artin–Schreier) is exactly the right setting for LP and convexity, and by Tarski's transfer principle, linear and semialgebraic geometry over any real closed field behaves like geometry over $`\mathbb R`$. So the natural "closure" for convexity is the *real* closure, not the algebraic one.

**A finite-characteristic substitute** for convexity is the *tropical* or non-Archimedean world. LP over valued fields such as Puiseux series has a tropical shadow, which is ordered (via the valuation), and tropical convexity has its own Helly and Carathéodory theorems.


## Prompt 15

**Zvi:** Are there similar theorems in graph theory?

**Claude:**

Yes, there is a rich theory. Graphs carry several natural "convexities", and each has its own Helly, Radon and Carathéodory numbers.

**1. Subtrees of a tree: Helly number 2.** Any family of pairwise-intersecting subtrees of a tree has a common vertex. This is the "1-dimensional" Helly theorem. It characterises **chordal graphs**: a graph is chordal if and only if it is the intersection graph of subtrees of a tree (Gavril 1974). That characterisation underlies tree decompositions and the efficient algorithms on graphs of bounded treewidth.

**2. Geodesic convexity in graphs.** Call $`C\subseteq V`$ convex if it contains every shortest path between its vertices. Then:
- **Trees and median graphs** (which include hypercubes and grid graphs) have Helly number 2.
- **In the hypercube $`Q_d`$**, connecting to our earlier discussion, the convex sets are exactly the **subcubes**. Pairwise-intersecting subcubes always share a vertex: in each coordinate they never demand both 0 and 1.
- Radon and Carathéodory numbers of graph convexities have been studied extensively (Duchet; Jamison; Pelayo's book *Geodesic Convexity in Graphs*). Computing them is often NP-hard.

**3. Helly graphs and clique Helly graphs.** A graph is *Helly* if its family of balls has the Helly property (every pairwise-intersecting family of balls has a common vertex). Helly graphs are exactly the graphs that are absolute retracts. They are the discrete analogue of injective metric spaces, and they play a role in geometric group theory (Helly groups).

**4. Lattice points (discrete geometry).** **Doignon's theorem (1973):** for convex sets intersected with $`\mathbb Z^d`$, the Helly number is $`2^d`$. Integer programming has combinatorial dimension $`2^d`$ instead of $`d+1`$ for this reason.

**5. Topological and colourful versions on complexes.** Kalai and Meshulam proved topological colourful Helly theorems for families whose nerves are $`d`$-Leray simplicial complexes. This is the combinatorial-topology generalisation, and it includes the hypergraph versions.

**The general principle:** a Helly number measures how "tree-like" or "low-dimensional" a convexity is. Trees, median graphs and hypercubes behave like dimension 1 (Helly number 2). Lattices behave exponentially worse. Hadamard manifolds behave like $`\mathbb R^d`$, which is consistent with our earlier finding that Helly is topological.
