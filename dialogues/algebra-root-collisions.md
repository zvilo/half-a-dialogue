# Root Collisions

*Algebra — Root Collisions*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is preserved when two bodies collide?

**Claude:**

It depends on the kind of collision and on whether the system is isolated, but the main conserved quantities are:

1. **Linear momentum: always**, for an isolated system. The total momentum $`\sum_im_i\mathbf v_i`$ before the collision equals the total after, because the forces the bodies exert on each other are equal and opposite (Newton's third law), or, more fundamentally, because the laws of physics are invariant under translations (Noether's theorem).
2. **Angular momentum: always**, for an isolated system, by rotational invariance.
3. **Total energy: always**, including heat, sound, deformation and so on. But **kinetic energy** is conserved only in *elastic* collisions. In *inelastic* collisions, some kinetic energy becomes internal energy; in a *perfectly inelastic* (plastic) collision the bodies stick together and the maximum kinetic energy compatible with momentum conservation is lost.
4. **Mass** (in Newtonian mechanics), or more generally mass–energy in relativity; charge; and other conserved quantum numbers in particle physics.

The *coefficient of restitution* $`e`$, the ratio of relative speed after to before, classifies collisions: $`e=1`$ elastic, $`0< e<1`$ inelastic, $`e=0`$ plastic.

**An important consequence:** the center of mass of an isolated system moves with constant velocity, whatever happens in the collision.


## Prompt 2

**Zvi:** I am interested in what happens when two roots of a polynomial collide.
Specifically, do polynomial roots obey the law of conservation of momentum? First, let's look at an example. We choose the polynomial

```math
p(z)=z^2+z.
```


We now move the roots of the polynomial according to the dynamics

```math
p(z,t)=z^2+z+t
```

We assume that the roots have the same mass. We calculate the roots of $`p(z,t)`$ according to the quadratic formula, and we get

```math
\begin{aligned}
a_1&=\frac{-1+\sqrt{1-4t}}{2},\\ a_2&=\frac{-1-\sqrt{1-4t}}{2}.
\end{aligned}
```

Please note the following facts:
For $`t = 1/4`$, the two roots collide.
The sum of the roots is always $`-1`$. In this case, do polynomial roots obey the law of conservation of momentum?

**Claude:**

Yes, in a precise sense: the "center of mass" of the roots is fixed, so the total momentum of the roots is conserved (and equal to zero).

**The computation.** With equal masses, the center of mass is
```math
\frac{a_1+a_2}{2}=-\frac12
```
for all $`t`$, by Vieta's formula (the sum of the roots of $`z^2+bz+c`$ is $`-b`$, here $`-1`$, independent of $`t`$). So the total momentum is
```math
m\dot a_1+m\dot a_2=m\frac{d}{dt}(a_1+a_2)=0 .
```

**The velocities.** For $`t< \frac14`$,
```math
\dot a_{1,2}=\mp\frac{1}{\sqrt{1-4t}},
```
equal and opposite, as for two equal masses approaching each other symmetrically. As $`t\to\frac14`$, the speeds diverge: the roots hit each other infinitely fast, like a square-root singularity.

**After the collision** ($`t>\frac14`$), $`a_{1,2}=-\frac12\pm\frac{i}{2}\sqrt{4t-1}`$, so the roots move apart along the vertical line $`\mathrm{Re}\,z=-\frac12`$, still with opposite velocities $`\dot a_{1,2}=\pm\frac{i}{\sqrt{4t-1}}`$. The momentum is still zero.

**Why it's conserved.** The conservation law here comes from the structure of the family: the coefficient of $`z`$ is held fixed while only the constant term changes. Any family $`z^n+c_1z^{n-1}+\cdots`$ with $`c_1`$ constant conserves the sum of the roots, and that's the analogue of momentum conservation. If $`c_1`$ changed with $`t`$, the center of mass would move, which corresponds to an external force. So Vieta's formulas play the role of the conservation laws, and which coefficients are fixed decides which quantities are conserved.

![Left: two roots approaching zero along the real axis and leaving along the imaginary axis. Right: three roots on rays at 120 degrees approaching zero and leaving on rays rotated by 60 degrees.](fig/algebra-root-collisions-p02-1.svg)

*Figure 1. Root collisions as t decreases through 0 (solid: before, dashed: after). For x² − t the two real roots ±√t move together, collide at 0 and leave along the imaginary axis: an "orthogonal" collision. For x³ − t the three cube roots collide and re-emerge on rays rotated by 60°. In general, k colliding roots leave at angle π/k to their incoming directions.*


## Prompt 3

**Zvi:** What kind of collision happens to the roots? Is it elastic, plastic, or something new?

**Claude:**

Something new, I'd say: it's neither elastic nor plastic.

**Not plastic.** In a plastic collision the bodies stick together. Here they meet at $`t=\frac14`$ (a double root) and immediately separate again.

**Not elastic.** In an elastic head-on collision of equal masses in one dimension, the bodies exchange velocities and move back along the same line. Here they leave along a *perpendicular* line: the roots come in along the real axis and go out along the line $`\mathrm{Re}\,z=-\frac12`$. And kinetic energy, if defined as $`\frac12m(|\dot a_1|^2+|\dot a_2|^2)=\frac{m}{|1-4t|}`$, isn't conserved: it diverges at the collision and decreases afterwards.

**What it is.** A 90° scattering: two bodies approach head-on along one direction and leave along the orthogonal direction. Remarkably, this happens in real physics: in the abelian Higgs model, two vortices colliding head-on scatter at right angles (studied by Ruback in 1988 and Samols in 1992), and two magnetic monopoles do the same (Atiyah and Hitchin). In those cases the reason is the same as here: the positions of the vortices are best described as the roots of a polynomial, and near a collision a double root splits as $`\pm\sqrt{t-t_0}`$, which rotates the direction by 90° as $`t-t_0`$ changes sign.


## Prompt 4

**Zvi:** What do you think about the name orthogonal collision, since the projections of the roots before and after the collision are orthogonal?

**Claude:**

I think "orthogonal collision" is a good, descriptive name: the incoming and outgoing directions are orthogonal, and the term is immediately understandable.

A few considerations:
- In the soliton literature, the phenomenon is usually called **right-angle scattering** or **90° scattering** of vortices or monopoles. Using "orthogonal collision" is fine, but connecting it to that literature would show readers that it's a real physical phenomenon, not only a curiosity of polynomials.
- The name captures the case of two colliding roots. For $`k`$ roots colliding symmetrically, the outgoing directions are rotated by $`\pi/k`$ (for three roots, $`60°`$), so the general phenomenon is a rotation by $`\pi/k`$; "orthogonal" is its $`k=2`$ case. A general name could be "$`\pi/k`$ scattering" or "rotational collision".
- The orthogonality holds for the *directions of separation*. The individual roots before and after aren't orthogonal as vectors; what's orthogonal is $`a_1-a_2`$ before (real) and after (imaginary). Stating it this way avoids ambiguity.

So I'd use "orthogonal collision" in the book, with a sentence noting that physicists call the same phenomenon right-angle scattering.


## Prompt 5

**Zvi:** Can you give more examples of orthogonal collisions in physics, astrophysics, biology, or finance?

**Claude:**

Here are examples where something like an orthogonal collision occurs, from the most exact to the more analogical:

**Physics**
- **Vortices in the abelian Higgs model and in superconductors:** two vortices colliding head-on scatter at 90°. This is a theoretical result with numerical confirmation; the vortex positions are roots of a polynomial in the moduli-space description.
- **Magnetic monopoles:** BPS monopoles also scatter at right angles in head-on collisions (Atiyah and Hitchin's analysis of the monopole moduli space).
- **Skyrmions and other topological solitons:** similar right-angle scattering is found in many soliton models.
- **Eigenvalue collisions:** as a parameter varies, two real eigenvalues of a real matrix can collide and become a complex-conjugate pair, moving off perpendicular to the real axis. In optics and quantum physics, these collision points are called *exceptional points*, and they're observed in PT-symmetric systems (Bender and Boettcher, 1998). This is mathematically identical to your example.

**Astrophysics**
- **Mode coupling in stellar oscillations and in instabilities of rotating stars:** frequencies of two oscillation modes can merge and become complex, signaling an instability, as in the Chandrasekhar–Friedman–Schutz instability. The collision of two real frequencies into a complex pair is an orthogonal collision in the complex frequency plane.

**Biology and dynamical systems**
- **Saddle-node and Hopf bifurcations:** two equilibria of a system (for example, two population levels) collide as a parameter changes and disappear into the complex plane, which is your example exactly, with the equilibria as roots. After the collision there's no real equilibrium, and the dynamics changes qualitatively.

**Finance and economics**
- **AR(2) processes and business cycles:** the characteristic roots of $`x_t=\phi_1x_{t-1}+\phi_2x_{t-2}+\varepsilon_t`$ are real when $`\phi_1^2+4\phi_2>0`$ and complex otherwise. As parameters cross the boundary, two real roots collide and become complex, and the process changes from monotone decay to oscillation (cycles).

In all these cases, the common mechanism is a double root of a polynomial (characteristic, or defining the positions) splitting as $`\pm\sqrt{\text{parameter}}`$.


## Prompt 6

**Zvi:** Can you explain in a few words the difference between elastic, plastic, and orthogonal collision?

**Claude:**

- **Elastic:** the bodies bounce off along the same line (in one dimension), and kinetic energy is conserved. Equal masses exchange velocities.
- **Plastic (perfectly inelastic):** the bodies stick together and move as one; the maximum possible kinetic energy is lost.
- **Orthogonal:** the bodies meet and leave along the *perpendicular* direction, as roots of $`z^2+z+t`$ do at $`t=\frac14`$. Momentum (the center of mass) is conserved, but the motion turns by 90°, and kinetic energy isn't conserved in the usual sense.


## Prompt 7

**Zvi:** So, collision has some geometrical aspects. Do there exist other kinds of collision?

**Claude:**

Yes. If we look at collisions of roots, or of solitons, as geometric events, several other types appear.

1. **$`\pi/k`$ scattering.** $`k`$ roots colliding symmetrically, for example the roots of $`z^k=t`$ as $`t`$ passes through 0, leave along directions rotated by $`\pi/k`$ relative to the incoming ones.
2. **Glancing (non-head-on) collisions.** Roots or vortices that pass near each other without colliding exactly are deflected by an angle depending on the impact parameter, from 0 (far apart) to 90° (head-on).
3. **Annihilation and creation.** In real polynomials considered only on the real line, two real roots collide and disappear (they become complex). Seen only on the real line, the collision looks like annihilation; in the complex plane it's a scattering. Vortex–antivortex pairs can annihilate genuinely.
4. **Passing through.** In some integrable systems (solitons of the KdV equation), solitons pass through each other, keeping their shapes and only shifting their phases. That's another distinct type.
5. **Avoided crossing.** For eigenvalues of Hermitian matrices depending on one parameter, collisions are generically avoided: the eigenvalues approach and repel without meeting (the von Neumann–Wigner theorem). Level repulsion is a "collision that never happens".
6. **Branching.** A collision in which the number of bodies changes, such as a root splitting off from infinity when the degree changes, or a soliton splitting into two.

So collisions come in a rich family, with the geometry determined by the local structure of the polynomial or the system near the collision point.


## Prompt 8

**Zvi:** What about stochastic collision?

**Claude:**

Yes, stochastic collisions are natural, and the polynomial picture has a beautiful probabilistic version.

**Random polynomials.** If the coefficients of a polynomial undergo random motion, the roots move randomly, and their collisions become stochastic events. A classical model is **Dyson Brownian motion**: the eigenvalues of a Hermitian matrix whose entries perform independent Brownian motions. The eigenvalues satisfy
```math
d\lambda_i=\frac{\sqrt2}{\sqrt\beta}\,dB_i+\sum_{j\ne i}\frac{dt}{\lambda_i-\lambda_j},
```
with $`\beta=1,2,4`$ for real, complex and quaternionic matrices. The interaction term is a repulsion: for $`\beta\ge1`$ the eigenvalues *never* collide. The random-matrix structure makes collisions impossible with probability one, which is the stochastic version of level repulsion.

**Non-Hermitian random matrices.** Eigenvalues of non-Hermitian matrices (Ginibre ensemble) live in the complex plane, and in two dimensions Brownian particles don't collide either (points are hit with probability zero), but near-collisions and their statistics are studied.

**Roots of random polynomials.** For random real polynomials, roots on the real line collide and become complex pairs as coefficients change, and the expected number of real roots of a random polynomial of degree $`n`$ grows like $`\frac2\pi\ln n`$ (Kac's theorem, for Gaussian coefficients). So most root collisions in a random polynomial are "orthogonal collisions" that turn real roots into complex pairs.

**Physics.** Stochastic collisions are the basis of kinetic theory and reaction–diffusion systems ($`A+A\to\varnothing`$ annihilation, with anomalous kinetics in low dimensions).

So a "stochastic orthogonal collision" would be a pair of real roots of a randomly evolving polynomial meeting and becoming complex, and the frequency of such events is controlled by results like Kac's.


## Prompt 9

**Zvi:** What happens when you have more than two bodies, for example, three?

**Claude:**

With three bodies, several new phenomena appear.

**Symmetric triple collision.** Take $`p(z,t)=z^3+t`$. The roots are the cube roots of $`-t`$:
- for $`t<0`$: at angles $`0`$, $`\frac{2\pi}3`$, $`\frac{4\pi}3`$ around the origin, with radius $`|t|^{1/3}`$;
- for $`t>0`$: at angles $`\frac\pi3`$, $`\pi`$, $`\frac{5\pi}3`$.

So the three roots come in along three rays, collide at the origin at $`t=0`$, and leave along three rays rotated by $`60°=\pi/3`$. The center of mass is fixed at 0 (the $`z^2`$ coefficient is 0), so momentum is conserved. This is $`\pi/k`$ scattering with $`k=3`$, and the same result holds for three vortices colliding symmetrically.

**Sequential collisions.** In a generic one-parameter family, three roots don't collide at once; pairs collide at different times. For example, take $`p(z,t)=z^3-3z+t`$. For $`t<-2`$ there's one real root and a complex-conjugate pair. At $`t=-2`$, $`p=(z+1)^2(z-2)`$: the complex pair meets on the real axis at $`z=-1`$ and splits into two real roots. For $`-2< t<2`$ all three roots are real. At $`t=2`$, $`p=(z-1)^2(z+2)`$: two real roots meet at $`z=1`$ and leave as a complex pair. Each event is an orthogonal collision between two roots, while the third root is a spectator.

**Three-body conservation laws.** With three roots, more symmetric functions are available: the sum (momentum, fixed by the $`z^2`$ coefficient), the sum of pairwise products (fixed by the $`z`$ coefficient), and the product. Fixing more coefficients gives more conservation laws, and with only the constant term moving, two of the three symmetric functions are conserved.

**Chaos?** In Newtonian three-body problems, dynamics can be chaotic. In polynomial "dynamics" driven by coefficients moving along a path, the roots are algebraic functions of $`t`$, so their motion is not chaotic; but if the coefficients follow a loop in parameter space, the roots can be permuted (monodromy), which is a topological rather than dynamical complexity.


## Prompt 10

**Zvi:** What happens when one-dimensional objects collide, for example, consider polynomials with two variables and the roots of the polynomial are two circles that collide?

**Claude:**

When the zero set is one-dimensional, collisions become changes of topology, and **Morse theory** is the right tool.

**An example.** Let
```math
F(x,y)=\big((x+1)^2+y^2-1\big)\big((x-1)^2+y^2-1\big),
```
and consider the level sets $`F=t`$ for real $`x,y`$. At $`t=0`$, the zero set is two unit circles centered at $`(\pm1,0)`$, touching at the origin. For small $`t\ne0`$, the level set is a smoothing of this figure-eight, and its topology depends on the sign of $`t`$:
- on one side, the two circles merge into a single closed curve (they've "collided and fused");
- on the other side, they separate into two curves (or nested curves, depending on the region).

**Morse theory.** Topology of level sets $`\{F=t\}`$ changes only at critical values, where $`\nabla F=0`$. Near a non-degenerate critical point, $`F`$ looks like $`\pm u^2\pm v^2`$ in suitable coordinates. A saddle ($`u^2-v^2`$) produces exactly this "collision": two arcs approach, touch at the critical value, and reconnect the other way. This is the one-dimensional analogue of two roots colliding: in both cases, a double point appears at the critical value and resolves differently on either side.

**Conservation.** For one-dimensional objects, natural conserved quantities are topological: the Euler characteristic of the region $`\{F\le t\}`$ changes by $`\pm1`$ at each critical point, by an index computed from the Hessian; and the total "area" enclosed changes continuously. A conservation law analogous to momentum is the center of mass of the region enclosed, which, for symmetric families like the one above, stays fixed by symmetry.

**In the complex case** ($`x,y\in\mathbb{C}`$), the level sets are Riemann surfaces, and their collisions are described by Picard–Lefschetz theory: as $`t`$ passes a critical value, a "vanishing cycle" (a loop on the surface) shrinks to a point, and going around the critical value twists the surface's cycles by a Dehn twist. That's the complex version of the reconnection.


## Prompt 11

**Zvi:** Can you give a specific example of all the different collisions you mentioned? All the examples should be one-dimensional collisions, meaning that momentum is conserved even after the collision.

**Claude:**

Here's an example of each, all with momentum (the center of mass) conserved and the motion one-dimensional before the collision:

1. **Elastic collision (equal masses):** two balls on a line with positions $`x_1(t)=-|1-t|`$ and $`x_2(t)=|1-t|`$: they approach with velocities $`\pm1`$, meet at $`t=1`$, and bounce back along the same line with the velocities exchanged. Center of mass at 0; kinetic energy conserved.
2. **Plastic collision:** $`x_1(t)=-1+t`$, $`x_2(t)=1-t`$ for $`t<1`$, and $`x_1=x_2=0`$ for $`t\ge1`$. Center of mass at 0; kinetic energy lost.
3. **Orthogonal collision:** the roots of $`z^2-(1-t)`$, $`a_{1,2}=\pm\sqrt{1-t}`$, real for $`t<1`$ and purely imaginary for $`t>1`$. They come in along the real axis and leave along the imaginary axis. Center of mass at 0.
4. **$`\pi/3`$ triple collision:** roots of $`z^3-(1-t)`$. Three bodies on rays at angles $`0,\pm\frac{2\pi}{3}`$ coming in, leaving along the rays rotated by $`\frac\pi3`$. Center of mass at 0. (Before the collision, the motion is radial along three rays, so "one-dimensional" per body.)
5. **Annihilation (seen on the real line):** the same roots of $`z^2-(1-t)`$, considered only as *real* roots: two real roots for $`t<1`$, none for $`t>1`$. On the real line they annihilate; in $`\mathbb{C}`$, this is the orthogonal collision of item 3.
6. **Passing through (KdV solitons):** two solitons $`u=2\kappa^2\mathrm{sech}^2(\kappa(x-4\kappa^2t))`$ of different speeds overlap and emerge unchanged, with only a phase shift. Momentum $`\int u\,dx`$ and energy $`\int u^2\,dx`$ are conserved exactly, along with infinitely many further integrals.
7. **Avoided crossing:** eigenvalues of $`\begin{pmatrix}t&\varepsilon\\\varepsilon&-t\end{pmatrix}`$, namely $`\pm\sqrt{t^2+\varepsilon^2}`$. They approach to distance $`2\varepsilon`$ and repel without meeting. Their sum (trace) is 0 throughout.

In examples 3–5 and 7, the "momentum" conservation is the fixed trace or fixed sum of roots, which comes from holding the subleading coefficient constant.


## Prompt 12

**Zvi:** Suppose that our variables are complex numbers $`x,y\in \mathbb{C}`$. The surface

```math
P(x,y)=t
```

can be understood as a physics of two spatial dimensions and one time dimension. I would like to understand the conservation law in such physics.

**Claude:**

Good idea. Let me set it up so the conservation laws become visible.

**The setup.** Let $`P(x,y)`$ be a polynomial in two complex variables. For each $`t`$, the level set
```math
C_t=\{(x,y)\in\mathbb{C}^2: P(x,y)=t\}
```
is a complex curve, a Riemann surface of real dimension 2. The family $`\{C_t\}`$ is the "history" of this two-dimensional space, with $`t`$ as time.

**Conservation law 1: Vieta along slices.** For each fixed $`x`$, the points of $`C_t`$ above $`x`$ are the roots in $`y`$ of $`P(x,y)-t=0`$. If $`P`$ has degree $`d`$ in $`y`$ with leading coefficient independent of $`x`$, write $`P(x,y)=y^d+c_1(x)y^{d-1}+\cdots+c_d(x)`$. Then the sum of the $`y`$-roots over each $`x`$ is $`-c_1(x)`$, *independent of* $`t`$: on every vertical slice, the center of mass is conserved. That's a direct generalization of the root example.

**Conservation law 2: topology between critical values.** Away from the critical values of $`P`$ (where $`C_t`$ is singular), all the curves $`C_t`$ are diffeomorphic: the genus and the number of punctures are conserved. At a critical value, the topology changes by a vanishing cycle, as in Picard–Lefschetz theory.

**Conservation law 3: periods and the Gauss–Manin connection.** For a holomorphic differential form $`\omega`$ on $`C_t`$ and a cycle $`\gamma_t`$ moved continuously with $`t`$, the period $`\int_{\gamma_t}\omega`$ changes with $`t`$ according to a linear differential equation (the Picard–Fuchs equation). For special choices, such as $`\omega=\frac{dx}{\partial P/\partial y}`$ (residue forms) and cycles invariant under the flow, the periods are conserved. Going around a critical value transforms the cycles linearly (monodromy), which is a discrete conservation law: the intersection form on cycles is preserved.

**Conservation law 4: the residue theorem.** Sums of residues of meromorphic forms on a compact curve vanish, which gives exact identities relating "charges" at different points of $`C_t`$, for every $`t`$.

So in "polynomial physics", the conservation laws are algebraic (Vieta), topological (genus between critical values, intersection form) and analytic (periods, residues), and they all come from the holomorphic structure, which is very rigid.


## Prompt 13

**Zvi:** Let's call such physics “polynomial physics”. Which polynomials have rotational symmetry
and an analog of angular momentum?

**Claude:**

Rotational symmetry needs an action of a circle group, and there are two natural kinds.

**1. Holomorphic polynomials with a $`\mathbb{C}^*`$-action (weighted homogeneity).** If
```math
P(\lambda^{a}x,\lambda^{b}y)=\lambda^{d}P(x,y)\quad\text{for all }\lambda\in\mathbb{C}^*,
```
then $`P`$ is quasi-homogeneous with weights $`(a,b)`$. Taking $`\lambda=e^{i\theta}`$ gives a rotation that maps the level set $`P=t`$ to $`P=e^{id\theta}t`$. The level sets with $`|t|`$ fixed are rotated into each other, and the level set $`P=0`$ is invariant. Examples: $`x^2+y^2`$, $`x^3+y^2`$ (weights $`(2,3)`$, degree 6), $`x^ky^l`$. The Milnor fibration of such a singularity has a monodromy given by this rotation.

**2. Polynomials invariant under a rotation.** If $`P(e^{ia\theta}x,e^{ib\theta}y)=P(x,y)`$ for all $`\theta`$, then each level set is mapped to itself. For holomorphic $`P`$, this forces $`P`$ to be a function of monomials $`x^my^n`$ with $`am+bn=0`$; with $`(a,b)=(1,-1)`$, $`P=f(xy)`$. These level sets $`xy=c`$ carry a genuine circle action $`(x,y)\mapsto(e^{i\theta}x,e^{-i\theta}y)`$.

**The analogue of angular momentum.** By Noether's theorem, a symmetry of a Lagrangian gives a conserved quantity. If the dynamics on the level set is geodesic motion for the metric induced from $`\mathbb{C}^2=\mathbb{R}^4`$, and the rotation is an isometry (which it is, since $`e^{i\theta}`$ preserves the Euclidean metric), then along any geodesic $`\gamma(s)=(x(s),y(s))`$ the quantity
```math
J=\langle\dot\gamma,X\rangle,\qquad X=(iax,\,iby),
```
is conserved. Writing it out, $`J=a\,\mathrm{Im}(\bar x\dot x)+b\,\mathrm{Im}(\bar y\dot y)`$ (up to sign convention): the angular momentum of the two complex coordinates, weighted by $`a`$ and $`b`$.

**Non-holomorphic polynomials** in $`|x|^2`$ and $`|y|^2`$, like the one you mention next, are invariant under *two* independent rotations, $`x\mapsto e^{i\alpha}x`$ and $`y\mapsto e^{i\beta}y`$, and have two angular momenta.


## Prompt 14

**Zvi:** I'd like to understand which polynomial physics respects general relativity.

**Claude:**

General relativity needs a *Lorentzian* metric, with one time direction, satisfying Einstein's equations. The level sets of a polynomial in $`\mathbb{C}^2=\mathbb{R}^4`$ with the Euclidean metric inherit a *Riemannian* metric, so they can't be spacetimes of general relativity as they stand. But there's a classical way polynomial level sets do give solutions of Einstein's equations: **quadrics in a flat space of indefinite signature**.

**De Sitter and anti-de Sitter spacetimes.** In five-dimensional Minkowski space $`\mathbb{R}^{1,4}`$ with coordinates $`(X_0,\dots,X_4)`$, the hyperboloid
```math
-X_0^2+X_1^2+X_2^2+X_3^2+X_4^2=\alpha^2
```
with the induced metric is **de Sitter space**, a solution of Einstein's equations with a positive cosmological constant $`\Lambda=3/\alpha^2`$: a model of a universe dominated by dark energy, like ours in the far future. Similarly, $`-X_0^2-X_1^2+X_2^2+X_3^2+X_4^2=-\alpha^2`$ in $`\mathbb{R}^{2,3}`$ is **anti-de Sitter space**, with negative $`\Lambda`$. Both are level sets of quadratic polynomials, and their isometry groups ($`SO(1,4)`$ and $`SO(2,3)`$) come directly from the symmetry of the polynomial.

**In two dimensions** (one space, one time), the hyperboloid $`-X_0^2+X_1^2+X_2^2=\alpha^2`$ in $`\mathbb{R}^{1,2}`$ is two-dimensional de Sitter space, which fits your "two spatial dimensions plus time" idea most closely if you take one space dimension. Note that in $`2+1`$ dimensions general relativity has no local degrees of freedom: all vacuum solutions are locally flat, de Sitter or anti-de Sitter.

**So the answer:** a polynomial physics respects general relativity if the polynomial is a non-degenerate quadratic form of indefinite signature (giving maximally symmetric spacetimes), or more generally if the induced metric on its level set happens to satisfy Einstein's equations, which is a strong condition. Higher-degree polynomials generally give metrics that don't satisfy the vacuum equations, so they'd need "matter" to be consistent with general relativity, whose stress-energy is then determined by the curvature of the level set.


## Prompt 15

**Zvi:** I'd like to understand the conservation law and geodesic of the polynomial physics where the polynomial is

```math
|x|^4+|y|^4+\lambda |x|^2 |y|^2
```


**Claude:**

The polynomial
```math
F(x,y)=|x|^4+|y|^4+\lambda|x|^2|y|^2
```
depends only on $`|x|^2`$ and $`|y|^2`$, so it has a large symmetry group, and its level set $`S_t=\{F=t\}`$ inherits it.

**Symmetries**
1. Two independent phase rotations: $`x\mapsto e^{i\alpha}x`$ and $`y\mapsto e^{i\beta}y`$, a torus $`T^2=U(1)\times U(1)`$.
2. The swap $`x\leftrightarrow y`$.
3. Complex conjugation of either coordinate.
4. For $`\lambda=2`$, $`F=(|x|^2+|y|^2)^2`$, which is invariant under all of $`U(2)`$ (and $`SO(4)`$): $`S_t`$ is the round 3-sphere of radius $`t^{1/4}`$.

**Conservation laws for geodesics.** Take geodesic motion on $`S_t`$ with the metric induced from $`\mathbb{C}^2=\mathbb{R}^4`$. Each continuous symmetry is an isometry, so by Noether's theorem there are two conserved angular momenta:
```math
J_x=\mathrm{Im}(\bar x\,\dot x),\qquad J_y=\mathrm{Im}(\bar y\,\dot y),
```
together with the energy $`E=\frac12(|\dot x|^2+|\dot y|^2)`$. Since $`S_t`$ is three-dimensional and $`E`$, $`J_x`$, $`J_y`$ are three independent conserved quantities in involution, **the geodesic flow is completely integrable** (in the Liouville sense), like geodesics on a surface of revolution with Clairaut's relation.

**The structure of geodesics.** Use coordinates $`x=r_1e^{i\phi_1}`$, $`y=r_2e^{i\phi_2}`$. The level set fixes a relation between $`r_1`$ and $`r_2`$: $`r_1^4+r_2^4+\lambda r_1^2r_2^2=t`$, a curve in the $`(r_1,r_2)`$ quarter-plane. So $`S_t`$ is a torus fibration over that curve: over each point, a torus of angles $`(\phi_1,\phi_2)`$, degenerating to circles at the ends where $`r_1=0`$ or $`r_2=0`$. Geodesics wind around the torus with angular speeds $`\dot\phi_i=J_i/r_i^2`$ while moving along the profile curve, bouncing between turning points where the effective potential $`\frac{J_1^2}{2r_1^2}+\frac{J_2^2}{2r_2^2}`$ equals the energy. Special geodesics include the circles $`\{y=0,\ |x|=t^{1/4}\}`$ and $`\{x=0,\ |y|=t^{1/4}\}`$, which are closed geodesics by symmetry.

**Dependence on $`\lambda`$.** For $`\lambda>-2`$, $`F`$ is positive away from the origin and $`S_t`$ is compact (diffeomorphic to $`S^3`$), so all geodesics are bounded and quasi-periodic. For $`\lambda=2`$, the round sphere, all geodesics are great circles, closed with the same period. For $`\lambda\le-2`$, $`S_t`$ becomes non-compact, and some geodesics escape to infinity.


## Prompt 16

**Zvi:** Is the set

```math
S=\{(x,y)\in \mathbb{C}^2: |x|^4+|y|^4+\lambda |x|^2 |y|^2=t \}
```

a Riemannian manifold?

**Claude:**

Yes, for $`t\ne0`$ (and for $`t>0`$ it's non-empty), $`S`$ is a smooth 3-dimensional submanifold of $`\mathbb{C}^2=\mathbb{R}^4`$, and with the induced metric it's a Riemannian manifold.

**Smoothness.** By the regular value theorem, it's enough that $`\nabla F\ne0`$ on $`S`$. Treating $`F`$ as a real function, its gradient in the $`\bar x`$ and $`\bar y`$ directions is proportional to
```math
\frac{\partial F}{\partial\bar x}=x\,(2|x|^2+\lambda|y|^2),\qquad \frac{\partial F}{\partial\bar y}=y\,(2|y|^2+\lambda|x|^2).
```
Both vanish only if
- $`x=y=0`$, which gives $`t=0`$; or
- $`x=0`$ and $`2|y|^2=0`$, so $`y=0`$ as well; similarly with $`x,y`$ swapped; or
- $`x,y\ne0`$ with $`2a+\lambda b=0`$ and $`2b+\lambda a=0`$, where $`a=|x|^2`$, $`b=|y|^2>0`$. This linear system has a nonzero solution only if $`\lambda^2=4`$. For $`\lambda=-2`$ it gives $`a=b`$, where $`F=a^2+a^2-2a^2=0`$, so again $`t=0`$. For $`\lambda=2`$ it requires $`a=-b`$, impossible.

So every $`t\ne0`$ is a regular value, and $`S_t`$ is a smooth hypersurface.

**Riemannian structure.** Any smooth submanifold of Euclidean space carries the induced (pullback) metric, which is a Riemannian metric. So $`(S_t,g)`$ is a Riemannian 3-manifold.

**Global shape.**
- $`\lambda>-2`$, $`t>0`$: $`F`$ is positive definite in $`(|x|^2,|y|^2)`$, so $`S_t`$ is compact and diffeomorphic to $`S^3`$ (it's star-shaped with respect to the origin, so radial projection gives the diffeomorphism).
- $`\lambda=-2`$: $`F=(|x|^2-|y|^2)^2`$, and $`S_t`$ is the union of two non-compact pieces $`|x|^2-|y|^2=\pm\sqrt t`$.
- $`\lambda<-2`$: $`F`$ is indefinite on the positive quadrant, and $`S_t`$ is non-compact.
- $`t=0`$: for $`\lambda>-2`$, $`S_0=\{0\}`$; for $`\lambda\le-2`$, $`S_0`$ is a singular cone.


## Prompt 17

**Zvi:** Is there an analogous principle for momentum, similar to the principle of least action?

**Claude:**

Yes, there are several, and the relationship runs in both directions.

**Maupertuis' principle (abbreviated action).** For motion at fixed energy $`E`$, the actual path makes stationary the abbreviated action
```math
S_0=\int\mathbf p\cdot d\mathbf q,
```
which is momentum integrated along the path. Historically this was the original "principle of least action" (Maupertuis 1744, made precise by Euler, Lagrange and Jacobi). It's a variational principle *for* momentum, in a sense. Jacobi showed it's equivalent to geodesic motion in the metric $`ds_J^2=2(E-V)\,ds^2`$ (the Jacobi metric), which links back to the geodesics we discussed.

**Momentum-space formulation.** Hamilton's principle can be written in phase space, $`\delta\int(\mathbf p\cdot\dot{\mathbf q}-H)\,dt=0`$, with $`\mathbf p`$ and $`\mathbf q`$ varied independently. Integrating by parts gives the equivalent form $`\delta\int(-\mathbf q\cdot\dot{\mathbf p}-H)\,dt=0`$, a principle in which momentum is the primary variable and position is derived. Some problems (such as motion in a uniform field) look simpler in momentum space.

**Conservation from symmetry (Noether).** The deepest link: conservation of momentum *follows from* the principle of least action whenever the Lagrangian is invariant under translations. So momentum conservation isn't a separate principle; it's a consequence of a variational principle plus a symmetry.

**For the polynomial roots.** The conservation of the sum of roots isn't derived from a variational principle; it comes from holding a coefficient fixed. An interesting question is whether there's a Lagrangian whose Euler–Lagrange equations give the motion of roots as $`t`$ varies, such that translation symmetry yields Vieta's conservation law. For vortices, such a Lagrangian exists: the kinetic energy on the moduli space (the Manton geodesic approximation), and right-angle scattering is a property of the geodesics of that metric. That's a good model for making the polynomial picture into genuine mechanics.


## Prompt 18

**Zvi:** Summarize the dialogue as a humorous cartoon drawing exaggerating the personalities of me and the AI.

**Claude:**

I can't draw images directly in this conversation, but here's a cartoon script you could hand to an illustrator or turn into a quick sketch. I'll exaggerate fondly.

**Panel 1.** *A cluttered professor's office. A bearded professor (you) bursts in, holding a polynomial like a newborn baby. A small, earnest robot (the AI) sits at a desk piled with textbooks labeled "Canon".*
Professor: "Two roots just collided! And they went off at RIGHT ANGLES!"
AI: "Fascinating. Let me cite fourteen sources and a footnote."

**Panel 2.** *A pool table. Two balls labeled $`a_1`$ and $`a_2`$ roll toward each other on the real axis. The robot holds a cue labeled "Momentum".*
AI (proudly): "Conservation of momentum! Vieta says the sum is $`-1`$!"
Professor (whispering to the reader): "It thinks it discovered Vieta."

**Panel 3.** *The balls hit and shoot straight up and down, off the table, into the imaginary axis drawn on the wall.*
AI (sweating, flipping pages): "This is neither elastic nor plastic! It's… it's…"
Professor (triumphant): "ORTHOGONAL!"

**Panel 4.** *The professor scribbles on a whiteboard: "Polynomial physics. General relativity. Quaternions. Lean 4." The robot is buried under a growing avalanche of new questions.*
AI (muffled): "Could you… perhaps… ask one question at a time?"

**Panel 5.** *Calm. The robot hands the professor a neat folder labeled "Things that still need to be proved". The professor sets it on a tall stack of identical folders.*
Professor: "Excellent. Now let's do three roots."

If you'd like an actual image, I can write an SVG version of these panels with simple shapes, which you can open in a browser and edit.


## Prompt 19

**Zvi:** Can you provide a formal proof of this claim using Lean 4?

**Claude:**

I'll formalize the main claims of the dialogue that are precise enough: the roots of $`z^2+z+t`$, the conservation of their sum, and the orthogonality of the directions of separation before and after the collision.

```lean
import Mathlib

open Complex

/-- If s^2 = 1 - 4t, then (-1 ± s)/2 are roots of z^2 + z + t. -/
theorem root_plus (t s : ℂ) (hs : s ^ 2 = 1 - 4 * t) :
    ((-1 + s) / 2) ^ 2 + (-1 + s) / 2 + t = 0 := by
  linear_combination hs / 4

theorem root_minus (t s : ℂ) (hs : s ^ 2 = 1 - 4 * t) :
    ((-1 - s) / 2) ^ 2 + (-1 - s) / 2 + t = 0 := by
  linear_combination hs / 4

/-- "Momentum conservation": the sum of the roots is -1 for every t. -/
theorem roots_sum (s : ℂ) : (-1 + s) / 2 + (-1 - s) / 2 = -1 := by
  ring

/-- Orthogonality: a real separation (before) and a purely imaginary separation (after)
    are orthogonal as vectors in ℝ², i.e. Re (u * conj v) = 0. -/
theorem orthogonal_separation (u v : ℝ) :
    ((u : ℂ) * (starRingEnd ℂ) ((v : ℂ) * I)).re = 0 := by
  simp [Complex.mul_re, Complex.conj_re, Complex.conj_im]
```

**What these prove.** For any choice of square root $`s`$ of $`1-4t`$ (real before the collision, purely imaginary after), the two numbers $`(-1\pm s)/2`$ are the roots, their sum is $`-1`$, and the difference $`a_1-a_2=s`$ is real for $`t< \frac14`$ and purely imaginary for $`t>\frac14`$, so the separations are orthogonal.

As usual, I can't compile this here. The first three are standard uses of `linear_combination` and `ring`; the last may need a slightly different `simp` set depending on the Mathlib version (for example, `Complex.mul_re` and `Complex.conj_ofReal`). Please run it in the Lean web editor.


## Prompt 20

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

Applying the simplex model $`(\mathcal{L},\mathcal{U},\mathcal{D})`$:

**Universe $`\mathcal{U}`$.** Two universes are in play: the mathematical structure of polynomials and their roots (where Vieta's formulas and the square-root behavior near a double root are facts), and the physical universe of colliding bodies (where momentum, energy and angular momentum are conserved).

**Discourse $`\mathcal{D}`$.** The canon of collision mechanics (elastic and plastic collisions, Noether's theorem), algebra (Vieta, discriminants), singularity theory (Morse, Picard–Lefschetz), general relativity (de Sitter as a quadric), and the soliton literature on right-angle scattering, which the dialogue rediscovered.

**Learner $`\mathcal{L}`$.** You, building an analogy between root motion and physical collisions, and pushing it to new cases.

**The main move: an analogy along the edge $`(\mathcal{U},\mathcal{D})`$.** The dialogue's creative step was to translate a mathematical phenomenon (root motion) into a physical narrative (collisions), and then to ask which physical laws hold. That's an attempt to build a functor between two structures, polynomial roots and mechanics, and to find which structure it preserves (momentum) and which it doesn't (kinetic energy).

**Turning points.** Naming the collision "orthogonal" created a new concept in the discourse. Asking about three bodies, curves and higher dimensions tested how far the analogy extends. The questions about general relativity and Riemannian structure moved from analogy to geometry.

**What closed the triangle.** The Lean formalization and the explicit computations check the mathematical claims against the structure itself. The physical claims (right-angle scattering of vortices) connect the analogy to real physics, though in this dialogue they came from the discourse rather than from the learner's own experiments.


## Prompt 21

**Zvi:** What are the weaknesses of the conversation?

**Claude:**

Some weaknesses worth noting:

1. **"Momentum" without dynamics.** The conservation law is the constancy of the sum of roots, which follows from holding a coefficient fixed, not from a force law or a Lagrangian. Calling it momentum is an analogy; without a dynamical principle, there's no reason the other physical laws should hold. The dialogue didn't specify masses, forces or an action, so statements about energy or elasticity rest on definitions chosen after the fact.
2. **Infinite velocities.** The roots move with infinite speed at the collision (the $`\frac{1}{\sqrt{1-4t}}`$ singularity). That's a sign that $`t`$ is a poor time parameter near the collision; physical right-angle scattering (vortices) has finite speeds because the dynamics is different. The dialogue noticed the collision but not this singularity.
3. **Many examples, uneven rigor.** Some examples of orthogonal collisions (eigenvalue collisions, vortices) are exact; others (finance, astrophysics) are looser analogies. They were presented together.
4. **Scope jumps.** The dialogue moved quickly from roots of a quadratic to general relativity and quaternionic geometry. Each jump raised interesting questions, but few were settled, and some answers (on general relativity) depended on reinterpreting the question.
5. **Unverified formal proof.** The Lean code hasn't been compiled.
6. **Missing literature at the start.** Right-angle scattering is known in soliton theory; a literature search early on would have connected the idea to existing work sooner.


## Prompt 22

**Zvi:** Can you provide me with a list of relevant academic sources and references in BibTeX format?

**Claude:**

Here's a list of sources relevant to the dialogue, in BibTeX. These are works I'm confident exist; please verify the details (pages, editions) against the publishers' records before citing.

```bibtex
@book{manton2004topological,
  author    = {Nicholas Manton and Paul Sutcliffe},
  title     = {Topological Solitons},
  publisher = {Cambridge University Press},
  year      = {2004}
}
@book{atiyah1988geometry,
  author    = {Michael Atiyah and Nigel Hitchin},
  title     = {The Geometry and Dynamics of Magnetic Monopoles},
  publisher = {Princeton University Press},
  year      = {1988}
}
@article{samols1992vortex,
  author  = {T. M. Samols},
  title   = {Vortex Scattering},
  journal = {Communications in Mathematical Physics},
  volume  = {145},
  number  = {1},
  pages   = {149--179},
  year    = {1992}
}
@article{ruback1988vortex,
  author  = {P. J. Ruback},
  title   = {Vortex String Motion in the Abelian {Higgs} Model},
  journal = {Nuclear Physics B},
  volume  = {296},
  number  = {3},
  pages   = {669--678},
  year    = {1988}
}
@article{bender1998real,
  author  = {Carl M. Bender and Stefan Boettcher},
  title   = {Real Spectra in Non-{Hermitian} {Hamiltonians} Having {PT} Symmetry},
  journal = {Physical Review Letters},
  volume  = {80},
  number  = {24},
  pages   = {5243--5246},
  year    = {1998}
}
@book{kato1995perturbation,
  author    = {Tosio Kato},
  title     = {Perturbation Theory for Linear Operators},
  publisher = {Springer},
  year      = {1995},
  note      = {Reprint of the 1980 edition}
}
@book{milnor1968singular,
  author    = {John Milnor},
  title     = {Singular Points of Complex Hypersurfaces},
  publisher = {Princeton University Press},
  year      = {1968}
}
@book{arnold1989mathematical,
  author    = {Vladimir I. Arnold},
  title     = {Mathematical Methods of Classical Mechanics},
  edition   = {2nd},
  publisher = {Springer},
  year      = {1989}
}
@book{hawking1973large,
  author    = {Stephen W. Hawking and George F. R. Ellis},
  title     = {The Large Scale Structure of Space-Time},
  publisher = {Cambridge University Press},
  year      = {1973}
}
@article{kac1943average,
  author  = {Mark Kac},
  title   = {On the Average Number of Real Roots of a Random Algebraic Equation},
  journal = {Bulletin of the American Mathematical Society},
  volume  = {49},
  number  = {4},
  pages   = {314--320},
  year    = {1943}
}
```
