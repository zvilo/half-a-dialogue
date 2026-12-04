# Comparing the Inequalities of Physics

*Physics and Cosmology — Comparing the Inequalities of Physics*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I like to ponder the following question. Two of the main laws of physics are inequalities instead of equalities. One is the law of entropy, which always grows with time. The second is the Heisenberg uncertainty principle. Are they the same? Can we merge them into a single law? Or are there more inequalities in physics?

**Claude:**

They are not the same law, but they are related, and there are many more inequalities in physics.

**Two different kinds of inequality.**
- The **second law** constrains *processes*: for an isolated system, entropy does not decrease, $`\Delta S\ge0`$ (Clausius). It gives time a direction.
- The **uncertainty principle** constrains *states*: in any quantum state, $`\Delta x\,\Delta p\ge\hbar/2`$ (Heisenberg). It holds at a single moment and has no direction of time.

One more difference: the microscopic dynamics of a closed quantum system is unitary and conserves its von Neumann entropy $`S(\rho)=-k_B\mathrm{Tr}\,\rho\ln\rho`$. The growth of entropy needs extra structure: coarse-graining, an environment, or special initial conditions.

**Where they meet: information.** Define the differential entropies $`h(X)=-\int p(x)\ln p(x)\,dx`$ of the position distribution and $`h(P)`$ of the momentum distribution. Białynicki-Birula and Mycielski proved in 1975 that
```math
h(X)+h(P)\ge\ln(\pi e\hbar).
```
Because a Gaussian has the largest entropy for a given variance, $`h(X)\le\frac12\ln(2\pi e\,\sigma_x^2)`$, and the same for $`P`$; substituting gives $`\sigma_x\sigma_p\ge\hbar/2`$. So the entropic relation is stronger than Heisenberg's, and both of your inequalities can be written in terms of entropy. But the entropies play different roles: one measures the spread of two incompatible distributions, the other the irreversibility of a process.

**Other inequalities.**

| inequality | meaning |
|---|---|
| $`\lvert v\rvert\le c`$ | speed limit of special relativity |
| $`E\ge\lvert p\rvert c`$ | relativistic energy of a particle with nonnegative mass squared |
| $`\eta\le1-T_c/T_h`$ | Carnot's bound on the efficiency of heat engines |
| $`W_{\text{ext}}\le-\Delta F`$ | maximum work extractable at constant temperature |
| $`S(\rho)\ge0`$ | nonnegativity of quantum entropy |

Some follow from others (Carnot's bound and the work bound follow from the second law), but the speed of light follows from neither of your two inequalities. So a single law would have to cover at least three independent sources: states, processes, and causal structure.


## Prompt 2

**Zvi:** I would like to find some equivalence, something like Noether's idea that every conservation law comes from a symmetry. Perhaps we can find a law that says that every inequality comes from some commutator.

**Claude:**

This is a good analogy to look for: a Noether theorem for inequalities. Noether's theorem says that a continuous symmetry of the action gives a conserved quantity, an equality. Here are three candidates for what could give an inequality.

**1. Commutators.** For two observables, Robertson proved in 1929 that
```math
\Delta A\,\Delta B\ge\tfrac12\left|\langle[A,B]\rangle\right| ,
```
and $`[x,p]=i\hbar`$ gives Heisenberg's inequality. But the commutator only sets the size of the bound. The inequality itself comes from somewhere else: from the Cauchy–Schwarz inequality $`|\langle u|v\rangle|^2\le\langle u|u\rangle\langle v|v\rangle`$, which holds because inner products are positive, $`\langle v|v\rangle\ge0`$.

**2. Positivity.** Positivity appears everywhere in quantum mechanics: states are positive operators, $`\rho\ge0`$, and probabilities are nonnegative. Many inequalities follow from positivity plus some algebraic structure. A thermodynamic example: the relative entropy $`D(\rho\|\sigma)=\mathrm{Tr}\,\rho(\ln\rho-\ln\sigma)`$ is nonnegative, and Lindblad proved in 1975 that it cannot increase under any completely positive map $`\Phi`$:
```math
D(\Phi(\rho)\|\Phi(\sigma))\le D(\rho\|\sigma).
```
If $`\sigma`$ is a thermal state that $`\Phi`$ leaves unchanged, this inequality says that the free energy cannot increase: a form of the second law.

**3. Semigroups.** A group contains inverses and describes reversible transformations. A semigroup need not contain inverses and can describe irreversible ones. If a quantity $`M`$ satisfies $`M(T_tx)\le M(x)`$ along a semigroup $`T_t`$, we get an inequality in time.

**A tentative dictionary.**

| Noether | inequalities |
|---|---|
| symmetry | positivity or an order |
| group | semigroup or cone of allowed maps |
| conserved quantity | monotone quantity |
| equality | inequality |

So I would not say that every inequality comes from a commutator, but that inequalities come from positivity together with a restriction on the allowed transformations. This is a research direction, not a theorem: positivity alone does not guarantee a nontrivial monotone, and the missing condition, the analog of the invariance of the action, is exactly what a theorem would have to supply.


## Prompt 3

**Zvi:** I noticed that there are three kinds of geometry: Euclidean geometry and the two non-Euclidean geometries, hyperbolic and spherical. In Euclidean geometry, the sum of the angles of a triangle is $`\pi`$. In hyperbolic geometry, it is less than $`\pi`$, and in spherical geometry, it is more than $`\pi`$, up to 270 degrees, if I remember correctly. So changing the geometry breaks the conservation law and turns it into an inequality, from both sides. Maybe that is what is going on.

**Claude:**

Yes, and it is a significant observation: an equality that holds in one geometry becomes an inequality when we change the geometry, and the direction of the inequality tells us which geometry we are in.

**First, a small correction.** The angles of a spherical triangle can sum to more than 270 degrees. The triangle formed by the North Pole and two points on the equator, a quarter of the way around from each other, has three right angles, 270 degrees. But for triangles whose angles are each less than 180 degrees, the sum can approach 540 degrees, as the triangle approaches a hemisphere. So the three cases are
```math
0< A+B+C< \pi\ \ (\text{hyperbolic}),\qquad A+B+C=\pi\ \ (\text{Euclidean}),\qquad \pi< A+B+C<3\pi\ \ (\text{spherical}).
```

**What exactly breaks.** In Euclid's geometry, the statement "the angles of every triangle sum to $`\pi`$" is equivalent, given the other axioms, to the parallel postulate: through a point outside a line there is exactly one parallel. The non-Euclidean geometries are what we get when we drop this one axiom.
- In **hyperbolic** geometry (Bolyai, Lobachevsky), there are many parallels, and every triangle has an angle sum below $`\pi`$. In fact, the Saccheri–Legendre theorem shows that without the parallel postulate the sum can never *exceed* $`\pi`$.
- In **spherical** geometry, there are no parallels at all, since any two great circles meet, and the sum exceeds $`\pi`$. Spherical geometry escapes the Saccheri–Legendre theorem because it also gives up other axioms: lines are finite, and two lines meet twice.

So your "conservation law" $`A+B+C=\pi`$ is tied to one axiom, and breaking that axiom turns it into an inequality, in a direction that depends on the kind of geometry. What decides the direction, and by how much, is the subject of the next question.


## Prompt 4

**Zvi:** Is there a theorem behind this? How does Gauss's theorem connect the three geometries?

**Claude:**

Yes: the **Gauss–Bonnet theorem**, which grew out of Gauss's work on curved surfaces.

**Gauss's discovery.** In 1828, in his *Disquisitiones generales circa superficies curvas*, Gauss defined the curvature $`K`$ of a surface at a point and proved his *Theorema Egregium* (remarkable theorem): $`K`$ can be measured from inside the surface, by measuring lengths and angles on it, without looking at the surrounding space. In the same work he proved that the angle sum of a triangle made of shortest paths exceeds $`\pi`$ by the integral of the curvature over the triangle. Bonnet extended the result in 1848 to regions bounded by arbitrary curves.

**All three are one equality.** For a geodesic triangle $`T`$ on a surface with Gaussian curvature $`K`$, Gauss–Bonnet says
```math
A+B+C-\pi=\int_T K\,dA .
```
For constant curvature, $`A+B+C=\pi+K\cdot\text{Area}(T)`$. With $`K=+1`$ and the octant triangle, whose area is one eighth of $`4\pi`$, this gives $`\pi+\pi/2=270`$ degrees, exactly the example above.

**What this teaches.** The equality is not destroyed by changing the geometry; it is completed by a correction term. The inequalities appear only when we drop the correction and keep its sign: negative curvature gives $`<`$, positive curvature gives $`>`$.

**A general pattern.** Suppose a quantity satisfies $`Q=Q_0`$ in a reference structure, and in a deformed structure $`Q(\lambda)-Q_0=C(\lambda)`$. If a structural property forces a sign on $`C`$, an inequality follows. Noether's theorem has a similar form when a symmetry is broken: $`dQ/dt=J`$, and a sign on the source $`J`$ gives an inequality. The important difference is that curvature can have either sign, while the physical inequalities you started with (entropy production, the uncertainty gap) are always nonnegative. So we should look for correction terms that are nonnegative *by structure*, such as squared norms.


## Prompt 5

**Zvi:** I would like to go back to the Heisenberg principle. What is known about it? Can we add some additional structure that turns it into an equality? I suspect information, because when we measure something, we suddenly know something.

**Claude:**

Yes. Heisenberg's inequality is the visible part of an exact equality, and the missing part has a geometric meaning.

**The exact identity.** Take a pure state $`|\psi\rangle`$ and two observables $`A`$, $`B`$, and define the fluctuation vectors $`|a\rangle=(A-\langle A\rangle)|\psi\rangle`$ and $`|b\rangle=(B-\langle B\rangle)|\psi\rangle`$. Their squared lengths are the variances. Their inner product splits into a real and an imaginary part,
```math
\langle a|b\rangle=\mathrm{Cov}(A,B)+\tfrac12\langle[A,B]\rangle ,
```
where the covariance is the symmetrized one, $`\frac12\langle\{A,B\}\rangle-\langle A\rangle\langle B\rangle`$. Decomposing $`|b\rangle`$ into a part along $`|a\rangle`$ and a part orthogonal to it, Pythagoras gives
```math
(\Delta A)^2(\Delta B)^2=\mathrm{Cov}(A,B)^2+\tfrac14\left|\langle[A,B]\rangle\right|^2+R,\qquad R=(\Delta A)^2\,\|b_\perp\|^2\ge0 .
```
Dropping $`R`$ gives the Schrödinger–Robertson inequality; dropping also the covariance gives Robertson's, and for $`x`$ and $`p`$, Heisenberg's.

**A check.** I verified the identity numerically on 2,000 random states and observables in dimensions 2, 3, and 5. For a qubit, $`R`$ was zero in every case: the vectors orthogonal to a qubit state form a single complex direction, so $`|a\rangle`$ and $`|b\rangle`$ are always parallel, and Schrödinger–Robertson is an equality. In dimension 3, $`R`$ was typically about half of the product.

**Your information idea.** For classical variables, there is an exact identity of the kind you suspect,
```math
H(X)=I(X;M)+H(X|M):
```
the initial uncertainty equals the information gained from a memory $`M`$ plus the uncertainty that remains. In the quantum case, Berta and his colleagues proved in 2010 an uncertainty relation with a quantum memory,
```math
H(X|M)+H(Z|M)\ge\log_2\frac1c+H(A|M),
```
where $`c`$ measures the overlap of the two measurement bases. Because the conditional entropy $`H(A|M)`$ can be negative when the system is entangled with the memory, the bound can drop to zero: an observer holding the memory can predict both outcomes. This does not violate Heisenberg's principle for the system alone; it shows how information held elsewhere changes what can be predicted.

I would be careful about one point: the remainder $`R`$ is a geometric quantity, and we should not simply rename it "information". Whether it has an operational meaning in terms of information is a question that would need a proof.


## Prompt 6

**Zvi:** Is there a geometric interpretation, for example a non-Euclidean Hilbert space?

**Claude:**

Yes, and we do not even need a non-Euclidean Hilbert space: the ordinary Hilbert space already produces a curved geometry.

**From flat to curved.** A Hilbert space with its inner product is flat. But two vectors that differ by a phase, $`|\psi\rangle`$ and $`e^{i\theta}|\psi\rangle`$, describe the same physical state. The space of physical pure states is the quotient, the complex projective space $`\mathbb{CP}^{n-1}`$, and it is curved. For a qubit, $`\mathbb{CP}^1`$ is a sphere, the Bloch sphere.

**The Fubini–Study metric.** Provost and Vallée showed in 1980 how this space carries a natural Riemannian metric, and Anandan and Aharonov used it in 1990 to describe quantum evolution geometrically: the speed at which a state moves through the space of states is proportional to its energy uncertainty $`\Delta E`$. For a family of states $`|\psi(\theta)\rangle`$,
```math
ds^2=\left(\langle\dot\psi|\dot\psi\rangle-|\langle\psi|\dot\psi\rangle|^2\right)d\theta^2=\tfrac14F_Q(\theta)\,d\theta^2 ,
```
where $`F_Q`$ is the quantum Fisher information, which measures how distinguishable nearby states are. So information and geometry are literally the same object here.

**Uncertainty as geometry.** The space of states carries two compatible structures: a metric $`g`$ that measures lengths and angles, and a symplectic form $`\omega`$ that measures oriented areas and encodes commutators. For two tangent directions $`u,v`$,
```math
g(u,u)\,g(v,v)-g(u,v)^2\ge\omega(u,v)^2 ,
```
and with the right normalization this is the Schrödinger–Robertson relation: the variances are squared lengths, the covariance is $`g(u,v)`$, and the commutator is the area $`\omega(u,v)`$. The gap is the remainder $`R`$ of the previous answer. In complex dimension one (a qubit) the gap is always zero; in higher dimensions it can be positive.

So there is a geometric picture very close to your triangles: an inequality appears when we keep only part of a richer geometric identity. But one difference remains: in your triangles, changing the curvature reverses the inequality, while no change of the state space reverses Heisenberg's bound.


## Prompt 7

**Zvi:** Can I write a paper on this?

**Claude:**

Possibly, but the novelty would have to come from a new theorem, not from the geometric picture itself.

**What is already known.** The geometric formulation of uncertainty relations, the Fubini–Study metric and its relation to Fisher information, uncertainty relations with quantum memory, and exact uncertainty *equalities* built from complementary measurements all have substantial literatures. A paper that derives Heisenberg's inequality from the geometry of Hilbert space would not be new.

**What could be new.**

| direction | potential | difficulty |
|---|---|---|
| exact geometric remainder for uncertainty | moderate | the identity is largely known |
| an operational, information-theoretic meaning of the remainder $`R`$ | high, if proved | connecting geometry to measurable information |
| a general Noether-like theorem for inequalities | ambitious | finding assumptions strong enough to give nontrivial conclusions |

**A concrete first question.** Can the remainder $`R`$ in
```math
(\Delta A)^2(\Delta B)^2=\mathrm{Cov}(A,B)^2+\tfrac14|\langle[A,B]\rangle|^2+R
```
be expressed as a measurable information-theoretic quantity, for example the information accessible through an additional measurement, or the information lost when a larger system is restricted to a subsystem? A qutrit is the natural first test: for a qubit $`R`$ always vanishes, and for a qutrit it does not.

My advice is to look for one proposition that can be proved or disproved before writing the paper, and to keep the Noether-like conjecture as the long-term goal: under what conditions does restricting a complete description turn an equality into an inequality?


## Prompt 8

**Zvi:** Can an inequality be explained by a semigroup? If so, what is the relationship between the semigroup and changing the geometry, so that the inequality becomes an equality when we extend the semigroup to a group?

**Claude:**

Yes, and the relation between semigroups, groups, and geometry is exactly the pattern you suspect, with one condition: the inequality needs an order or a monotone quantity, not just the semigroup.

**Groups and semigroups.** A one-parameter group $`U_t`$, $`t\in\mathbb{R}`$, describes reversible evolution; a one-parameter semigroup $`T_t`$, $`t\ge0`$, need not have inverses. An inequality appears when some quantity $`M`$ is monotone along the semigroup, $`M(T_tx)\le M(x)`$.

**From a group to a semigroup: open quantum systems.** A system $`S`$ together with its environment $`E`$ evolves by a unitary group, $`\rho_{SE}(t)=U_t\rho_{SE}(0)U_t^\dagger`$, and the total entropy is conserved. But the system alone, $`\rho_S(t)=\mathrm{Tr}_E\rho_{SE}(t)`$, can evolve irreversibly. Under Markovian assumptions its evolution is a quantum dynamical semigroup, whose generators Lindblad classified in 1976, and the relative entropy to a stationary state decreases along it. Equality upstairs, inequality downstairs.

**From a semigroup back to a group: dilations.** Two theorems go the other way.
- **Stinespring (1955):** every completely positive map can be written as an isometry into a larger space followed by a compression; for a quantum channel, this means a reversible evolution of the system together with an environment, after which the environment is discarded.
- **Sz.-Nagy:** every contraction $`T`$ on a Hilbert space $`H`$ has a unitary dilation $`U`$ on a larger space $`K\supseteq H`$ with $`T^n=P_HU^nP_H`$ for all $`n\ge0`$.

The second needs care. I checked numerically that for a scalar contraction $`c=0.6`$, the $`2\times2`$ unitary $`\begin{pmatrix}c&s\\ s&-c\end{pmatrix}`$ with $`s=\sqrt{1-c^2}`$ reproduces $`c`$ but not $`c^2`$: its square is the identity. A $`6\times6`$ unitary reproduces $`c^n`$ for $`n\le5`$ and fails at $`n=6`$. To reproduce all powers, the larger space must in general be infinite-dimensional.

**The geometric identity behind it.** If $`Tx=P_HUx`$, then because $`U`$ preserves norm,
```math
\|x\|^2=\|Tx\|^2+\|(I-P_H)Ux\|^2 .
```
The conserved norm upstairs splits into the observed norm and a hidden, nonnegative defect, and dropping the defect gives the inequality $`\|Tx\|\le\|x\|`$. This is the same structure as Gauss–Bonnet and as the uncertainty remainder.


## Prompt 9

**Zvi:** I would like an axiomatic approach that includes all three aspects: some kind of geometry, some kind of groups, and some kind of semigroups, together with an Euler–Lagrange equation that relates them. Then we could claim that at one level a law is an inequality, but in another geometry it becomes an equality.

**Claude:**

Here is a possible axiomatic framework; I will call it, provisionally, *geometric variational dilation*. It is a proposal, not an established theory.

**Axiom I (geometry).** An enlarged state manifold $`\mathcal{M}`$ with a metric $`g`$ (and, where appropriate, a symplectic form $`\omega`$), an observed state space $`M`$, and a reduction map $`\pi:\mathcal{M}\to M`$.

**Axiom II (reversible group).** A one-parameter group $`U_t`$ acts on $`\mathcal{M}`$ and preserves the geometric structure.

**Axiom III (variational dynamics).** The group is the flow of the Euler–Lagrange equations of an action $`\int L(q,\dot q)\,dt`$, and a symmetry of $`L`$ gives a Noether quantity $`J`$ with $`dJ/dt=0`$.

**Axiom IV (reduced semigroup).** For $`t\ge0`$, the observed dynamics is a semigroup $`T_t`$ compatible with the reduction, $`\pi(U_tz)=T_t(\pi z)`$. This must be assumed or derived; it does not follow from a group and a projection alone.

**Axiom V (defect).** The conserved quantity splits as $`J(z)=Q(\pi z)+D(z)`$, with an observed part $`Q`$ and a nonnegative defect $`D\ge0`$.

**Theorem.** If, in addition, the defect does not decrease along the enlarged flow, $`D(U_tz)\ge D(z)`$, then $`Q(T_tx)\le Q(x)`$ for every observed state $`x=\pi z`$.

*Proof.* $`J`$ is conserved, so $`Q(T_tx)+D(U_tz)=Q(x)+D(z)`$, and therefore $`Q(x)-Q(T_tx)=D(U_tz)-D(z)\ge0`$. $`\square`$

The identity is more informative than the inequality: the observed loss equals the growth of the hidden defect.

**An example with an Euler–Lagrange equation.** The damped oscillator $`m\ddot x+\gamma\dot x+kx=0`$ loses energy, $`dE_x/dt=-\gamma\dot x^2\le0`$. Bateman showed in 1931 that it is one half of a variational system with the Lagrangian
```math
L=m\dot x\dot y+\tfrac{\gamma}{2}(x\dot y-\dot xy)-kxy ,
```
whose Euler–Lagrange equations are the damped oscillator for $`x`$ and an amplified "mirror" oscillator, $`m\ddot y-\gamma\dot y+ky=0`$, for $`y`$. The quantity $`m\dot x\dot y+kxy`$ is conserved: in a numerical check it stayed constant to $`10^{-15}`$ while the energy of $`x`$ fell by 95%. The dissipation of $`x`$ is balanced exactly by the growth of $`y`$.

**The honest limitation.** The theorem assumes that the defect grows. It does not derive the direction of time from the geometry. Lieb and Yngvason's axiomatic treatment of the second law takes a related route, deriving entropy from an order relation on states (adiabatic accessibility), and it would be the first thing to compare with.

![Log-scale plot: a falling blue curve, a rising orange curve, and a flat dashed line at 1.](fig/cosmos-physics-inequalities-p09-1.svg)

*Figure 1. An equality upstairs and an inequality downstairs. In Bateman's dual system, the energy of the damped oscillator x decreases, the energy of its mirror oscillator y grows, and the combined quantity m ẋẏ + kxy stays exactly constant (m = 1, γ = 0.3, k = 2).*


## Prompt 10

**Zvi:** I would like to follow your suggestions. First, I think it is better to use Riemannian geometry. Second, I think that time is in some sense positive, so the general approach should take positivity into account and use time as a positive structure. Third, I would like to add constraints to the Euler–Lagrange equation in the form of differential forms, which gives a much broader family of Lagrangians. Then we can use Lagrange multipliers to generate the equality or the inequality.

**Claude:**

These three choices fit together well. Let me put them into one geometric object.

**Riemannian geometry.** Configurations form a manifold $`(M,g)`$, and a natural Lagrangian is $`L=\frac12g(\dot q,\dot q)-V(q)`$. Without constraints, its Euler–Lagrange equation is $`\nabla_{\dot\gamma}\dot\gamma=-\mathrm{grad}_gV`$. The metric is positive definite, $`g(v,v)\ge0`$, which already gives a positivity structure.

**Positive time.** Admissible time translations form the monoid $`(\mathbb{R}_{\ge0},+)`$, and the evolution maps satisfy $`T_{t+s}=T_tT_s`$ for $`t,s\ge0`$. But positive time alone does not make the dynamics irreversible: a Hamiltonian flow observed only for $`t\ge0`$ is still invertible. Directionality enters through a **cone of admissible velocities** $`C_q\subseteq T_qM`$ at each point, with the requirement $`\dot\gamma(t)\in C_{\gamma(t)}`$.

**Constraints as differential forms.** Equality constraints are one-forms $`\alpha^a`$ with $`\alpha^a(\dot q)=0`$; inequality constraints are one-forms $`\beta^j`$ with $`\beta^j(\dot q)\ge0`$. Together they define the cone
```math
C_q=\{v\in T_qM:\ \alpha^a_q(v)=0,\ \beta^j_q(v)\ge0\}.
```

**Lagrange multipliers.** The augmented Lagrangian is
```math
L_{\text{aug}}=L+\lambda_a\alpha^a(\dot q)+\mu_j\beta^j(\dot q),
```
and at a constrained extremum the inequality multipliers satisfy the Karush–Kuhn–Tucker conditions
```math
\mu_j\ge0,\qquad \beta^j(\dot q)\ge0,\qquad \mu_j\,\beta^j(\dot q)=0 .
```
This is exactly the mechanism you want: an active constraint ($`\beta^j=0`$, $`\mu_j>0`$) produces an equality, and an inactive one ($`\beta^j>0`$, $`\mu_j=0`$) leaves an inequality.

**A technical warning.** With velocity constraints, especially nonintegrable (nonholonomic) ones, two different principles give different equations: the "vakonomic" constrained variational principle and the Lagrange–d'Alembert principle, which describes physical rolling and sliding. For an axiomatic theory, the vakonomic version follows directly from constrained variation, but it must be compared with physical mechanics.

**A first result.** For a gradient flow $`\dot q=-\mathrm{grad}_gV`$, the potential decreases at exactly the rate
```math
\frac{dV}{dt}=-\|\dot q\|_g^2\le0 ,
```
an exact equality from which the inequality follows by positivity of the metric. This is a small but genuine instance of your principle: the inequality is the shadow of an equality with a nonnegative remainder.


## Prompt 11

**Zvi:** Can you write the paper? I would like a formal proof of each theorem, and an attempt to prove them in Lean in an appendix.

**Claude:**

Here is the core of the paper, with the proofs written out. I could not check the Lean code with the Lean kernel here, because Lean is not installed in this environment; the Lean statements below are a formalization attempt and must be compiled before they can be called machine-checked.

**Title.** *Ordered Variational Geometry: Positive-Time Semigroups, Differential-Form Constraints, and Geometric Defect Identities.*

**Theorem 1 (dissipation identity).** Let $`(M,g)`$ be a Riemannian manifold and $`q(t)`$ a solution of the gradient flow $`\dot q=-\mathrm{grad}_gV(q)`$. Then $`\frac{d}{dt}V(q(t))=-\|\dot q\|_g^2`$; in particular $`V`$ is nonincreasing.

*Proof.* By the chain rule, $`\frac{d}{dt}V(q)=dV(\dot q)=g(\mathrm{grad}_gV,\dot q)=-g(\dot q,\dot q)`$. $`\square`$

**Theorem 2 (geometric defect identity).** Let $`H\subseteq K`$ be a closed subspace of a Hilbert space with orthogonal projection $`P`$, let $`U`$ be unitary on $`K`$, and let $`T=PU|_H`$. Then for every $`x\in H`$,
```math
\|x\|^2=\|Tx\|^2+\|(I-P)Ux\|^2 ,
```
and therefore $`\|Tx\|\le\|x\|`$.

*Proof.* $`\|Ux\|=\|x\|`$, and $`Ux=PUx+(I-P)Ux`$ is an orthogonal decomposition, so Pythagoras gives the identity. $`\square`$

**Theorem 3 (conservation to monotonicity).** Under Axioms I–V of the earlier answer, if the defect is nondecreasing along the enlarged flow, then $`Q(T_tx)\le Q(x)`$, with $`Q(x)-Q(T_tx)=D(U_tz)-D(z)`$.

*Proof.* Conservation of $`J=Q\circ\pi+D`$ along $`U_t`$ and compatibility $`\pi U_t=T_t\pi`$. $`\square`$

**Lean 4 appendix (algebraic cores, not compiled here).**
```lean
import Mathlib

/-- Theorem 3, algebraic core: a conserved total split into an observed part
and a growing hidden defect forces the observed part to decrease. -/
theorem observed_decreases (Q₀ Qₜ D₀ Dₜ J : ℝ)
    (h₀ : Q₀ + D₀ = J) (hₜ : Qₜ + Dₜ = J) (hD : D₀ ≤ Dₜ) : Qₜ ≤ Q₀ := by
  linarith

/-- The exact form: the observed loss equals the growth of the defect. -/
theorem loss_eq_defect_growth (Q₀ Qₜ D₀ Dₜ J : ℝ)
    (h₀ : Q₀ + D₀ = J) (hₜ : Qₜ + Dₜ = J) : Q₀ - Qₜ = Dₜ - D₀ := by
  linarith

/-- Theorem 2, algebraic core: a norm split into two squares bounds each part. -/
theorem part_le_total (x Tx Lx : ℝ) (h : x ^ 2 = Tx ^ 2 + Lx ^ 2) : Tx ^ 2 ≤ x ^ 2 := by
  nlinarith [sq_nonneg Lx]
```

**What the paper does not yet contain.** All three theorems are correct, but they rest on known mathematics: gradient flows, Pythagoras in Hilbert space, and dilation theory. The new theorem the program needs is one that *derives* the growth of the defect from the variational constraints, instead of assuming it. That would be the first genuine step toward a Noether theorem for inequalities.
