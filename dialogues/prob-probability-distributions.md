# Probability Distributions

*Probability — Probability Distributions*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what the Bernoulli distribution is?

**Claude:**

The **Bernoulli distribution** is the distribution of a single yes/no experiment: a random variable $`X`$ that takes the value 1 ("success") with probability $`p`$ and 0 ("failure") with probability $`1-p`$, for some $`0\le p\le1`$:
```math
P(X=1)=p,\qquad P(X=0)=1-p .
```
- Mean: $`\mathbb E[X]=p`$.
- Variance: $`\mathrm{Var}(X)=p(1-p)`$, largest at $`p=\frac12`$.
- Examples: a coin flip, whether a patient responds to a treatment, whether a bit is corrupted in transmission.

It's named after Jacob Bernoulli, whose *Ars Conjectandi* (1713) proved the first law of large numbers for repeated such trials. Every random event $`A`$ defines a Bernoulli variable, its indicator $`\mathbf 1_A`$, with $`p=P(A)`$, which is why Bernoulli variables are the building blocks of probability.


## Prompt 2

**Zvi:** Can you explain how Bernoulli is connected to the binomial distribution?

**Claude:**

The **binomial distribution** is the distribution of the number of successes in $`n`$ **independent** Bernoulli trials with the same $`p`$:
```math
S_n=X_1+\dots+X_n,\qquad P(S_n=k)=\binom nkp^k(1-p)^{n-k},\quad k=0,\dots,n .
```
The binomial coefficient counts which $`k`$ of the $`n`$ trials succeed, and $`p^k(1-p)^{n-k}`$ is the probability of each such pattern.

**Consequences of the sum structure**
- $`\mathbb E[S_n]=np`$ and $`\mathrm{Var}(S_n)=np(1-p)`$, by adding the means and (thanks to independence) the variances.
- $`\mathrm{Bin}(n,p)+\mathrm{Bin}(m,p)=\mathrm{Bin}(n+m,p)`$ for independent variables.
- For large $`n`$, $`S_n`$ is approximately normal, $`N\big(np,np(1-p)\big)`$ (de Moivre–Laplace theorem, the first central limit theorem).

So Bernoulli is the case $`n=1`$ of the binomial, and the binomial is the sum of Bernoullis.


## Prompt 3

**Zvi:** Can you explain the connection between the Poisson and binomial distributions?

**Claude:**

The **Poisson distribution** is the limit of the binomial when there are many trials, each with a small success probability, and the expected number of successes stays fixed.

**Poisson's limit theorem.** If $`n\to\infty`$ and $`p\to0`$ with $`np=\lambda`$ fixed, then
```math
\binom nkp^k(1-p)^{n-k}\ \longrightarrow\ e^{-\lambda}\frac{\lambda^k}{k!},\qquad k=0,1,2,\dots
```
*Sketch:* $`\binom nkp^k\approx\frac{n^k}{k!}\frac{\lambda^k}{n^k}=\frac{\lambda^k}{k!}`$ and $`(1-\frac\lambda n)^{n-k}\to e^{-\lambda}`$.

**Properties.** Mean and variance both equal $`\lambda`$; independent Poissons add ($`\mathrm{Poi}(\lambda)+\mathrm{Poi}(\mu)=\mathrm{Poi}(\lambda+\mu)`$). The quality of the approximation is quantified by Le Cam's inequality: the total variation distance is at most $`np^2`$.

**Interpretation: rare events.** The number of rare events in a large population, or in a fixed time window when events occur independently at a constant rate, is approximately Poisson. That makes it the counting distribution of the **Poisson process**, where waiting times between events are exponential.

![Grouped bars for three binomial distributions with black Poisson points converging onto the largest-n bars.](fig/prob-probability-distributions-p03-1.svg)

*Figure 1. Binomial distributions with mean np = 4 approach the Poisson distribution with λ = 4 as n grows and p = 4/n shrinks: the law of rare events.*


## Prompt 4

**Zvi:** Are those distributions practical?

**Claude:**

Very much so.

**Bernoulli and binomial**
- Quality control: the number of defective items in a batch.
- Clinical trials and A/B tests: the number of patients (or users) who respond; confidence intervals and hypothesis tests are built on the binomial.
- Polling: the number of respondents favoring an option.
- Reliability: a system of $`n`$ independent components that works if at least $`k`$ do.
- Genetics: the number of offspring inheriting a trait (Mendel's ratios).

**Poisson**
- Arrivals: calls to a call center, requests to a web server, customers in a queue (the foundation of queueing theory).
- Physics: radioactive decays in a time interval; photons hitting a detector (shot noise).
- Insurance and risk: the number of claims or accidents in a period.
- Biology: mutations in a DNA segment; the number of bacteria in a sample.
- The classic historical example: Bortkiewicz's data (1898) on soldiers in the Prussian army killed by horse kicks, which fit a Poisson distribution remarkably well.

The Poisson model is useful precisely when its assumptions (independence, constant rate) approximately hold, and its failures are informative: overdispersion (variance larger than the mean) signals clustering or heterogeneity, which is modeled with the negative binomial distribution.


## Prompt 5

**Zvi:** In physics, one of the main principles is the action principle. Can you explain this principle?

**Claude:**

The **principle of least action** (more precisely, of stationary action) says that a physical system moves between two configurations along the path that makes the **action** stationary.

**Action.** For a system with coordinates $`q(t)`$ and Lagrangian $`L(q,\dot q,t)=T-V`$ (kinetic minus potential energy),
```math
S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt .
```
Among all paths with the given endpoints, the actual motion satisfies $`\delta S=0`$.

**The Euler–Lagrange equations.** Stationarity is equivalent to
```math
\frac{d}{dt}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}=0,
```
which for $`L=\frac12m\dot q^2-V(q)`$ gives Newton's law $`m\ddot q=-V'(q)`$.

**Constraints.** With constraints $`g(q)=0`$, add Lagrange multipliers: stationarize $`\int(L+\lambda g)\,dt`$. The multipliers are the constraint forces.

**Why it matters**
- A single principle generates the equations of mechanics, optics (Fermat's principle), electromagnetism, general relativity (the Einstein–Hilbert action) and the Standard Model.
- **Noether's theorem:** each continuous symmetry of the action gives a conserved quantity (time translation gives energy, space translation momentum, rotation angular momentum).
- **Quantum mechanics:** in Feynman's path integral, every path contributes with phase $`e^{iS/\hbar}`$; the classical path is where these phases add constructively.

"Least" is a misnomer: the action is stationary, often a minimum for short paths, but it can be a saddle point.


## Prompt 6

**Zvi:** I'd like to come up with a methodology for defining general distributions in the spirit of the principle of least action. In analytical mechanics, there are usually some constraints, and we try to minimize the action without violating them. In the same spirit, I'd like to have some linear constraints

```math
Ax\leq b.
```


Pick a random direction $`v\in \mathbb{S}^{d-1}`$ on the unit sphere of $`\mathbb{R}^d`$ and minimize or maximize in that direction by solving the linear program

```math
\begin{array}{ll}
\text{maximize}   & v^\top x \\
\text{subject to} & Ax \le b \\
\end{array}
```

Since the objective function $`v^\top x`$ is random, the outcome is also random. Note that an optimal solution of a linear program (LP) can always be found at a vertex. Is the distribution we generate using LP discrete or continuous?

**Claude:**

Two outputs of this construction behave differently, and it's worth separating them.

**Setup.** Let $`P=\{x:Ax\le b\}`$ be a bounded polytope, $`v`$ uniform on $`S^{d-1}`$, and solve $`\max_{x\in P}v^\top x`$.

**1. The optimal point $`x^*(v)`$ is discrete.** For almost every $`v`$, the maximum is attained at a **unique vertex** (ties happen only when $`v`$ is orthogonal to an edge, a set of measure zero). So $`x^*`$ takes values in the finite set of vertices, with
```math
P(x^*=w)=\frac{\sigma\big(N_P(w)\cap S^{d-1}\big)}{\sigma(S^{d-1})},
```
the normalized solid angle of the **normal cone** $`N_P(w)=\{v:\ w\text{ maximizes }v^\top x\text{ over }P\}`$. These are the **exterior angles** of $`P`$ at its vertices, and they sum to 1.

*Example:* for the triangle with vertices $`(0,0),(1,0),(0,1)`$, the exterior angles are $`\frac\pi2,\frac{3\pi}4,\frac{3\pi}4`$, so the probabilities are $`\frac14,\frac38,\frac38`$.

**2. The optimal value $`z(v)=\max_{x\in P}v^\top x`$ is continuous.** It's the **support function** $`h_P(v)`$, a continuous function of $`v`$, so $`z`$ has a continuous distribution on an interval.

*Example:* for the square $`[-1,1]^2`$, $`z=|\cos\theta|+|\sin\theta|`$ ranges over $`[1,\sqrt2]`$ with density $`\frac{4}{\pi\sqrt{2-z^2}}`$, and each vertex has probability $`\frac14`$.

So "the LP distribution" is discrete if you record the optimizer and continuous if you record the optimal value.

![Two histograms: blue on 1 to 1.73, orange on 0.58 to 1, with a dotted line at 1.](fig/prob-probability-distributions-p06-1.svg)

*Figure 2. The dialogue's LP distribution: choose the objective direction v uniformly on the sphere and record the optimum of a linear program over a fixed polytope. For the cube the value ranges from 1 (v along an axis) to √3 (v along a diagonal); for the octahedron from 1/√3 to 1. The polytope's shape is imprinted on the distribution.*


## Prompt 7

**Zvi:** But the outcome of the linear program is the number $`z=\langle v,x\rangle`$. Note that for any $`y\in\mathbb{R}^d`$ with $`Ay\leq b`$, we have $`\langle v,y\rangle\leq \langle v,x\rangle`$, so the distribution is discrete, since $`v`$ is a random direction.

**Claude:**

I'd push back on that step. The inequality $`\langle v,y\rangle\le\langle v,x\rangle`$ for all feasible $`y`$ says that $`x`$ is **optimal for this particular $`v`$**. It doesn't make $`z`$ discrete, because when $`v`$ changes, $`z`$ changes with it.

**Concretely.** For all $`v`$ in the normal cone of a vertex $`w`$, the optimizer is the same point $`w`$, but the value $`z=\langle v,w\rangle`$ still varies continuously as $`v`$ moves inside the cone. In the square $`[-1,1]^2`$, every direction in the first quadrant has optimizer $`(1,1)`$, yet the value $`\cos\theta+\sin\theta`$ runs through all of $`[1,\sqrt2]`$. So the value takes uncountably many values, each with probability zero: a continuous distribution.

**What is discrete** is the optimizer $`x^*(v)`$ (finitely many vertices, each with positive probability). The random direction makes the vertex random, but only finitely many vertices are possible; the value depends on the direction itself, not just on which vertex wins.


## Prompt 8

**Zvi:** Does LP distribution have some practical application?

**Claude:**

Yes, several, and some are classical under other names.

1. **Average-case analysis of the simplex method.** Borgwardt (1982) analyzed linear programs whose data are drawn from rotation-symmetric distributions, a close relative of your random-direction model, and showed that the expected number of pivots is polynomial. Spielman and Teng's smoothed analysis (2004) uses random perturbations of the data.
2. **Integral geometry and random polytopes.** The probabilities $`P(x^*=w)`$ are exterior angles, and the mean of the value is half the **mean width**. Random projections of polytopes (the "shadow" of $`P`$ on a random plane) are studied this way, and they're the core of Borgwardt's analysis.
3. **Economics: random utility and discrete choice.** A consumer facing options (vertices) with random preferences (a random linear objective) chooses the best option; the choice probabilities form a discrete LP distribution. With Gumbel-distributed noise this is the multinomial logit model (McFadden's Nobel-winning work), which you'll meet again with Gibbs measures.
4. **Robust and stochastic optimization:** when the objective is uncertain, the distribution of optimal decisions and values tells you how sensitive the solution is.
5. **Machine learning:** "perturb-and-MAP" methods sample from probability distributions by solving optimization problems with randomly perturbed objectives.


## Prompt 9

**Zvi:** Suppose I have a classical physical system. Then we can approximate it using linear programming. Now assume that the starting position is random. Is the dual of this problem then the LP distribution?

**Claude:**

There's a real connection, but I'd phrase it differently.

**Linear programming in mechanics.** A static mechanical system with unilateral constraints (contacts that can push but not pull) leads to linear programs or linear complementarity problems: minimizing potential energy subject to linear inequalities. The **dual variables** are the **constraint forces** (Lagrange multipliers): the contact forces needed to hold the optimum in place. That's the LP version of the constraint forces in the action principle.

**Random starting position.** If the starting position is random, the LP itself is unchanged; what changes is which equilibrium the system reaches if it moves by some dynamics (for instance, steepest descent in a polytope stops at a face). That's a random-initial-condition problem, not the LP distribution in your sense.

**Where the LP distribution appears through duality.** In your construction the **objective** $`v`$ is random. For an LP with random objective, the dual problem has random right-hand side: $`\min\{b^\top y:\ A^\top y=v,\ y\ge0\}`$. So the dual of "random direction, fixed polytope" is "fixed costs, random demand." The dual solution $`y^*(v)`$ tells you which constraints are active at the optimal vertex, so its distribution is the same discrete distribution (over vertices, i.e. over bases), and the values agree (strong duality). Physically, a random direction of the applied force (rather than a random starting position) is what makes the dual (the constraint forces) random.


## Prompt 10

**Zvi:** By the way, the LP distribution is continuous, since there is a direction that connects two or more vertices of the polytope.

**Claude:**

The value $`z`$ is indeed continuous, but I'd attribute it to a different reason. Directions that connect two vertices (more precisely, directions orthogonal to an edge, where two vertices tie) form a set of **measure zero**, so they don't affect the distribution at all. In particular they don't make the **vertex** distribution continuous: the optimal vertex remains a discrete random variable with the exterior angles as probabilities.

What makes the **value** continuous is that $`z=h_P(v)`$ is a continuous, non-constant function of $`v`$, and the direction $`v`$ has a continuous distribution. Ties matter only for the boundary between cells, where both formulas $`\langle v,w_1\rangle`$ and $`\langle v,w_2\rangle`$ give the same number, which is why $`h_P`$ has no jumps there.


## Prompt 11

**Zvi:** Yes, but near these directions, the values are close. This is due to the continuity of the inner product.

**Claude:**

Exactly. At a direction $`v_0`$ where two vertices tie, $`\langle v_0,w_1\rangle=\langle v_0,w_2\rangle`$, and for nearby directions the two values differ by $`|\langle v-v_0,w_1-w_2\rangle|\le\|v-v_0\|\,\|w_1-w_2\|`$. So $`z=h_P(v)`$ is continuous, in fact **Lipschitz**:
```math
|h_P(v)-h_P(v')|\le R\,\|v-v'\|,\qquad R=\max_{x\in P}\|x\|.
```
And $`h_P`$ is **convex** and positively homogeneous (it's a maximum of linear functions), differentiable exactly at the directions with a unique optimizer, with gradient
```math
\nabla h_P(v)=x^*(v).
```
So the optimal value is a smooth-almost-everywhere function on the sphere whose gradient is the optimal vertex.


## Prompt 12

**Zvi:** So, the LP distribution has a topological property related to the sphere.

**Claude:**

Yes. The sphere of directions is **tiled** by the normal cones of the vertices, and that tiling has a rich topological and combinatorial structure.

- **The normal fan.** The cones $`N_P(w)`$ for all vertices $`w`$, together with the cones of edges and higher faces, form the **normal fan** of $`P`$. Intersected with $`S^{d-1}`$, it's a decomposition of the sphere into spherical polytopes, one cell per vertex.
- **Duality.** This decomposition is combinatorially the boundary of the **polar polytope** $`P^\circ`$ (assuming the origin is inside $`P`$): vertices of $`P`$ correspond to facets of $`P^\circ`$, edges to ridges, and so on. Its Euler characteristic is that of the sphere, $`1+(-1)^{d-1}`$, which is Euler's formula $`V-E+F=2`$ for $`d=3`$.
- **The value function lives on the sphere.** $`h_P`$ is a continuous function on $`S^{d-1}`$, so its range is an interval (the sphere is connected for $`d\ge2`$), and its distribution is the push-forward of the uniform measure on the sphere.

So the discrete distribution is "the areas of the cells of a tiling of the sphere," and the continuous one is "the distribution of a continuous function on the sphere."


## Prompt 13

**Zvi:** So, there are two kinds of LP distribution: one discrete and one continuous. The support of the discrete LP is the vertex of the polytope, while the support of the continuous LP is some interval. The topology of the continuous distribution LP is similar to the sphere in some sense.

**Claude:**

Yes, with these precise descriptions:

| | discrete LP distribution | continuous LP distribution |
|---|---|---|
| random variable | optimal vertex $`x^*(v)=\nabla h_P(v)`$ | optimal value $`z=h_P(v)`$ |
| support | the vertices of $`P`$ | the interval $`\big[\min_{S^{d-1}}h_P,\ \max_{S^{d-1}}h_P\big]`$ |
| probabilities / density | exterior angles $`\sigma(N_P(w))`$ | push-forward of the uniform measure by $`h_P`$ |
| mean | the **Steiner point** of $`P`$ | half the **mean width** of $`P`$ |

If the origin is inside $`P`$, the interval runs from the inradius-like quantity $`\min h_P`$ (the distance to the nearest supporting hyperplane) to the circumradius $`\max_{x\in P}\|x\|`$.

**The sphere connection, made precise:** the continuous distribution is the image of the uniform distribution on $`S^{d-1}`$ under the continuous map $`h_P`$; the support is an interval because $`S^{d-1}`$ is connected. The discrete distribution is the image under the piecewise-constant map $`\nabla h_P`$, whose level sets are the cells of the normal fan.


## Prompt 14

**Zvi:** In order to be more precise, I'd like to continue with the same notation. So, the LP distribution is like a coin with two sides: one is the continuous LP distribution, and the other is the discrete LP distribution. Can you write the connection between these two sides?

**Claude:**

The connection is that the two sides are **a function and its gradient**, both pushed forward from the same uniform measure on the sphere.

**1. Gradient relation.** $`x^*(v)=\nabla h_P(v)`$ almost everywhere. The discrete side is the derivative of the continuous side.

**2. Mixture relation.** Conditioning on which vertex wins,
```math
P(z\le t)=\sum_wP\big(v\in N_P(w),\ \langle v,w\rangle\le t\big),
```
so the continuous distribution is a **mixture** of pieces, one per vertex, whose total weights are exactly the discrete probabilities $`p_w=\sigma(N_P(w))`$.

**3. Means.** The mean of the discrete side is the Steiner point
```math
s(P)=\sum_wp_w\,w=\mathbb E[x^*(v)],
```
a classical point of convex geometry (it lies inside $`P`$, is equivariant under rigid motions, and is additive under Minkowski sums). The mean of the continuous side is $`\mathbb E[h_P(v)]=\frac12w(P)`$, half the mean width. They're linked by $`z=\langle v,x^*(v)\rangle`$ (Euler's identity for homogeneous functions: $`h_P(v)=\langle v,\nabla h_P(v)\rangle`$), so
```math
\mathbb E[z]=\mathbb E\big[\langle v,x^*(v)\rangle\big].
```

**Example: the triangle $`(0,0),(1,0),(0,1)`$.** Discrete side: probabilities $`\frac14,\frac38,\frac38`$, mean $`s(P)=\big(\frac38,\frac38\big)`$, which differs from the centroid $`\big(\frac13,\frac13\big)`$. Continuous side: mean = perimeter$`/(2\pi)=\frac{2+\sqrt2}{2\pi}\approx0.543`$ (in the plane, mean width is perimeter$`/\pi`$).


## Prompt 15

**Zvi:** Is there a well-known continuous distribution with $`S^2`$ symmetry, and in general with $`S^d`$ symmetry?

**Claude:**

Yes. The standard ones:

- **The uniform distribution on $`S^2`$** (and on $`S^d`$): the unique probability measure invariant under all rotations (Haar measure pushed to the sphere). It's what you get by normalizing a standard Gaussian vector: if $`g\sim N(0,I_{d+1})`$, then $`g/\|g\|`$ is uniform on $`S^d`$.
- **The isotropic Gaussian $`N(0,\sigma^2I)`$ in $`\mathbb{R}^{d+1}`$:** its ambient-space cousin, invariant under the orthogonal group, with uniform direction and a chi-distributed radius independent of the direction.
- **All rotation-invariant distributions** on $`\mathbb{R}^{d+1}`$ have this form: uniform direction times an arbitrary independent radius (Maxwell–Boltzmann velocities are the physical example).

**With less symmetry**
- **Von Mises–Fisher:** density $`\propto e^{\kappa\langle\mu,x\rangle}`$ on $`S^d`$, symmetric under rotations fixing the axis $`\mu`$: the spherical analogue of a Gaussian with a preferred direction.
- **Bingham:** density $`\propto e^{x^\top Bx}`$, antipodally symmetric, used for axes rather than directions.
- **Kent distribution:** an elliptical generalization of von Mises–Fisher on $`S^2`$.


## Prompt 16

**Zvi:** I think gravity can be added to the isotropic Gaussian (its ambient-space cousin), since it prefers the direction of the center of mass.

**Claude:**

Yes, and the result is a classical distribution. A gravitational potential that is linear in the direction of the center of mass, $`V(x)=-g\langle\mu,x\rangle`$, added to the isotropic Gaussian as a Boltzmann factor, gives
```math
e^{-\|x\|^2/2\sigma^2}\cdot e^{g\langle\mu,x\rangle/kT}\ \propto\ e^{-\|x-\sigma^2g\mu/kT\|^2/2\sigma^2},
```
a **shifted Gaussian**: the cloud moves toward the center of mass without changing shape. Restricted to the sphere (fixed $`\|x\|`$), the Gaussian factor is constant, and what remains is
```math
f(x)\propto e^{\kappa\langle\mu,x\rangle},\qquad\kappa=\frac{g\|x\|}{kT},
```
the **von Mises–Fisher distribution**. So "uniform on the sphere plus gravity" is von Mises–Fisher, with concentration $`\kappa`$ = strength of gravity over temperature. This is the same mechanism as the barometric formula: an atmosphere in a uniform field has density $`\propto e^{-mgh/kT}`$.

In the LP picture this has a nice reading: tilting the distribution of $`v`$ toward $`\mu`$ makes the vertices whose normal cones lie near $`\mu`$ more likely, so "gravity" biases the LP toward optimizers in the direction of $`\mu`$.


## Prompt 17

**Zvi:** So we can transform the LP distribution into unitary by moving from real numbers to complex numbers?

**Claude:**

Not directly, because linear programming needs an order ($`v^\top x\le`$ something), and the complex numbers aren't ordered. If you take a complex direction $`v\in\mathbb{C}^d`$ and maximize $`\mathrm{Re}\,\langle v,x\rangle`$, you just get a real LP in $`\mathbb{R}^{2d}`$.

**The natural "unitary" version is semidefinite programming.** Replace vectors by Hermitian matrices and the polytope by the set of **density matrices** $`\{\rho\succeq0,\ \mathrm{Tr}\,\rho=1\}`$ (the quantum analogue of the probability simplex). Take a random Hermitian objective $`C=UDU^\dagger`$ with $`U`$ Haar-random and solve
```math
\max_\rho\ \mathrm{Tr}(C\rho).
```
The optimum is $`\lambda_{\max}(C)`$, attained at the pure state $`\rho^*=|\psi\rangle\langle\psi|`$ onto the top eigenvector.

**What changes.** In the classical case the extreme points are finitely many vertices, so the optimizer is discrete. Here the extreme points are **all pure states**, a continuous manifold ($`\mathbb{CP}^{d-1}`$), and with a unitarily invariant random objective the optimizer is a Haar-random pure state, uniformly distributed on $`\mathbb{CP}^{d-1}`$ (Fubini–Study measure). So moving to the unitary setting turns the discrete side into a continuous one, while the value side ($`\lambda_{\max}`$ of a random matrix) becomes a random-matrix distribution (for Gaussian $`C`$, the GUE largest eigenvalue, with Tracy–Widom fluctuations).


## Prompt 18

**Zvi:** Are there quantum algorithms that are related to the unitary LP distribution?

**Claude:**

Yes, several quantum algorithms work with exactly these objects:

- **Quantum SDP solvers** (Brandão and Svore, 2017; van Apeldoorn, Gilyén, Gribling and de Wolf) solve semidefinite programs, the unitary analogue of LP, with speedups in some parameter regimes. A key subroutine is preparing **Gibbs states** $`e^{-\beta H}/Z`$, which is how the multiplicative-weights method updates its candidate density matrix.
- **Quantum LP solvers** based on interior-point methods with quantum linear-system solvers, with polynomial speedups under some conditions.
- **Variational quantum eigensolvers (VQE)** minimize $`\langle\psi|H|\psi\rangle`$ over parametrized states, i.e. the SDP over pure states for the objective $`H`$.
- **Haar-random states and unitary designs** are the quantum version of "random directions": they underlie randomized benchmarking, quantum supremacy experiments (random circuit sampling) and classical shadows. Sampling a random direction and optimizing over it is the classical shadow of preparing a random state and measuring.

So the "unitary LP distribution" corresponds to random-objective SDPs, and its natural algorithmic home is quantum optimization via Gibbs-state preparation.


## Prompt 19

**Zvi:** In fact, I think that the right definition of LP distribution is broader. In general, we can think about linear programming where some parameters are selected at random from some topological space, or some distribution, and the other parameters are fixed, and the outcome of the distribution is the solution to the linear programming.

**Claude:**

Yes, that's the right level of generality, and it connects to several established areas. A general **random LP** is a map
```math
\omega\mapsto\big(c(\omega),A(\omega),b(\omega)\big)\mapsto\text{optimal solution / value},
```
with some parameters random and others fixed, and the "LP distribution" is the push-forward of the parameter distribution.

**Known instances**
- **Random objective, fixed polytope:** your original model; exterior angles, Steiner point, mean width.
- **Random right-hand side, fixed $`A`$ and $`c`$:** parametric LP; the optimal basis is piecewise constant in $`b`$, on a fan of cones (dual to the previous case).
- **Random constraint matrix:** random polytopes, average-case analysis of the simplex method (Borgwardt; Smale), smoothed analysis (Spielman–Teng).
- **Two-stage stochastic programming:** decide $`x`$ now, then see a random scenario and optimize a recourse; the value is an expectation of random LP values.

**General facts.** For any such model, the optimal basis is piecewise constant on regions of parameter space bounded by algebraic surfaces, so the solution distribution is a mixture of discrete parts (bases with positive probability) and continuous parts (values varying within each region). The topology of the parameter space (sphere, simplex, Euclidean space) shapes the distribution, as you saw with the sphere.


## Prompt 20

**Zvi:** Can you recover Gibbs measures as a special case of this LP construction?

**Claude:**

Yes, in two exact ways.

**1. Random objective on the simplex: the Gumbel-max trick.** Take the probability simplex $`\Delta=\{p\ge0,\ \sum_ip_i=1\}`$ as the polytope; its vertices are the states $`i`$. Use the random objective
```math
c_i=-\beta E_i+G_i,
```
with $`G_i`$ independent standard **Gumbel** variables ($`P(G\le g)=e^{-e^{-g}}`$). Then the LP $`\max_{p\in\Delta}c^\top p`$ picks the vertex $`i^*=\arg\max_i(-\beta E_i+G_i)`$, and
```math
P(i^*=i)=\frac{e^{-\beta E_i}}{\sum_je^{-\beta E_j}},
```
exactly the **Gibbs (Boltzmann) measure**. So the Gibbs measure is the discrete LP distribution for a Gumbel-perturbed objective. The continuous side is also explicit: the optimal value $`\max_i(-\beta E_i+G_i)`$ is Gumbel distributed with location $`\log Z`$, the log-partition function (free energy). Economists know this as the multinomial logit model of discrete choice.

**2. Entropy-regularized LP: the variational principle.** Add an entropy term to the objective:
```math
\max_{p\in\Delta}\Big(-\sum_ip_iE_i+\frac1\beta H(p)\Big),\qquad H(p)=-\sum_ip_i\log p_i .
```
The unique maximizer is the Gibbs measure, and the maximum value is $`\frac1\beta\log Z`$: this is the Gibbs variational principle (minimizing free energy $`F=\langle E\rangle-TS`$). Here the regularization replaces randomness: the Gumbel noise in version 1 and the entropy in version 2 are two descriptions of the same thing, and as $`\beta\to\infty`$ both reduce to the plain LP (the ground state, a vertex).

**For large systems** with exponentially many states (Ising models, Markov random fields), the exact Gumbel trick needs one Gumbel variable per configuration; "perturb-and-MAP" methods use cheaper low-dimensional perturbations and get approximate Gibbs samples.


## Prompt 21

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

Applying the simplex model $`(\mathcal{L},\mathcal{U},\mathcal{D})`$:

**Universe $`\mathcal{U}`$.** Two structures: the geometry of polytopes and spheres (normal fans, support functions, exterior angles), and physics (least action, gravity, Gibbs measures). Statements about the first can be checked by computation and proof; statements about the second by physical laws.

**Discourse $`\mathcal{D}`$.** The canon brought in by the answers: Bernoulli–binomial–Poisson, the action principle, convex geometry (support function, Steiner point, mean width), integral geometry, random LPs (Borgwardt, smoothed analysis), directional statistics (von Mises–Fisher), SDP and quantum optimization, and the Gumbel-max trick from statistics and economics.

**Learner $`\mathcal{L}`$.** You, constructing a new object ("the LP distribution") by analogy with the action principle, and refining it through a sequence of claims.

**The dynamics of the dialogue.** It's a good example of **concept formation through correction**. The learner's claims oscillated: "discrete" (prompt 7), then "continuous" (prompt 10), then "two kinds" (prompt 13). Each claim was partly right, and the corrections came from the discourse side: distinguishing the optimizer from the value, and identifying the precise reasons (measure-zero ties, continuity of $`h_P`$). The resolution, "a function and its gradient on the sphere," is a concept neither side stated at the start; it emerged from the friction.

**Where the triangle closed.** The connections to the Steiner point, mean width and the Gumbel-max trick are places where the learner's invented concept turned out to coincide with established structure. That's the signature of a fruitful definition: it reproduces known objects (Gibbs measures) as special cases.

**What's missing.** The edge $`(\mathcal{L},\mathcal{U})`$ is thin: there were no computations or simulations by the learner (for example, sampling random directions for a specific polytope and plotting both distributions), which would have settled the discrete/continuous question immediately. The physical analogies (gravity, unitary versions) remained suggestive rather than tested.
