# Brownian Motion

*Probability — Brownian Motion*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what Brownian motion is?

**Claude:**

**Brownian motion** is the mathematical model of a particle that is jostled by countless tiny, independent kicks: the erratic dance of pollen grains in water that Robert Brown saw under the microscope in 1827.

**Definition (standard one-dimensional Brownian motion, or Wiener process).** A stochastic process $`(B_t)_{t\ge0}`$ with
1. $`B_0=0`$;
2. **independent increments**: $`B_{t_1}-B_{t_0},\dots,B_{t_n}-B_{t_{n-1}}`$ are independent for $`t_0< t_1< \dots< t_n`$;
3. **Gaussian stationary increments**: $`B_t-B_s\sim\mathcal N(0,\,t-s)`$;
4. **continuous paths**: $`t\mapsto B_t`$ is continuous.

Equivalently, it is the centred Gaussian process with covariance $`\mathbb E[B_sB_t]=\min(s,t)`$ and continuous paths. In $`d`$ dimensions, take $`d`$ independent copies.

**History.** Bachelier (1900) used it to model stock prices. Einstein (1905) and Smoluchowski (1906) used it to explain Brown's observations and to measure Avogadro's number; Perrin confirmed this experimentally. Wiener (1923) built it rigorously as a measure on the space of continuous functions, the Wiener measure.

**Key properties:**
- **Scaling (self-similarity):** $`c^{-1/2}B_{ct}`$ is again a Brownian motion. Distance grows like $`\sqrt{t}`$, not $`t`$.
- **Rough paths:** almost surely nowhere differentiable, Hölder continuous of every order $`< \tfrac12`$ but not $`\tfrac12`$. The graph has Hausdorff dimension $`3/2`$.
- **Quadratic variation:** $`\sum (B_{t_{i+1}}-B_{t_i})^2\to t`$. This is the seed of Itô calculus.
- **Markov and martingale:** the future depends only on the present, and $`\mathbb E[B_t\mid\mathcal F_s]=B_s`$.
- **Heat equation:** $`u(t,x)=\mathbb E[f(x+B_t)]`$ solves $`\partial_tu=\tfrac12\partial_{xx}u`$. The generator of Brownian motion is $`\tfrac12\Delta`$.
- **Universality (Donsker):** rescaled random walks with finite variance converge to Brownian motion. This is the central limit theorem at the level of whole paths, and it is why Brownian motion appears everywhere.
- **Recurrence:** in dimensions 1 and 2 it returns arbitrarily close to its starting point forever; in dimensions $`\ge3`$ it escapes to infinity.

![Six jagged random paths starting at zero, mostly within a dashed parabola-shaped envelope.](fig/prob-brownian-motion-p01-1.svg)

*Figure 1. Simulated Brownian paths (sums of independent Gaussian steps). The variance grows linearly, so typical excursions stay within about ±√t (dashed); zooming in shows the same roughness at every scale.*


## Prompt 2

**Zvi:** Can you explain why the Möbius group is a symmetry of Brownian motion?

**Claude:**

There are two different, and both beautiful, senses in which Möbius maps are symmetries of Brownian motion: one acts on **space** (in the plane), the other on **time**.

**1. Space: conformal invariance of planar Brownian motion (Lévy).** Identify $`\mathbb R^2`$ with $`\mathbb C`$ and let $`f`$ be analytic. By Itô's formula, $`f(B_t)`$ has no drift, because the real and imaginary parts of $`f`$ are harmonic and $`\Delta\mathrm{Re}\,f=0`$. Its two coordinates have equal quadratic variation and zero covariation, by the Cauchy–Riemann equations. Hence
```math
f(B_t)=\tilde B\!\left(\int_0^t|f'(B_s)|^2\,ds\right),
```
for another complex Brownian motion $`\tilde B`$. **As traces (paths up to reparametrisation), planar Brownian paths are mapped to planar Brownian paths.** Möbius maps $`z\mapsto\frac{az+b}{cz+d}`$ are exactly the conformal automorphisms of the Riemann sphere, so they preserve planar Brownian motion. Since Brownian motion never hits the pole $`-d/c`$ (points are polar in 2D), $`f(B)`$ is defined for all times.

The reason is that the Laplacian is conformally covariant in 2D: $`\Delta(u\circ f)=|f'|^2(\Delta u)\circ f`$. Harmonic functions, harmonic measure and Brownian motion are all "conformal objects".

**2. Time: projective invariance (Lévy, again).** Brownian motion has the time symmetries
```math
B_t\ \mapsto\ c^{-1/2}B_{ct}\ \ (\text{scaling}),\qquad B_t\ \mapsto\ t\,B_{1/t}\ \ (\text{time inversion}).
```
These are Möbius maps of the time axis ($`t\mapsto ct`$ and $`t\mapsto1/t`$) combined with a multiplier. The general statement: for $`f(t)=\frac{at+b}{ct+d}`$, consider the transform $`X\mapsto(ct+d)\,X(f(t))`$. It maps the family of centred Gaussian Markov processes with covariance $`u(s)v(t)`$ for $`s\le t`$, $`u`$ and $`v`$ affine, to itself. That family contains Brownian motion, Brownian bridges and their relatives. For example,
```math
(1-t)\,B\!\left(\tfrac{t}{1-t}\right),\quad 0\le t<1,\quad\text{is a Brownian bridge}.
```
Check: for $`s< t`$, the covariance is $`(1-s)(1-t)\cdot\frac{s}{1-s}=s(1-t)`$. ✓

This is the probabilistic face of a classical fact. The **symmetry group of the heat equation** (the Schrödinger group; Lie 1881, Niederer 1972) contains $`SL(2,\mathbb R)`$ acting on space-time by
```math
(t,x)\mapsto\Big(\tfrac{at+b}{ct+d},\ \tfrac{x}{ct+d}\Big),
```
together with a Gaussian multiplier: the Appell transform. Brownian motion is the stochastic process of the heat equation, so it inherits this symmetry.


## Prompt 3

**Zvi:** So if I take a Brownian path $`B(t)`$ and a Möbius transformation $`f`$, is $`B(f(t))`$ or $`f(B(t))`$ also a Brownian path?

**Claude:**

It depends on which way you compose, and in which dimension.

**$`f(B(t))`$, a Möbius map on space:**
- **In the plane** (complex $`B`$): **yes, up to a time change.** $`f(B_t)=\tilde B(\tau_t)`$ with $`\tau_t=\int_0^t|f'(B_s)|^2ds`$, started at $`f(0)`$. The trace is a Brownian trace, but the speed is distorted: near the pole of $`f`$ the image moves very fast. It is a Brownian motion in law only after reparametrising time.
- **On the real line:** **no**, unless $`f`$ is affine. Itô's formula gives $`df(B)=f'(B)\,dB+\tfrac12 f''(B)\,dt`$. For a non-affine Möbius map the drift $`\tfrac12f''\neq0`$, and no time change removes a drift. In 1D, conformal symmetry collapses to $`x\mapsto ax+b`$.
- **In dimension $`d\ge3`$:** an inversion $`x\mapsto x/|x|^2`$ maps Brownian motion to a time change of a *conditioned* Brownian motion (a Doob $`h`$-transform with $`h(x)=|x|^{2-d}`$). That is close to a symmetry, but not one.

**$`B(f(t))`$, a Möbius map on time:** **no**, not by itself. A Möbius time change destroys the variance law $`\mathrm{Var}\,B_t=t`$: $`\mathrm{Var}\,B(f(t))=f(t)`$. You need the multiplier from before, $`(ct+d)\,B(f(t))`$, and even then the result is in general a different Gaussian Markov process, such as a Brownian bridge, not Brownian motion. The Möbius maps that send Brownian motion to Brownian motion this way are only:
```math
t\mapsto c\,t\ \ (\text{with factor }c^{-1/2})\qquad\text{and}\qquad t\mapsto 1/t\ \ (\text{with factor }t).
```
Indeed, for increasing $`f`$ with $`ad-bc=1`$, the covariance of $`(ct+d)B(f(t))`$ at $`s< t`$ is $`(as+b)(ct+d)`$. This equals $`s`$ only when $`b=c=0`$.

So the Möbius group *acts* on a family of Brownian-type processes, with Brownian motion a single point of an orbit, while in 2D it fixes the Brownian traces exactly.


## Prompt 4

**Zvi:** Suppose I start with the function $`h(t)=t`$. Now I apply countably infinite compositions of Möbius transformations to $`h`$. Let $`S`$ be the set of functions obtained by this process. What is the relation between Brownian motion and $`S`$?

**Claude:**

**Taken literally, the answer is: very little, because $`S`$ is tiny.**

- **Finite compositions** of Möbius maps are Möbius maps (it is a group), so they give $`h\mapsto f`$ with $`f(t)=\frac{at+b}{ct+d}`$. That is a 3-parameter family of rational functions of degree one.
- **Infinite compositions** $`f_1\circ f_2\circ\cdots`$ (as limits of partial compositions) either converge to a Möbius map, or degenerate to a function that is constant except at one point, or fail to converge. In matrix terms, normalised products of $`SL(2)`$ matrices either converge or collapse onto a rank-one matrix.

So $`S`$ consists of smooth (analytic) functions and degenerate step-like limits. **It has Wiener measure zero**, since Brownian paths are nowhere differentiable. No Brownian path is in $`S`$, or even in its uniform closure on a compact interval.

**Three ways infinite compositions of Möbius maps do lead to Brownian motion:**
1. **Infinitesimal random compositions.** Compose maps $`f_k=\mathrm{id}+\sqrt{\Delta t}\,\xi_k`$ that are each very close to the identity, with random Lie-algebra elements $`\xi_k`$. As $`\Delta t\to0`$ the products converge to **Brownian motion on the Möbius group** $`PSL(2,\mathbb R)`$: the solution of $`dg_t=g_t\circ dX_t`$, with $`X`$ a Brownian motion in the Lie algebra $`\mathfrak{sl}(2,\mathbb R)`$. Applying $`g_t`$ to the point $`i`$ gives **hyperbolic Brownian motion** in the upper half-plane, which is a time change of ordinary planar Brownian motion.
2. **Random products (Furstenberg).** Products of i.i.d. random Möbius maps behave like random walks in the hyperbolic plane. They escape to the boundary at a linear rate (the Lyapunov exponent), and fluctuations obey a central limit theorem. Brownian motion appears as the scaling limit.
3. **Loewner chains and SLE.** Schramm–Loewner evolution is an infinite composition of infinitesimal conformal maps of the half-plane, $`\partial_tg_t(z)=\frac{2}{g_t(z)-\sqrt\kappa B_t}`$, *driven by* a Brownian motion. These are not Möbius maps, but they are the conformal maps closest to them. This is the deepest known way in which "compositions of conformal maps plus Brownian motion" produce random curves.


## Prompt 5

**Zvi:** What I'd like to apply is a Möbius transformation on space, not on time. Brownian motion, viewed as a set of paths $`W`$, is a fixed point of the action of the Möbius group on sets of paths. I'd like to know whether there are other fixed points, and whether we can construct Brownian motion using the Möbius group.

**Claude:**

Good, this is the right setting: in the plane, the law of Brownian traces is invariant under Möbius maps acting on space. Here are both parts of your question.

**Other fixed points.**
- **Trivial ones.** Any union of orbits is invariant: all paths, all constant paths, all circles and lines (Möbius maps send circles to circles).
- **Interesting ones: conformally invariant random curves.** Requiring Möbius or conformal invariance *plus a Markov property* leaves exactly a one-parameter family: **SLE$`_\kappa`$**, $`\kappa>0`$ (Schramm 2000). Brownian motion is related to specific members. The outer boundary of a Brownian path is SLE$`_{8/3}`$-like, and loop-erased random walk converges to SLE$`_2`$.
- **Restriction measures.** Lawler, Schramm and Werner (2003) classified the random sets that are conformally invariant and satisfy the *restriction property* (conditioning to avoid a region equals conformally mapping it away). They form a one-parameter family, and the Brownian excursion is one member.
- **Loops.** The **Brownian loop measure** (Lawler & Werner 2004) is, up to a constant, the unique measure on loops that is conformally invariant and has the restriction property. Werner (2008) showed that the analogous measure on *simple* loops is also unique (the SLE$`_{8/3}`$ loops).

So Brownian motion is not the only fixed point, but it sits in a short list, and **symmetry plus one locality axiom pins it down**.

**Constructing Brownian motion from the Möbius group.** Yes, at least up to time change:
1. Run **Brownian motion on the group** $`G=PSL(2,\mathbb R)`$, the diffusion generated by the Casimir operator, which is invariant under the group action.
2. Look at the orbit of one point: $`Z_t=g_t\cdot i`$ in the upper half-plane $`\mathbb H`$. This is **hyperbolic Brownian motion**, with generator $`\tfrac12y^2\Delta`$.
3. The hyperbolic metric is conformal to the Euclidean one, so $`Z`$ is a **time change of planar Brownian motion**, run until it hits $`\mathbb R`$. That takes infinite hyperbolic time but finite Euclidean time.
4. The limit $`Z_\infty=\lim_t g_t\cdot i\in\mathbb R`$ has the Cauchy distribution: the Poisson kernel of $`\mathbb H`$, which is the harmonic measure.

In this sense the Brownian trace in a domain, up to the exit time, is the shadow of a random walk on the Möbius group.


## Prompt 6

**Zvi:** What is the Haar measure of the Möbius group?

**Claude:**

The Möbius groups are **unimodular** (left and right Haar measures coincide), and they have infinite total mass because they are not compact.

**$`PSL(2,\mathbb R)`$, the Möbius maps of the upper half-plane.** In the Iwasawa decomposition $`g=n_x\,a_y\,k_\theta`$, with
```math
n_x=\begin{pmatrix}1&x\\0&1\end{pmatrix},\quad a_y=\begin{pmatrix}\sqrt y&0\\0&1/\sqrt y\end{pmatrix},\quad k_\theta\in SO(2),
```
the point $`g\cdot i=x+iy`$ runs over $`\mathbb H`$ and $`\theta`$ is a rotation angle. Then
```math
d\mu(g)=\frac{dx\,dy}{y^2}\,d\theta .
```
That is hyperbolic area times arc length on the circle. In matrix entries $`g=\begin{pmatrix}a&b\\c&d\end{pmatrix}`$ with $`ad-bc=1`$, using $`(a,b,c)`$ as coordinates where $`a\ne0`$:
```math
d\mu=\frac{da\,db\,dc}{|a|} .
```

**$`PSL(2,\mathbb C)`$, the full Möbius group of the Riemann sphere.** In entries, using $`(a,b,c)\in\mathbb C^3`$ as coordinates,
```math
d\mu=\frac{d^2a\,d^2b\,d^2c}{|a|^2} .
```
Here $`d^2a`$ is Lebesgue measure on $`\mathbb C`$. Equivalently, $`G=KAN`$ with $`K=PSU(2)`$, and $`d\mu`$ is hyperbolic volume $`\frac{dx\,dy\,dt}{t^3}`$ on the upper half-space $`\mathbb H^3=G/K`$, times the Haar measure of $`K`$ (the rotation group).

**Why this matters.** Projected to $`G/K`$, Haar measure is the hyperbolic area or volume. It is the reason the hyperbolic Laplacian, and hence hyperbolic Brownian motion, is invariant under the group.


## Prompt 7

**Zvi:** So does the Möbius group have hyperbolic geometry?

**Claude:**

**Yes, Möbius groups and hyperbolic geometry are two descriptions of the same thing.**

- $`PSL(2,\mathbb R)`$ **is** the group of orientation-preserving isometries of the hyperbolic plane $`\mathbb H^2=\{y>0\}`$ with metric $`ds^2=\frac{dx^2+dy^2}{y^2}`$. The plane is the quotient $`G/K`$ by the stabiliser $`K=SO(2)`$ of $`i`$. In the disc model, the same group appears as $`PSU(1,1)`$.
- $`PSL(2,\mathbb C)`$ **is** $`\mathrm{Isom}^+(\mathbb H^3)`$. A Möbius map of the sphere extends uniquely (by the Poincaré extension) to an isometry of the hyperbolic ball whose boundary is that sphere.
- In general, the Möbius group of $`S^{n}`$ equals the isometry group of $`\mathbb H^{n+1}`$, which equals $`SO^+(n+1,1)`$.

**The dictionary between the two languages:**
| Möbius language | hyperbolic language |
|---|---|
| elliptic ($`\lvert\mathrm{tr}\,\rvert<2`$) | rotation about a point |
| parabolic ($`\lvert\mathrm{tr}\,\rvert=2`$) | rotation about an ideal boundary point |
| hyperbolic ($`\lvert\mathrm{tr}\,\rvert>2`$) | translation along a geodesic |
| circles orthogonal to $`\mathbb R`$ | geodesics |
| discrete subgroup (Fuchsian, Kleinian) | tiling, hyperbolic surface or 3-manifold |
| limit set of a Kleinian group | fractal boundary set |

The group itself also carries geometry. $`PSL(2,\mathbb R)`$ is the unit tangent bundle of $`\mathbb H^2`$, and its universal cover $`\widetilde{SL}(2,\mathbb R)`$ with a left-invariant metric is one of Thurston's eight 3-dimensional geometries.

For Brownian motion, this is why the previous construction worked. Brownian motion on $`G`$ projects to Brownian motion on $`\mathbb H^2`$. Because the hyperbolic metric is a conformal multiple of the Euclidean one, that is planar Brownian motion with a different clock.


## Prompt 8

**Zvi:** What kind of other groups similar to the Möbius group are there?

**Claude:**

**Close relatives (continuous groups):**
- **$`PSL(2,\mathbb C)`$:** the full Möbius group of the Riemann sphere. It is isomorphic to the **Lorentz group** $`SO^+(3,1)`$: Lorentz boosts act on the celestial sphere of directions by Möbius maps.
- **$`PSL(2,\mathbb R)\cong PSU(1,1)`$:** the subgroup preserving a circle. It acts on the upper half-plane, the disc and the circle.
- **$`SO(3)\cong PSU(2)`$:** the rotations of the sphere, the compact real form.
- **Higher-dimensional Möbius groups** $`\mathrm{M\ddot ob}(n)\cong SO^+(n+1,1)`$. By Liouville's theorem, in dimension $`\ge3`$ these are *all* conformal maps.
- **Projective groups** $`PGL(n+1)`$ acting on $`\mathbb{RP}^n`$ or $`\mathbb{CP}^n`$; the Möbius group is the case $`n=1`$.
- **The affine group** $`\{x\mapsto ax+b\}`$: the Borel subgroup of upper-triangular matrices. It is *not* unimodular; its left Haar measure is $`da\,db/a^2`$.
- **Infinite-dimensional groups.** The diffeomorphism group of the circle $`\mathrm{Diff}(S^1)`$, and its Lie algebra the Witt algebra with central extension the Virasoro algebra. In 2D, local conformal maps form an infinite-dimensional family; this is the setting of conformal field theory and SLE.
- **The Schrödinger group:** the symmetry group of the heat equation. It contains $`SL(2,\mathbb R)`$ acting on time projectively, plus Galilean boosts and translations. For Brownian motion as a function of time, this is the relevant group.

**Discrete subgroups:**
- **Modular group** $`PSL(2,\mathbb Z)`$: modular forms, continued fractions, the Farey tessellation.
- **Fuchsian groups** (discrete in $`PSL(2,\mathbb R)`$): hyperbolic surfaces.
- **Kleinian groups** (discrete in $`PSL(2,\mathbb C)`$): hyperbolic 3-manifolds and fractal limit sets.
- **Schottky groups:** generated by pairing circles; their limit sets are Cantor sets.


## Prompt 9

**Zvi:** What about the spectrum of Brownian motion?

**Claude:**

Brownian motion is **not stationary** ($`\mathrm{Var}\,B_t=t`$ grows), so the classical Wiener–Khinchin spectral density doesn't apply directly. There are three precise ways to talk about its spectrum, plus a fourth, multifractal sense.

**1. The power spectrum $`1/f^2`$ ("brown noise").** Brownian motion is the integral of white noise, which has a flat spectrum. Integration divides the spectrum by $`\omega^2`$:
```math
S_B(\omega)\ \text{"="}\ \frac{\sigma^2}{\omega^2} .
```
Rigorously, Brownian motion has stationary increments and a spectral representation
```math
B_t=\int_{\mathbb R}\frac{e^{i\omega t}-1}{i\omega}\,dZ(\omega),\qquad \mathbb E|dZ(\omega)|^2=\frac{d\omega}{2\pi},
```
where $`Z`$ is a complex Gaussian orthogonal random measure. The expected periodogram over $`[0,T]`$ behaves like $`1/\omega^2`$. Fractional Brownian motion with Hurst index $`H`$ has spectrum $`\propto|\omega|^{-(2H+1)}`$; $`H=\tfrac12`$ gives $`1/\omega^2`$.

**2. The spectrum of the covariance operator (Karhunen–Loève).** On $`[0,1]`$, the operator $`(Kf)(t)=\int_0^1\min(s,t)f(s)\,ds`$ has eigenvalues and eigenfunctions
```math
\lambda_k=\frac{1}{(k-\frac12)^2\pi^2},\qquad e_k(t)=\sqrt2\sin\!\big((k-\tfrac12)\pi t\big),
```
so
```math
B_t=\sum_{k\ge1}\sqrt{\lambda_k}\,\xi_k\,e_k(t),\qquad \xi_k\ \text{i.i.d. }\mathcal N(0,1).
```
This is a "Fourier series with random coefficients" (Wiener's original construction was of this type). The decay $`\lambda_k\sim k^{-2}`$ is again the $`1/f^2`$ law. It also explains the regularity: Hölder of every order $`< \frac12`$, because the coefficients decay like $`k^{-1}`$.

**3. The spectrum of the generator.** The semigroup $`P_tf(x)=\mathbb E f(x+B_t)`$ has generator $`\frac12\frac{d^2}{dx^2}`$, with purely continuous spectrum $`(-\infty,0]`$ on $`L^2(\mathbb R)`$ and Fourier modes $`e^{i\xi x}`$ as generalised eigenfunctions: $`P_t e^{i\xi x}=e^{-t\xi^2/2}e^{i\xi x}`$. On a bounded interval with boundary conditions, the spectrum becomes discrete, and the lowest eigenvalue governs the exit-time tail.

**4. The multifractal spectrum.** Almost surely Brownian motion has pointwise Hölder exponent $`\frac12`$ at almost every time; it is a monofractal (a few exceptional "fast" and "slow" points aside). Its singularity spectrum is essentially a single point, $`h=\tfrac12`$, unlike Lévy processes with jumps, which are genuinely multifractal.

![Noisy falling log-log spectrum with an orange fitted line of slope about minus two.](fig/prob-brownian-motion-p09-1.svg)

*Figure 2. Averaged periodogram of simulated Brownian paths (detrended). The power spectrum falls off as 1/f², the spectrum of integrated white noise; the fitted slope is close to −2.*


## Prompt 10

**Zvi:** What is the connection between Brownian motion and infinitely divisible distributions and processes?

**Claude:**

**Infinite divisibility.** A distribution $`\mu`$ is infinitely divisible if for every $`n`$ it is the law of a sum of $`n`$ i.i.d. variables: $`\mu=\mu_n^{*n}`$. The Gaussian is the prototype: $`\mathcal N(0,t)=\mathcal N(0,t/n)^{*n}`$.

**Processes: Lévy processes.** Processes with stationary independent increments (and right-continuous paths) are in one-to-one correspondence with infinitely divisible distributions, via $`\mathcal L(X_1)=\mu`$. Brownian motion is the Lévy process of the Gaussian. The others include Poisson, compound Poisson, Gamma, stable and Cauchy processes.

**The Lévy–Khintchine formula** gives every infinitely divisible law:
```math
\mathbb E\,e^{iuX_t}=e^{t\psi(u)},\qquad
\psi(u)=ibu-\frac{\sigma^2u^2}{2}+\int_{\mathbb R\setminus\{0\}}\big(e^{iux}-1-iux\mathbf 1_{|x|<1}\big)\,\nu(dx) .
```
Here $`b`$ is a drift, $`\sigma^2`$ the **Gaussian (Brownian) part**, and $`\nu`$ the **Lévy measure** describing jumps, with $`\int\min(1,x^2)\,\nu(dx)< \infty`$.

**The Lévy–Itô decomposition** gives the same thing at the level of paths:
```math
X_t=bt+\sigma B_t+\underbrace{\int_0^t\!\!\int_{|x|\ge1}x\,N(ds,dx)}_{\text{big jumps}}+\underbrace{\int_0^t\!\!\int_{|x|<1}x\,\big(N(ds,dx)-ds\,\nu(dx)\big)}_{\text{compensated small jumps}} .
```
So **Brownian motion is precisely the continuous part of every Lévy process**. It is also the *only* Lévy process with continuous paths, up to drift and scale.

**Further connections:**
- **Subordination (Bochner).** Brownian motion run with an independent increasing Lévy clock $`T_t`$ gives a new Lévy process $`B(T_t)`$. Examples: variance-gamma (Gamma clock), normal inverse Gaussian, and symmetric $`\alpha`$-stable processes (with a $`\frac\alpha2`$-stable clock).
- **Hitting times.** The first time Brownian motion reaches level $`a`$ is a $`\frac12`$-stable subordinator in $`a`$ (the Lévy distribution). Planar Brownian motion observed when it hits a line has a Cauchy distribution.
- **Limit theorems.** Infinitely divisible laws are exactly the possible limits of sums of small independent terms (Khintchine). With finite variance the limit is Gaussian, which leads to Brownian motion (Donsker). With heavy tails the limits are stable laws and stable Lévy processes.

![A smooth-looking blue random walk and an orange walk with occasional large jumps.](fig/prob-brownian-motion-p10-1.svg)

*Figure 3. Brownian motion is the only continuous Lévy process; other infinitely divisible laws give Lévy processes with jumps. A Cauchy (α = 1 stable) walk is dominated by rare huge steps.*


## Prompt 11

**Zvi:** What about the spectrum of infinitely divisible processes? I am especially interested in whether the Radon–Nikodym theorem applies to the spectrum.

**Claude:**

"Spectrum" can mean two things for infinitely divisible processes. In both readings the Radon–Nikodym theorem plays a real role.

**Reading 1: the jump spectrum, i.e. the Lévy measure $`\nu`$.** Physicists sometimes call $`\nu`$ the jump-size spectrum.
- **The Radon–Nikodym theorem applies.** It needs $`\sigma`$-finiteness, not finiteness. $`\nu`$ can have infinite total mass (infinitely many small jumps), but $`\int\min(1,x^2)\,\nu(dx)< \infty`$ makes it $`\sigma`$-finite on $`\mathbb R\setminus\{0\}`$.
- **Lebesgue decomposition:** $`\nu=\nu_{ac}+\nu_{sc}+\nu_{pp}`$. The absolutely continuous part has a Radon–Nikodym density $`k(x)=d\nu_{ac}/dx`$. Examples: $`\alpha`$-stable, $`k(x)=c_\pm|x|^{-1-\alpha}`$; Gamma, $`k(x)=e^{-x}/x`$ for $`x>0`$. The pure point part corresponds to jumps of fixed sizes, as in a Poisson process with $`\nu=\lambda\delta_1`$.
- **Radon–Nikodym on path space.** By a theorem in Sato's book (Thm 33.1), the laws of two Lévy processes on path space are equivalent if and only if they have the same Gaussian part, their Lévy measures are equivalent with $`\int\big(\sqrt{d\nu'/d\nu}-1\big)^2d\nu< \infty`$, and a drift condition holds. The density $`\frac{dP'}{dP}`$ is then explicit: an Esscher, or Girsanov-type, change of measure. For Gaussian processes there is the **Feldman–Hájek dichotomy**: two Gaussian measures are either equivalent or mutually singular, never anything in between.

**Reading 2: the spectral measure of a stationary infinitely divisible process.**
- **With second moments.** Wiener–Khinchin gives a spectral measure $`F`$ with $`r(\tau)=\int e^{i\tau\omega}F(d\omega)`$. By Lebesgue decomposition, $`F=F_{ac}+F_s`$. The spectral density is the Radon–Nikodym derivative $`f=dF_{ac}/d\omega`$. The Wold–Kolmogorov theory says the process is purely non-deterministic (unpredictable from its past) if and only if $`F`$ is absolutely continuous with $`\int\log f>-\infty`$ (Kolmogorov–Szegő).
- **Without second moments** (for example, stable processes): covariance and Wiener–Khinchin fail. Instead one writes $`X_t=\int f_t(x)\,M(dx)`$ with an infinitely divisible random measure $`M`$ (Maruyama 1970; Samorodnitsky & Taqqu). For stationary symmetric $`\alpha`$-stable processes, **Rosiński (1995)** showed that the kernel has the form\
$`\displaystyle f_t(x)=\pm\left(\frac{d(\mu\circ\phi_t)}{d\mu}(x)\right)^{1/\alpha} f_0(\phi_t(x)),`$\
for a non-singular flow $`\phi_t`$. **A Radon–Nikodym derivative sits in the middle of the spectral representation.** The Hopf decomposition of the flow into dissipative and conservative parts then splits the process into a mixed moving average and a part with long memory. This is the analogue of the absolutely continuous / singular split.

So yes: whichever "spectrum" you take, absolute continuity is the organising principle. The ac/singular dichotomy separates processes with short memory from those with long memory, and processes whose laws are mutually equivalent from those that are singular.


## Prompt 12

**Zvi:** What about the connection between Brownian motion and the fractional derivative?

**Claude:**

There are several precise connections, depending on whether the fractional derivative acts on the noise, on time, on space, or on the path itself.

**1. Fractional integration of white noise gives fractional Brownian motion.** Brownian motion is the integral of white noise. Integrating to a *fractional* order $`H-\frac12`$ instead gives fractional Brownian motion (Mandelbrot & Van Ness 1968):
```math
B_H(t)=\frac{1}{\Gamma(H+\frac12)}\int_{\mathbb R}\Big[(t-s)_+^{H-\frac12}-(-s)_+^{H-\frac12}\Big]\,dB(s),\qquad 0< H<1 .
```
This is the Weyl, or Riemann–Liouville, fractional integral. It is self-similar with $`B_H(ct)\overset d=c^HB_H(t)`$, has spectrum $`|\omega|^{-(2H+1)}`$, and has long memory for $`H>\frac12`$.

**2. A fractional time derivative gives subdiffusion.** The time-fractional heat equation
```math
{}^{C}\!D_t^{\beta}u=\tfrac12\partial_{xx}u,\qquad 0< \beta<1,
```
is solved by $`u(t,x)=\mathbb E f(x+B(\mathcal E_\beta(t)))`$. Here $`\mathcal E_\beta`$ is an inverse $`\beta`$-stable subordinator, independent of $`B`$. The particle is a Brownian motion that keeps getting *trapped* for heavy-tailed periods. Its mean squared displacement grows like $`t^{\beta}`$ instead of $`t`$. This is the continuous-time random walk limit of Metzler–Klafter and Meerschaert–Scheffler.

**3. A fractional space derivative gives Lévy flights.** Replacing $`\frac12\Delta`$ by $`-(-\Delta)^{\alpha/2}`$ gives the generator of the symmetric $`\alpha`$-stable Lévy process, for $`0< \alpha<2`$. The result is superdiffusion with heavy-tailed jumps. Combining (2) and (3) gives space-time fractional diffusion, $`B`$ replaced by stable processes, time-changed.

**4. Fractional derivatives of the path itself.** Brownian paths are Hölder of every order $`< \frac12`$. Correspondingly, the Riemann–Liouville derivative $`D^\gamma B`$ exists as a function for $`\gamma< \frac12`$ but not for $`\gamma\ge\frac12`$; there it exists only as a distribution. "Brownian motion has exactly half a derivative" is a fair slogan. White noise is $`D^1B`$, a distribution of regularity $`-\frac12-\varepsilon`$.

**5. Local time and fractional integrals.** The inverse local time at $`0`$ of Brownian motion is a $`\frac12`$-stable subordinator. Its inverse is $`\mathcal E_{1/2}`$, the clock in (2) with $`\beta=\frac12`$. So *Brownian motion's own time spent at zero generates the Caputo derivative of order $`\frac12`$*. A Brownian motion time-changed by the local time at $`0`$ of an independent Brownian motion solves $`{}^{C}\!D_t^{1/2}u=c\,\partial_{xx}u`$, where the constant $`c`$ depends on how local time is normalised. Its one-dimensional laws agree with those of the "iterated Brownian motion" $`B(|W_t|)`$, by Lévy's identity $`L_t\overset d=|W_t|`$.

The general pattern: **heavy-tailed waiting times ↔ fractional time derivatives, heavy-tailed jumps ↔ fractional space derivatives, long memory ↔ fractional integration of the noise.** Brownian motion is the common ancestor at $`\beta=1`$, $`\alpha=2`$, $`H=\frac12`$.
