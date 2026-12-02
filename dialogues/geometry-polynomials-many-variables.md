# Polynomials in Many Variables

*High-Dimensional Geometry — Polynomials in Many Variables*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the fundamental theorem of algebra over the complex numbers $`\mathbb{C}`$ and over $`\mathbb{R}`$?

**Claude:**

**Over $`\mathbb C`$.** Every non-constant polynomial $`p(z)=a_nz^n+\dots+a_0`$ with complex coefficients ($`a_n\neq0`$) has a root in $`\mathbb C`$. By induction, it factors completely:
```math
p(z)=a_n\prod_{k=1}^n(z-z_k),
```
so it has exactly $`n`$ roots counted with multiplicity. In algebraic language, $`\mathbb C`$ is **algebraically closed**.

**Over $`\mathbb R`$.** A real polynomial need not have real roots ($`x^2+1`$). But its complex roots come in **conjugate pairs**: if $`p(z)=0`$ then $`p(\bar z)=\overline{p(z)}=0`$. Pairing $`(z-w)(z-\bar w)=z^2-2\,\mathrm{Re}(w)z+|w|^2`$ gives:
- every real polynomial factors into real **linear** factors and real **irreducible quadratic** factors (with negative discriminant);
- the number of real roots has the **same parity** as the degree, so odd-degree real polynomials always have a real root (also clear from the intermediate value theorem).

Counting real roots precisely is a separate problem. Descartes' rule of signs gives an upper bound for positive roots. Sturm sequences give the exact number of real roots in an interval.

**Proofs.** There are many, and none is purely algebraic; each uses some property of $`\mathbb R`$ such as completeness. Examples:
- *Analytic:* if $`p`$ had no zeros, $`1/p`$ would be a bounded entire function, hence constant by Liouville's theorem.
- *Topological:* the winding number of $`p(Re^{i\theta})`$ around $`0`$ is $`n`$ for large $`R`$ and $`0`$ for small $`R`$ if $`p`$ has no zeros, which is impossible for a continuous family.
- *Algebraic-with-a-pinch-of-analysis:* odd-degree real polynomials have roots, and Galois theory does the rest (Artin).

Gauss gave several proofs (1799–1849); Argand's 1806 argument is close to the modern analytic one.


## Prompt 2

**Zvi:** Now what about two-variable polynomials, i.e., $`P(x,y)`$?

**Claude:**

For two variables, the picture changes completely. A polynomial $`P(x,y)`$ has **infinitely many** zeros, and its zero set is a **curve**, not a finite set of points.

**Over $`\mathbb C`$:**
- **Factorisation still exists, but not into linear factors.** $`\mathbb C[x,y]`$ is a unique factorisation domain, so $`P=\prod P_i^{e_i}`$ with irreducible $`P_i`$. But irreducible polynomials of any degree exist (for example $`y^2-x^3-x`$).
- **The zero set** $`\{P=0\}\subset\mathbb C^2`$ of an irreducible $`P`$ is a complex algebraic curve: a Riemann surface with finitely many punctures and singular points. A smooth plane curve of degree $`d`$, completed in the projective plane, has genus
  ```math
  g=\frac{(d-1)(d-2)}{2}.
  ```
  Lines and conics are spheres, cubics are tori, and quartics have genus 3.
- **The analogue of "$`n`$ roots" is Bézout's theorem:** two curves of degrees $`m`$ and $`n`$ meet in $`mn`$ points (see the next answer).

**Over $`\mathbb R`$:**
- **The real zero set** $`\{P=0\}\subset\mathbb R^2`$ is a real algebraic curve. It consists of finitely many connected components: closed **ovals**, and unbounded branches that close up in the projective plane as **pseudo-lines** (there is one if $`d`$ is odd).
- **Harnack's theorem (1876):** a smooth real projective curve of degree $`d`$ has at most $`g+1=\frac{(d-1)(d-2)}{2}+1`$ components. Curves achieving the bound are called **M-curves**.
- **How the ovals can be nested** is the subject of **Hilbert's 16th problem**, part one. It is solved up to degree 7 and open beyond.
- The real zero set can be empty ($`x^2+y^2+1`$), a single point ($`x^2+y^2`$), or have isolated singular points. In that sense the real picture is much "wilder" than the complex one.


## Prompt 3

**Zvi:** What about Bézout's theorem and John Milnor's theorem?

**Claude:**

**Bézout's theorem (1779).** Let $`P(x,y)`$ and $`Q(x,y)`$ have degrees $`m`$ and $`n`$ and no common factor. Then the curves $`\{P=0\}`$ and $`\{Q=0\}`$ meet in **exactly $`mn`$ points** of the complex projective plane $`\mathbb{CP}^2`$, counted with intersection multiplicity.
- Over $`\mathbb C^2`$ (affine) or over $`\mathbb R^2`$ you only get **at most** $`mn`$, since some intersections are at infinity or are complex.
- **Example:** two circles have degree 2 each, so $`2\cdot2=4`$ intersections. But two real circles meet in at most 2 real points. The other two are the "circular points at infinity" $`(1:\pm i:0)`$, which every circle passes through.
- **For $`n`$ variables:** $`n`$ hypersurfaces of degrees $`d_1,\dots,d_n`$ in general position meet in $`d_1\cdots d_n`$ points of $`\mathbb{CP}^n`$.

**Milnor's theorem (1964), also Oleinik–Petrovskii (1949) and Thom (1965).** This bounds the **topology of real zero sets**. If $`V=\{x\in\mathbb R^n:P_1(x)=\dots=P_k(x)=0\}`$ with $`\deg P_i\le d`$, then the sum of the Betti numbers of $`V`$ satisfies
```math
\sum_ib_i(V)\le d\,(2d-1)^{n-1}.
```
In particular, the **number of connected components** is at most $`d(2d-1)^{n-1}`$. In the plane, this gives at most $`d(2d-1)`$ components.

**How they fit together.** The proof of Milnor's bound reduces to counting critical points, and *that* count is a Bézout-type bound. Generically, each bounded component of $`\{P=0\}`$ contains a critical point of some height function. The critical points are solutions of a polynomial system, and their number is at most a product of degrees.

**Why these bounds matter in computer science.** They control the complexity of semi-algebraic sets: arrangements, motion planning, lower bounds for algebraic decision trees (Ben-Or), and, relevant to your next question, the number of connected pieces of regions defined by polynomial inequalities, such as SINR reception zones.


## Prompt 4

**Zvi:** The simplest connected components of the zero set are boundaries of convex sets. Is there a theorem that describes when all connected components of the zero set are boundaries of convex sets?

**Claude:**

There is no single clean theorem, but there are two good answers: a **local** criterion that always applies, and a **global** class of polynomials for which convexity is built in.

**1. The local criterion: no inflection points.** A compact smooth component (oval) of $`\{P=0\}`$ bounds a convex region if and only if its curvature never changes sign, that is, it has **no real inflection points**. Inflection points are the intersections of the curve with its **Hessian curve**,
```math
H(P)=P_y^2P_{xx}-2P_xP_yP_{xy}+P_x^2P_{yy}=0
```
(in affine form; projectively, $`\det\nabla^2P=0`$ for the homogenised $`P`$). So:
- an oval is convex if and only if $`H(P)`$ does not change sign on it;
- by Bézout, a smooth curve of degree $`d`$ has at most $`3d(d-2)`$ complex inflection points, and by **Klein's theorem (1876)** at most $`d(d-2)`$ of them are real.

So "all components are convex" is a finite, checkable condition: the real curve $`\{P=0\}`$ meets $`\{H(P)=0\}`$ only where $`H`$ does not change sign on it. (A pseudo-line component is convex only if it is a straight line.)

**2. The global class: hyperbolic (real-zero) polynomials.** $`P`$ is **hyperbolic** with respect to a point $`e`$ if every line through $`e`$ meets $`\{P=0\}`$ in $`\deg P`$ real points (counted with multiplicity). Then:
- the region around $`e`$ bounded by the innermost oval is **convex**: the hyperbolicity cone, or "rigidly convex" set;
- in two variables, **Helton–Vinnikov (2007)**: $`P`$ is real-zero exactly when $`P(x,y)=\det(I+xA+yB)`$ for real symmetric matrices $`A,B`$. So the convex region is a **spectrahedron**, the feasible set of a linear matrix inequality;
- the real curve consists of $`\lfloor d/2\rfloor`$ **nested ovals**. Only the innermost bounds a convex set; the outer ones are "convex in the projective sense" but bound annuli.

**Examples where every component is convex:**
- products of definite quadrics, $`P=\prod_i(q_i(x,y)-1)`$, whose components are disjoint ellipses;
- sublevel sets of convex polynomials;
- SINR reception zones with uniform power, which is your next topic.


## Prompt 5

**Zvi:** What about SINR diagrams?

**Claude:**

SINR diagrams are a beautiful application of exactly this circle of ideas: zero sets of bivariate polynomials, convexity, and Milnor–Thom bounds.

**The model.** Stations $`s_1,\dots,s_n\in\mathbb R^d`$ transmit with powers $`\psi_i`$. The signal-to-interference-plus-noise ratio of station $`i`$ at a point $`p`$ is
```math
\mathrm{SINR}(s_i,p)=\frac{\psi_i\,\|p-s_i\|^{-\alpha}}{N+\sum_{j\neq i}\psi_j\,\|p-s_j\|^{-\alpha}},
```
with path-loss exponent $`\alpha`$ (typically 2 to 4) and background noise $`N`$. Station $`i`$ is heard at $`p`$ if $`\mathrm{SINR}\ge\beta`$, for a threshold $`\beta`$. The **reception zone** is $`H_i=\{p:\mathrm{SINR}(s_i,p)\ge\beta\}`$. The **SINR diagram** partitions space into the $`n`$ zones and a null zone where nothing is heard.

**Why polynomials.** For even $`\alpha`$ (say $`\alpha=2`$), clearing denominators turns $`\mathrm{SINR}\ge\beta`$ into a polynomial inequality $`F_i(x,y)\ge0`$ of degree $`O(n)`$. So the boundary of $`H_i`$ is a real algebraic curve.

**Results:**
1. **Uniform power** ($`\psi_i`$ all equal), $`\beta\ge1`$. Avin, Emek, Kantor, Lotker, Peleg and Roditty (JACM 2012) proved that **every reception zone is convex and fat** (it contains a ball and is contained in a ball of comparable radius). This gives efficient approximate point location ("which station do I hear?"). It is a case where *all* components of a zero set bound convex sets, as in the previous answer.
2. **Non-uniform power.** Kantor, Lotker, Parter and Peleg ("The Topology of Wireless Communication", STOC 2011 / JACM 2015) showed that **zones need not be convex or even connected**. Their bounds:
   - on a line ($`d=1`$): at most $`2n-1`$ connected cells in total, and the bound is attainable;
   - in $`\mathbb R^d`$: $`O(n^{d+1})`$ components in total, via **Milnor–Thom** applied to the degree-$`2n`$ polynomials $`F_i`$. Their lower-bound construction has $`\Omega(n)`$ cells for a single station, and they conjecture the truth is linear.
   - Lifting the network into $`\mathbb R^{d+1}`$ (stations on the hyperplane $`x_{d+1}=0`$), the zones become **connected**, and they satisfy a weaker convexity: **hyperbolic convexity** in the upper half-space model.
3. The interference function satisfies a **maximum principle**, and later work (the "minimum principle of SINR", Kantor, Lotker, Parter & Peleg) gives discretisation tools.

So SINR diagrams are a natural example where Euclidean convexity holds in the uniform case and fails in the non-uniform case, with hyperbolic convexity as the replacement. That leads directly to your next question.

![Map with four triangle markers, each inside a coloured convex region; white space where no station is received.](fig/geometry-polynomials-many-variables-p05-1.svg)

*Figure 1. An SINR diagram: each coloured region is the set of points where one station's signal exceeds the interference plus noise (SINR ≥ β = 1, path loss α = 2). The boundaries are zero sets of two-variable polynomials, and for uniform power the reception zones are convex, as Avin, Emek, Kantor, Lotker, Peleg and Roditty proved.*


## Prompt 6

**Zvi:** What about hyperbolic convexity?

**Claude:**

**Hyperbolic convexity** is convexity in which straight segments are replaced by **hyperbolic geodesics**. A set $`C\subseteq\mathbb H^n`$ is hyperbolically convex if, for any two points of $`C`$, the hyperbolic geodesic between them lies in $`C`$.

**In the different models:**
- **Klein (projective) model:** geodesics are straight chords. So hyperbolically convex sets are exactly the **Euclidean convex sets inside the ball**. Helly, Carathéodory and Radon hold verbatim.
- **Poincaré disk and upper half-space models:** geodesics are circular arcs and lines **orthogonal to the boundary**. In the upper half-space $`\{x_{n+1}>0\}`$, these are vertical half-lines and semicircles centred on the boundary hyperplane. Convexity looks different here than in Euclidean terms.

**Comparison with Euclidean convexity (upper half-plane):**
| set | Euclidean convex | hyperbolically convex |
|---|---|---|
| Euclidean disk in $`\{y>0\}`$ | ✓ | ✓ (it is a hyperbolic disk, with a different centre) |
| $`\{y\ge c\}`$ (horoball at $`\infty`$) | ✓ | ✓ |
| $`\{0<y\le c\}`$ | ✓ | ✗ (semicircles bulge above $`y=c`$) |
| region inside a semicircle centred on $`\mathbb R`$ | ✓ | ✓ (a hyperbolic half-plane) |
| region outside a semicircle | ✗ | ✓ (also a hyperbolic half-plane) |

So neither notion implies the other.

**Curvature criterion.** A smooth closed curve in $`\mathbb H^2`$ bounds a hyperbolically convex region if and only if its **hyperbolic geodesic curvature** is non-negative (with respect to the inward normal). In the upper half-plane,
```math
k_h=y\,\kappa_e+n_y,
```
where $`\kappa_e`$ is the Euclidean curvature and $`n_y`$ the $`y`$-component of the unit inward normal. For example, for a Euclidean circle of radius $`r`$ centred at height $`y_0>r`$, $`k_h=y_0/r>1`$ everywhere: it is a hyperbolic circle, of constant curvature $`\coth R_h`$.

**Why it suits SINR.** The stations lie on the boundary hyperplane $`x_{d+1}=0`$, and the signal from a station depends only on distance. The geometry "seen from the stations" is naturally hyperbolic, which is how the non-uniform zones regain a form of convexity when lifted to the upper half-space.


## Prompt 7

**Zvi:** In the case of polynomials, it is better to study the upper half-plane as a model of hyperbolic geometry, since in the Poincaré disk we have to use Möbius transformations acting on the polynomials. When the polynomials have real coefficients, the real axis is an axis of symmetry in the complex plane.

**Claude:**

I agree. For real polynomials the upper half-plane is the natural model, for three reasons:

1. **The symmetry matches.** For a polynomial with real coefficients, complex conjugation $`z\mapsto\bar z`$ (reflection in the real axis) maps zeros to zeros. The real axis is the mirror, and the upper half-plane is a fundamental domain: the zeros in $`\mathbb H`$ (plus the real zeros) determine everything. In the Poincaré disk, the mirror becomes a diameter or a circle, and the Cayley transform $`z\mapsto\frac{z-i}{z+i}`$ turns real coefficients into complex ones.

2. **The isometry group acts on real polynomials.** The orientation-preserving isometries of $`\mathbb H`$ are $`PSL(2,\mathbb R)`$, the Möbius maps with *real* coefficients. They act on polynomials of degree $`\le n`$ by
   ```math
   (g\cdot p)(z)=(cz+d)^n\,p\!\left(\frac{az+b}{cz+d}\right),
   ```
   which preserves real coefficients and real-rootedness. In the disk model, the isometries $`PSU(1,1)`$ have complex coefficients and do not act naturally on real polynomials.

3. **Stability theory lives there.** A polynomial with no zeros in $`\mathbb H`$ is **stable**. Real stable polynomials are exactly the real-rooted polynomials in one variable and the hyperbolic polynomials in several variables. The Lee–Yang and Pólya–Schur programmes (Borcea & Brändén) classify the linear operators preserving stability, all in the upper half-plane language.

For SINR this also matches the geometry. With stations on a line, the diagram is symmetric under reflection in that line, and lifting to $`\mathbb R^{d+1}`$ puts the stations on the boundary $`\{x_{d+1}=0\}`$ of an upper half-space, exactly as in Kantor–Lotker–Parter–Peleg.


## Prompt 8

**Zvi:** I'd like to understand when Milnor's zero region is the boundary of a hyperbolically convex set.

**Claude:**

Here is a concrete criterion for a component of $`\{P=0\}`$ to bound a hyperbolically convex region in the upper half-plane. It is the hyperbolic analogue of the Hessian test.

**Setup.** Let $`\gamma`$ be a compact smooth oval of $`\{P(x,y)=0\}`$ contained in $`\mathbb H=\{y>0\}`$, and suppose $`P<0`$ inside $`\gamma`$ (so $`\nabla P`$ points outward).

**Formulas.** With respect to the inward normal $`n=-\nabla P/|\nabla P|`$, the Euclidean curvature is
```math
\kappa_e=\frac{P_y^2P_{xx}-2P_xP_yP_{xy}+P_x^2P_{yy}}{|\nabla P|^3},
```
and $`n_y=-P_y/|\nabla P|`$. Hence the hyperbolic geodesic curvature $`k_h=y\kappa_e+n_y`$ is
```math
k_h=\frac{Q(x,y)}{|\nabla P|^3},\qquad
\boxed{\;Q=y\big(P_y^2P_{xx}-2P_xP_yP_{xy}+P_x^2P_{yy}\big)-P_y\big(P_x^2+P_y^2\big).\;}
```

**Criterion.** The oval $`\gamma`$ bounds a hyperbolically convex set if and only if
```math
Q\ge0\quad\text{on }\gamma .
```
- **Check:** for the circle $`P=x^2+(y-y_0)^2-r^2`$, $`Q=8r^2y_0>0`$. Euclidean circles in $`\mathbb H`$ are hyperbolically convex. ✓
- **Check (a local test on a line):** for the region $`\{y\ge c\}`$ take $`P=c-y`$ (negative on the region); then $`Q=1>0`$, convex (a horoball). For $`\{0<y\le c\}`$ take $`P=y-c`$; then $`Q=-1<0`$, not convex. ✓

**Counting hyperbolic inflection points.** $`Q`$ has degree at most $`3d-3`$ if $`\deg P=d`$. Hyperbolic inflection points, where $`k_h`$ changes sign, lie on $`\{P=0\}\cap\{Q=0\}`$. By **Bézout** there are at most $`d(3d-3)`$ of them (if $`P`$ and $`Q`$ share no component). The oval is hyperbolically convex exactly when it carries none at which $`Q`$ changes sign.

**Combining with Milnor.** $`\{P=0\}\cap\mathbb H`$ has at most $`d(2d-1)`$ components (Milnor). Each non-convex component must contain at least two sign changes of $`Q`$. So at most $`\frac{d(3d-3)}{2}`$ components can fail to be hyperbolically convex, and all the others are hyperbolically convex. That gives a quantitative answer to "when", in the spirit of Klein's bound for Euclidean inflections.

**Sufficient conditions** (easier to check than the criterion):
- **Invariance:** if $`P`$ is obtained from a polynomial whose relevant oval is hyperbolically convex by a real Möbius map (an isometry of $`\mathbb H`$), convexity is preserved. Hyperbolic convexity is $`PSL(2,\mathbb R)`$-invariant, while Euclidean convexity is not.
- **Hyperbolic sublevel sets:** if $`P=f-c`$ where $`f`$ is a geodesically convex function on $`\mathbb H`$ (for example, a positive combination of $`\cosh(\text{hyperbolic distance to a point})`$, which in coordinates is $`\frac{(x-a)^2+y^2+b^2}{2by}`$, with denominators cleared), then the sublevel sets are hyperbolically convex.
- **SINR-type polynomials:** the Kantor–Lotker–Parter–Peleg lifting produces exactly polynomials of this kind (distances to points on the boundary), and it would be natural to compare their hyperbolic convexity results with this curvature criterion. I haven't checked that their proofs go through $`Q`$; they argue geometrically.

**An open-ended direction.** Characterise the bivariate polynomials all of whose ovals in $`\mathbb H`$ satisfy $`Q\ge0`$. That would be a "hyperbolic Helton–Vinnikov" problem. I don't know of a classification, and it seems like a natural research question.
