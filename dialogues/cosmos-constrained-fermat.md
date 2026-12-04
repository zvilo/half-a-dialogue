# Fermat's Principle with Constraints

*Physics and Cosmology — Fermat's Principle with Constraints*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** When does Fermat's principle fail, and why?

**Claude:**

The key is to distinguish a **global minimum** of the travel time from a **stationary** travel time.

**What Fermat's principle really says.** In geometric optics, a light ray makes the travel time stationary, $`\delta T=0`$: small changes of the path do not change $`T`$ to first order. Usually the stationary path is a minimum, but it does not have to be.

**Where "least time" fails.**
1. **Concave mirrors.** For reflection inside a mirror more curved than the ellipse with the same foci, the reflected ray is a *maximum* of the travel time among nearby paths.
2. **Gravitational lenses.** A lens can produce several images of one source. Each image is a stationary point of the travel time over the sky. Blandford and Narayan classified them: minima, saddle points, and maxima. In the standard textbook treatment of Schneider, Ehlers, and Falco, the first image to arrive is a minimum and the others are not.
3. **Beyond a conjugate point.** A ray that has passed a focal (conjugate) point is no longer a local minimum of the travel time, even though it still satisfies the equations of motion. This goes back to Jacobi.
4. **Wave optics.** Rays are an approximation. When the wavelength is comparable to the scale of the lens, diffraction matters, and the notion of a single path breaks down.

So Fermat's principle does not fail as a statement of stationarity; it fails as a statement of *least* time.


## Prompt 2

**Zvi:** If Fermat's principle fails, does Noether's theorem fail too? After all, the Euler–Lagrange equations come from a variational principle.

**Claude:**

No. Noether's theorem needs two things: a continuous symmetry of the action, and a trajectory that satisfies the Euler–Lagrange equations, that is, a *stationary* point of the action. It never needs a minimum. A light ray that is a saddle point of the travel time still conserves every Noether charge.

**What happens off the equations of motion.** Suppose $`q\mapsto q+\epsilon\xi`$ leaves the Lagrangian invariant, and let $`Q=\sum_ip_i\xi_i`$ with $`p_i=\partial L/\partial\dot q_i`$. Define the Euler–Lagrange residual
```math
R_i=\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}-\frac{\partial L}{\partial q_i}.
```
Invariance gives $`\sum_i\left(\frac{\partial L}{\partial q_i}\xi_i+p_i\dot\xi_i\right)=0`$, and therefore
```math
\frac{dQ}{dt}=\sum_iR_i\,\xi_i .
```
The charge is conserved exactly when the residual vanishes along the symmetry direction. The failure of the *minimum* does not appear in this formula at all.


## Prompt 3

**Zvi:** Is the universe a closed system? And if it is, must its energy be conserved?

**Claude:**

We have no evidence of anything outside the universe, so in that sense it is closed. But that does not imply a global conservation of energy.

**Energy conservation needs a symmetry, not a wall.** By Noether's theorem, conservation of energy comes from symmetry under translations in time. An expanding universe, described by the Friedmann–Lemaître–Robertson–Walker metric, generally has no such symmetry: the universe at one time is not the same as at another. So there is, in general, no conserved total energy. Photons are the simplest example: as the universe expands they are redshifted and lose energy, and nothing absorbs it.

**What survives is local conservation.** Einstein's equations imply
```math
\nabla_\mu T^{\mu\nu}=0 ,
```
which says that energy and momentum are conserved in every small region. Turning this local law into a global one requires a time-translation symmetry, which the expanding universe lacks. This is the theme of the discussion "Energy Conservation in a Dark World" in this chapter.


## Prompt 4

**Zvi:** Can light from the same source reach us from two directions, with a large difference in time?

**Claude:**

Yes, through gravitational lensing.

**The Fermat potential.** For a thin lens, the arrival time of light from a source at angular position $`\boldsymbol\beta`$ that reaches us from direction $`\boldsymbol\theta`$ is
```math
T(\boldsymbol\theta)=\frac{(1+z_L)D_LD_S}{c\,D_{LS}}\left[\tfrac12|\boldsymbol\theta-\boldsymbol\beta|^2-\psi(\boldsymbol\theta)\right],
```
where the first term is the geometric delay, $`\psi`$ is the lensing potential (the gravitational delay), $`z_L`$ is the redshift of the lens, and the $`D`$'s are distances. The images are the stationary points of $`T`$, and the time delay between two images is the difference of $`T`$ between them.

**Examples.**
- **Q0957+561**, the first lensed quasar, discovered in 1979: its two images flicker in the same way about 417 days apart, as measured by Kundić and his colleagues in 1997.
- **SN Refsdal**: a supernova seen in 2014 as four images around a galaxy in the cluster MACS J1149. Models predicted that a fifth image would appear about a year later elsewhere in the cluster, and Kelly and his colleagues observed it at the end of 2015. Refsdal had suggested in 1964 that such delays could measure the Hubble constant.
- **SN Requiem**: a supernova seen in 2016 as three images. Rodney and his colleagues predicted that a fourth image will appear about two decades later.


## Prompt 5

**Zvi:** Even if it is the same object, for example the Sun, the photons are emitted from different points and in all directions. Does this explain the differences in time?

**Claude:**

Not in a meaningful way. In flat space, if a source of radius $`R`$ emits all its photons at the same moment, the earliest photons from different points of its surface reach a distant observer at times that differ by at most $`2R/c`$, the time light needs to cross the source. For the Sun this is
```math
\frac{2R_\odot}{c}\approx4.64\ \text{seconds},
```
far less than the days or years of lensing delays.

To make the question precise, define the **temporal diameter** of a source $`M`$ as the largest difference between the earliest arrival times $`T_{\min}(P)`$ from its points,
```math
D_T(M)=\sup_{P,Q\in M}|T_{\min}(P)-T_{\min}(Q)| ,
```
and the **amplification factor** $`A_T=c\,D_T/(2R)`$, which compares it with the flat-space value. The next question is whether a lens can make $`A_T`$ large.


## Prompt 6

**Zvi:** Can you do this calculation for a gravitational lens?

**Claude:**

Yes. For a point-mass lens, measure angles in units of the Einstein radius
```math
\theta_E=\sqrt{\frac{4GM_L}{c^2}\,\frac{D_{LS}}{D_LD_S}} ,
```
with $`x`$ the image position and $`y`$ the source position. The arrival time becomes
```math
T=T_0\left[\tfrac12(x-y)^2-\ln|x|\right],\qquad T_0=\frac{4GM_L(1+z_L)}{c^3},
```
and the images are at $`x_\pm=\frac12\left(y\pm\sqrt{y^2+4}\right)`$.

**How the source size enters.** At an image, $`\partial T/\partial y=-T_0(x-y)=-T_0/x`$, so for the first image ($`x_+\ge1`$), $`|dT_{\min}/dy|\le T_0`$. A source of radius $`R`$ spans $`\Delta y=2R/(D_S\theta_E)`$, so its temporal diameter through the lens is at most $`T_0\,\Delta y`$.

**An example.** Take a lens of $`10^{12}`$ solar masses halfway to a source $`1`$ Gpc away (ignoring redshift factors). I computed:
- the Einstein radius is $`2.85`$ arcseconds;
- $`T_0\approx2.0\times10^7`$ s, about 228 days, and for a source at $`y=1`$ the delay between the two images is $`2.08\,T_0`$, about 475 days;
- for a source the size of the Sun, $`\Delta y\approx3.3\times10^{-12}`$, and the spread of earliest arrival times is at most about **64 microseconds**.

So the lens separates the two images by more than a year, but it smears a Sun-sized source by only microseconds.

**A general bound.** In a static spacetime $`ds^2=-N^2c^2dt^2+h_{ij}dx^idx^j`$, light rays follow the geodesics of the *optical metric* $`g_{\text{opt}}=h/N^2`$, and the triangle inequality gives
```math
D_T(M)\le\frac{\mathrm{diam}_{\text{opt}}(M)}{c} .
```
A distant lens in a weak field cannot make the temporal diameter of a small source arbitrarily large. Near an event horizon, where the lapse $`N`$ goes to zero, the optical diameter can grow. This is a theoretical estimate; no observational data were analyzed.


## Prompt 7

**Zvi:** The point is that the angle of the photons can be really significant, so the photons cannot find the shortest path! In other words, we need to formulate Fermat's principle with constraints.

**Claude:**

Yes, that is a real point. Once a photon is emitted, it cannot choose its initial direction again. So instead of minimizing over all paths from $`P`$ to $`Q`$, we should minimize over the paths that start in a given direction $`v`$:
```math
\gamma^*_v=\arg\min T[\gamma],\qquad \gamma(0)=P,\quad \gamma(1)=Q,\quad \frac{\dot\gamma(0)}{|\dot\gamma(0)|}=v .
```
The natural state space is then the unit tangent bundle $`SM`$, the set of positions together with directions: in three-dimensional space, three dimensions of position and two of direction.

**The lens example.** For a point lens in a one-dimensional cut, the two regions $`x>0`$ and $`x<0`$ each contain a separate minimum of $`T(x,y)=T_0\left[\frac12(x-y)^2-\ln|x|\right]`$, so each image is a minimum *within its own class* of directions. In the full two-dimensional model, the second image is a saddle point.

**Lagrange multipliers.** Constraints $`C_i[\gamma]=0`$ enter through $`F[\gamma,\lambda]=T[\gamma]+\sum_i\lambda_iC_i[\gamma]`$, with $`\delta T+\sum_i\lambda_i\delta C_i=0`$.

**Two caveats.**
1. Fixing both the position and the exact direction determines a unique geodesic, by the geodesic equation, so the minimization becomes trivial. A more interesting class is a cone of directions, $`C_\alpha(v)=\{u\in S^2:u\cdot v\ge\cos\alpha\}`$.
2. A constraint can reduce a symmetry, for example from $`SO(3)`$ to $`SO(2)`$, but initial conditions alone do not destroy conservation laws.

A research conjecture follows: *every physical light path is a minimum within a natural class of angle-constrained paths.* Perlick's review describes the rigorous spacetime version of Fermat's principle, in which light rays are stationary points of the arrival time among lightlike curves.


## Prompt 8

**Zvi:** Can you try to prove this claim?

**Claude:**

The first attempt gives a negative result, and it is instructive.

**An impossibility theorem.** On a smooth, connected Riemannian manifold of dimension at least two, fixing the initial direction alone does not change the infimum of the length:
```math
\inf_{\gamma\in\Gamma_v}L[\gamma]=d_g(P,Q) .
```
*Proof.* For every $`\epsilon>0`$, take a path whose length is within $`\epsilon/2`$ of the distance, modify it in a tiny neighborhood of $`P`$ so that it starts in direction $`v`$, and smooth the joint; the modification can be made to add less than $`\epsilon/2`$. The opposite inequality holds by the definition of distance. $`\square`$

On a sphere of radius $`R`$, two points at angle $`\theta`$ are joined by two great-circle arcs of lengths $`R\theta`$ and $`R(2\pi-\theta)`$, starting in opposite directions. A path can start in the direction of the long arc, turn around within a tiny region, and follow the short arc.

**Bounding the curvature.** So we add a constraint on bending, $`|\nabla_{\dot\gamma}\dot\gamma|\le K`$ with $`|\dot\gamma|=1`$. In the plane, turning by an angle $`\alpha`$ then costs a length of at least $`|\alpha|/K`$ and a time of at least $`|\alpha|/(cK)`$. Shortest paths of this kind are Dubins curves, studied by Dubins in 1957. But this is a kinematic model, not gravity. Light rays are geodesics of the optical metric, with curvature $`K=0`$, and with $`K=0`$ the constraint leaves only the geodesic itself, so the minimization is a tautology.

**A softer version.** Instead of a hard constraint, add a penalty:
```math
S_\lambda[\gamma]=\int ds+\lambda\int\kappa_g^2\,ds ,
```
where $`\lambda`$ has units of length squared. The question becomes: for a given geodesic, is there a finite $`\lambda`$ that makes it a local minimum?


## Prompt 9

**Zvi:** Let's try: can you prove that a large enough penalty on bending makes every light ray a local minimum?

**Claude:**

Yes. Here is the statement and the proof outline.

**Claim.** For every finite geodesic with fixed endpoints and a fixed emission direction, there is a finite $`\lambda_c`$ such that for every $`\lambda>\lambda_c`$ the geodesic is a strict local minimum of $`S_\lambda`$, up to reparametrization, in a suitable topology.

**The second variation.** Let $`V`$ be a normal variation field along the geodesic $`\gamma_0`$, with $`V(0)=V(L)=0`$ (fixed endpoints) and $`D_sV(0)=0`$ (fixed direction). With the Jacobi operator $`JV=D_s^2V+R(V,\dot\gamma_0)\dot\gamma_0`$, the second variation of the length is the index form $`I(V,V)=-\langle JV,V\rangle`$. Because the geodesic curvature vanishes along a geodesic, the second variation of the curvature term is $`2\|JV\|^2`$, so
```math
\delta^2S_\lambda(V,V)=-\langle JV,V\rangle+2\lambda\|JV\|^2 .
```

**Positivity.** If $`JV=0`$, the zero initial conditions and uniqueness for the Jacobi equation give $`V=0`$. For a linear equation on a finite interval, this upgrades to an estimate $`\|V\|\le C\|JV\|`$, and by Cauchy–Schwarz,
```math
\delta^2S_\lambda\ge(2\lambda-C)\|JV\|^2 ,
```
so $`\lambda>C/2`$ suffices.

**On a sphere.** There $`JV=V''+V/R^2`$, and Duhamel's formula $`V(s)=R\int_0^s\sin\frac{s-u}{R}\,JV(u)\,du`$ gives $`C=RL/\sqrt2`$, so $`\lambda>RL/(2\sqrt2)`$ suffices. For the test field $`V(s)=\sin^2(\pi s/L)`$,
```math
\delta^2S=\frac{\pi^2}{2L}-\frac{3L}{8R^2}+2\lambda\left[\frac{2\pi^4}{L^3}-\frac{\pi^2}{LR^2}+\frac{3L}{8R^4}\right].
```
I checked this formula against numerical integration: for $`L=2R`$, $`\lambda=0.1R^2`$, both give $`5.750895/R`$.

**Noether for the new action.** The curvature term makes the Lagrangian depend on $`\ddot q`$. The Euler–Lagrange equation becomes $`\frac{\partial\mathcal L}{\partial q}-\frac{d}{dt}\frac{\partial\mathcal L}{\partial\dot q}+\frac{d^2}{dt^2}\frac{\partial\mathcal L}{\partial\ddot q}=0`$, and a symmetry with generator $`\xi`$ gives the conserved charge
```math
Q=\left(\frac{\partial\mathcal L}{\partial\dot q}-\frac{d}{dt}\frac{\partial\mathcal L}{\partial\ddot q}\right)\cdot\xi+\frac{\partial\mathcal L}{\partial\ddot q}\cdot\dot\xi .
```
So Noether's theorem survives the change of action. Two things remain open at this stage: the passage from positive second variation to a strict local minimum (which needs a stronger estimate), and the sharp value $`\lambda_c=\max\left\{0,\frac12\sup_{V\ne0}\langle JV,V\rangle/\|JV\|^2\right\}`$.


## Prompt 10

**Zvi:** Can you try to formalize the proof in Lean 4?

**Claude:**

Yes, the algebraic core can be formalized now; the geometry cannot yet. Two remarks first.

1. **A parsing problem.** In Lean 4, `λ` is a reserved keyword (it introduces anonymous functions), so a variable cannot be called `λ`. Below it is called `lam`.
2. **Not compiled.** Lean is not installed in this environment, so I could not compile the code. It is a formalization attempt.

```lean
import Mathlib

noncomputable section
open Real

/-- The algebraic heart of the positivity argument. -/
theorem fermat_second_variation_positive
    (a b C lam : ℝ) (hb : 0 < b)
    (hbound : a ≤ C * b) (hlam : C / 2 < lam) :
    0 < -a + 2 * lam * b := by
  have hpos : 0 < 2 * lam - C := by linarith
  have hmul := mul_pos hpos hb
  nlinarith

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- The second variation, with the Jacobi operator `J`. -/
def secondVariation (J : H → H) (lam : ℝ) (V : H) : ℝ :=
  -inner ℝ (J V) V + 2 * lam * ‖J V‖ ^ 2

/-- If ‖V‖ ≤ C ‖J V‖ for all V, and lam > C/2, the second variation is positive. -/
theorem generalized_fermat_stability
    (J : H → H) (C lam : ℝ)
    (hEstimate : ∀ V : H, ‖V‖ ≤ C * ‖J V‖)
    (hlam : C / 2 < lam) (V : H) (hV : V ≠ 0) :
    0 < secondVariation J lam V := by
  have hJV : J V ≠ 0 := by
    intro hz
    have h := hEstimate V
    rw [hz, norm_zero, mul_zero] at h
    exact hV (norm_eq_zero.mp (le_antisymm h (norm_nonneg V)))
  have hn : 0 < ‖J V‖ := norm_pos_iff.mpr hJV
  have hbound : inner ℝ (J V) V ≤ C * ‖J V‖ ^ 2 := by
    calc inner ℝ (J V) V ≤ ‖J V‖ * ‖V‖ := real_inner_le_norm _ _
      _ ≤ ‖J V‖ * (C * ‖J V‖) := mul_le_mul_of_nonneg_left (hEstimate V) (norm_nonneg _)
      _ = C * ‖J V‖ ^ 2 := by ring
  have hpositive : 0 < (2 * lam - C) * ‖J V‖ ^ 2 :=
    mul_pos (by linarith) (pow_pos hn 2)
  unfold secondVariation
  nlinarith

end
```

**What is still an assumption.** The estimate `hEstimate`, $`\|V\|\le C\|JV\|`$, is assumed here. Proving it requires the theory of linear differential equations on an interval; the natural first case is the sphere, with the boundary conditions $`V(0)=V'(0)=V(L)=0`$.


## Prompt 11

**Zvi:** Can you prove everything in Lean 4?

**Claude:**

Not yet, and it is important to say so honestly. A complete formalization would have to define the Jacobi operator, prove uniqueness for the Jacobi equation, prove the estimate and coercivity, derive both second variations, and pass from coercivity to a strict local minimum, without hiding any essential step behind an assumption, a `sorry`, or a new axiom.

**Separate the two spaces.** The variations live in a space $`X`$ (for example $`H^2`$), and the Jacobi operator maps them to a space $`Y`$ (for example $`L^2`$). The coercivity lemma can be stated in this generality:

```lean
import Mathlib

/-- Coercivity of the second variation (variable `lam` instead of the reserved `λ`). -/
theorem fermat_coercive {X Y : Type*} [NormedAddCommGroup X] [NormedAddCommGroup Y]
    (J : X → Y) (I : X → ℝ) (C lam : ℝ)
    (hC : 0 < C) (hlam : C / 2 < lam)
    (hJ : ∀ v, ‖v‖ ≤ C * ‖J v‖)
    (hI : ∀ v, -C * ‖J v‖ ^ 2 ≤ I v) (v : X) :
    (2 * lam - C) * (‖v‖ / C) ^ 2 ≤ I v + 2 * lam * ‖J v‖ ^ 2 := by
  have hc : 0 ≤ 2 * lam - C := by linarith
  have hd : ‖v‖ / C ≤ ‖J v‖ := (div_le_iff₀ hC).2 (by simpa [mul_comm] using hJ v)
  have hp : 0 ≤ ‖v‖ / C := div_nonneg (norm_nonneg v) hC.le
  have hs : (‖v‖ / C) ^ 2 ≤ ‖J v‖ ^ 2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hd) (add_nonneg (norm_nonneg (J v)) hp)]
  calc (2 * lam - C) * (‖v‖ / C) ^ 2 ≤ (2 * lam - C) * ‖J v‖ ^ 2 :=
        mul_le_mul_of_nonneg_left hs hc
    _ ≤ I v + 2 * lam * ‖J v‖ ^ 2 := by linarith [hI v]

/-- From a Taylor expansion with a small remainder to a strict minimum. -/
theorem strict_minimum_from_taylor (S S₀ B r n a : ℝ) (ha : 0 < a) (hn : 0 < n)
    (hB : a * n ^ 2 ≤ B) (hr : |r| ≤ a / 4 * n ^ 2)
    (hTaylor : S - S₀ = B / 2 + r) : S₀ < S := by
  have hr_lower : -(a / 4 * n ^ 2) ≤ r := (abs_le.mp hr).1
  have hpos : 0 < a * n ^ 2 := mul_pos ha (pow_pos hn 2)
  linarith
```

**What is not formalized.** The Levi-Civita connection and Riemann curvature along a curve, families of curves and differentiation under the integral, Sobolev spaces, estimates for differential equations, and the space of curves modulo reparametrization. Much of this is not yet in Mathlib. A realistic plan is a Lean project, say `ConstrainedFermat`, that starts with the unit sphere, where the Jacobi operator is simply $`V''+V`$ and everything can be written explicitly. Again, none of this code has been compiled here.


## Prompt 12

**Zvi:** Can you close the remaining gaps in the proof?

**Claude:**

The proof had four gaps: (a) the derivation of the second variation; (b) the estimate $`\|V\|\le C\|JV\|`$, which was assumed; (c) the passage from a positive second variation to a strict local minimum, which needs coercivity in $`H^2`$ and regularity of the functional; and (d) reparametrization. Here is how each one closes, and a sharper result: $`\lambda_c`$ is the exact threshold, and it is positive precisely when the geodesic has passed a conjugate point.

**Setting.** $`(M,g)`$ is a smooth Riemannian manifold of dimension $`n\ge2`$ (the optical metric), and $`\gamma_0:[0,L]\to M`$ a unit-speed geodesic from $`P`$ to $`Q`$ with $`\dot\gamma_0(0)=v`$. With a parallel orthonormal frame of the normal bundle, a normal field becomes a function $`V:[0,L]\to\mathbb{R}^{n-1}`$, and $`JV=V''+\mathcal{R}V`$ with $`\mathcal{R}(s)_{ij}=\langle R(E_j,\dot\gamma_0)\dot\gamma_0,E_i\rangle`$ and $`\rho=\max_s\|\mathcal{R}(s)\|`$. The variations form
```math
X=\{V\in H^2:\ V(0)=V'(0)=V(L)=0\},
```
and $`\Phi(V)(s)=\exp_{\gamma_0(s)}\big(\sum V_iE_i\big)`$, $`\mathcal{S}(V)=S_\lambda[\Phi(V)]`$. The condition $`V'(0)=0`$ fixes the emission direction.

**Lemma A (reparametrization).** Every admissible curve $`H^2`$-close to $`\gamma_0`$, up to parametrization, is a reparametrization of $`\Phi(V)`$ for a unique small $`V\in X`$. *Idea:* Fermi coordinates $`F(s,w)=\exp_{\gamma_0(s)}(\sum w_iE_i)`$ are a local diffeomorphism; write the curve as $`F(\sigma(t),w(t))`$ and set $`V=w\circ\sigma^{-1}`$; its initial direction is $`v`$ exactly when $`V'(0)=0`$.

**Lemma B (regularity).** $`\mathcal{S}`$ is smooth near $`0`$ in $`X`$, because in Fermi coordinates its integrand is a polynomial of degree at most two in $`V''`$ with smooth coefficients, and $`H^2`$ embeds continuously in $`C^1`$ in one dimension.

**Lemma C (variations).** $`D\mathcal{S}(0)=0`$ and $`D^2\mathcal{S}(0)(V,V)=-\langle JV,V\rangle+2\lambda\|JV\|^2`$. The key step is $`\partial_\varepsilon k=\nabla_\varepsilon\nabla_sT=\nabla_s\nabla_\varepsilon T+R(V,\dot\gamma_0)\dot\gamma_0=V''+\mathcal{R}V=JV`$, where $`k`$ is the curvature vector.

**Lemma D (the estimate, previously assumed).** For $`V\in H^2`$ with $`V(0)=V'(0)=0`$,
```math
\|V\|\le C\|JV\|,\qquad C=\frac{L\sinh(\sqrt\rho\,L)}{\sqrt{2\rho}}\quad\Big(C=\tfrac{L^2}{\sqrt2}\text{ if }\rho=0\Big),
```
and $`\|V\|_{H^2}\le C_2\|JV\|`$ with $`C_2=\sqrt{C^2+(1+L^2/2)(1+\rho C)^2}`$. *Proof:* $`V`$ solves $`V''=f-\mathcal{R}V`$ with zero initial data, where $`f=JV`$; a Volterra iteration bounds $`|V(s)|`$ by $`\int_0^s\frac{\sinh(\sqrt\rho(s-u))}{\sqrt\rho}|f(u)|\,du`$, and Cauchy–Schwarz finishes. On a sphere, $`C=\min\left(RL/\sqrt2,\ L^2/(2\sqrt3)\right)`$. The decisive condition is $`V'(0)=0`$, the emission constraint: without it, a Jacobi field vanishing at both ends would make the estimate fail.

**The theorem.** Let $`\lambda_c=\frac12\max\left\{0,\sup_{V\in X\setminus0}\langle JV,V\rangle/\|JV\|^2\right\}\le C/2`$.
- (a) For every $`\lambda>\lambda_c`$, $`\gamma_0`$ is a strict local minimum of $`S_\lambda`$ modulo reparametrization: $`S_\lambda[\Phi(V)]-S_\lambda[\gamma_0]\ge\frac a4\|V\|_{H^2}^2`$ for small $`V`$, with $`a=2(\lambda-\lambda_c)/C_2^2`$.
- (b) For every $`\lambda< \lambda_c`$, $`\gamma_0`$ is not a local minimum. So $`\lambda_c`$ is sharp.

*Proof of (a):* $`D^2\mathcal{S}(0)(V,V)\ge2(\lambda-\lambda_c)\|JV\|^2\ge a\|V\|_{H^2}^2`$, and Taylor's formula with integral remainder plus continuity of $`D^2\mathcal{S}`$ gives the bound, exactly in the form of the Lean lemma `strict_minimum_from_taylor`. *Proof of (b):* a $`V`$ with negative second variation gives $`\mathcal{S}(\varepsilon V)< \mathcal{S}(0)`$.

**When is the penalty needed?** $`\lambda_c=0`$ if and only if there is no point on $`\gamma_0`$ conjugate to $`P`$ in the open interval $`(0,L)`$. *Proof:* $`-\langle JV,V\rangle`$ is the index form; $`X`$ contains the smooth functions with compact support in $`(0,L)`$, which are dense in $`H^1_0`$, so the index form is nonnegative on $`X`$ exactly when it is nonnegative on $`H^1_0`$, which by Morse's index theorem means no conjugate points. So the emission constraint alone changes nothing infinitesimally, the local version of the impossibility theorem, and the curvature term is needed exactly for geodesics that have passed a conjugate point, such as the saddle image of a gravitational lens, in the optical-metric approximation.

**A check on the sphere.** With $`f=JV`$, $`2\lambda_c`$ is the largest eigenvalue of the symmetric kernel $`\frac R2\sin\frac{|s-u|}{R}`$ on the functions orthogonal to $`\sin\frac{L-u}{R}`$ (the condition $`V(L)=0`$). I recomputed it with a Nyström discretization (800 and 1,600 points agree to four digits):

| $`L/R`$ | $`\lambda_c/R^2`$ | bound $`C/2`$ |
|---|---|---|
| $`\le3.12`$ | $`0`$ | — |
| 3.16 | 0.0002 | 1.12 |
| 3.5 | 0.062 | 1.24 |
| 4 | 0.287 | 1.41 |
| 5 | 0.616 | 1.77 |
| $`2\pi`$ | 0.667 | 2.22 |
| 10 | 0.906 | 3.54 |

The threshold is zero up to the antipodal point $`L=\pi R`$, the first conjugate point, and becomes positive right after it, as the proposition predicts; all values are far below the bound $`C/2`$.

**What is proved and what is not.** Proved, at the level of a mathematical paper: every finite geodesic with fixed endpoints and emission direction is a strict local minimum of $`S_\lambda`$ for every $`\lambda>\lambda_c`$, and $`\lambda_c`$ is sharp and finite. Not proved: a global minimum; physical equivalence with general relativity; and the Lorentzian version for null geodesics in spacetime. The treatment uses the Riemannian optical metric of a static spacetime. In Lean, the algebraic chain (estimate, positivity, coercivity, strict minimum) is written; Lemmas A–D and the conjugate-point proposition are not yet formalized, and the code has not been compiled.

![Plot of the threshold versus ray length: zero up to L = πR, then rising to about 0.9; a dashed bound rises above it; dotted lines mark π, 2π, 3π.](fig/cosmos-constrained-fermat-p12-1.svg)

*Figure 1. When is the bending penalty needed? The sharp threshold λ_c for a light ray of length L on a sphere of radius R (solid), computed with a Nyström discretization, and the proven bound C/2 (dashed). The threshold is zero until the ray reaches the antipodal point, its first conjugate point, and becomes positive right after it.*
