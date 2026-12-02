# Root Collisions

*Algebra — Root Collisions*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is preserved when two bodies collide?

**ChatGPT:**

For two bodies treated as one system, the change in total momentum equals the external impulse. If that impulse is zero, $m_1v_1+m_2v_2$ is the same before and after contact. Kinetic energy is a separate question. Two equal masses approaching with velocities $+v$ and $-v$ may rebound with unchanged speeds, or stick and stop. Both outcomes conserve momentum; only the first conserves kinetic energy.

## Prompt 2

**Zvi:** I am interested in what happens when two roots of a polynomial collide.
Specifically, do polynomial roots obey the law of conservation of momentum? First, let's look at an example. We choose the polynomial

$$

    p(z)=z^2+z.

$$
 
 We now move the roots of the polynomial according to the dynamics

$$

    p(z,t)=z^2+z+t

$$

We assume that the roots have the same mass. We calculate the roots of $p(z,t)$ according to the quadratic formula, and we get

$$

\begin{aligned}
a_1&=\frac{-1+\sqrt{1-4t}}{2},\\
a_2&=\frac{-1-\sqrt{1-4t}}{2}.
\end{aligned}

$$

Please note the following facts:
For $t = 1/4$, the two roots collide.
The sum of the roots is always $-1$. In this case, do polynomial roots obey the law of conservation of momentum?

**ChatGPT:**

Your example has an exact invariant. Complete the square: $(z+\tfrac12)^2=\tfrac14-t$. The midpoint of the two roots is always $-\tfrac12$. Away from $t=\tfrac14$, differentiating the identity $a_1+a_2=-1$ gives $\dot a_1+\dot a_2=0$. Thus, if the roots are assigned equal mass and $t$ is the clock, the total formal momentum vanishes on both sides. At the collision each speed diverges like $1/(2\sqrt{|t-1/4|})$, so the velocities themselves are undefined there. Vieta's formula explains exactly what is preserved: for a general monic quadratic $z^2+b(t)z+c(t)$, the sum of the velocities is $-b'(t)$. Moving the coefficient $b$ can change it.

![Two real roots approach minus one half and leave as a conjugate pair.](figures/root-collision.svg)

*The arrows show increasing parameter time. Equal distances along a ray do not represent equal time intervals.*

## Prompt 3

**Zvi:** What kind of collision happens to the roots? Is it elastic, plastic, or something new?

**ChatGPT:**

In the complex plane this is a double-root branch point. The two real roots approach along a horizontal line and the conjugate pair then separates along a vertical line. Mechanical restitution would require finite incoming and outgoing velocities and an impact law. Here the square-root dependence on the parameter supplies the geometry directly. Even the label of a particular outgoing root depends on how one continues the incoming branch.

## Prompt 4

**Zvi:** What do you think about the name orthogonal collision, since the projections of the roots before and after the collision are orthogonal?

**ChatGPT:**

“Orthogonal collision” works as a defined descriptive term for this diagram. More precisely, the incoming and outgoing *sets of root positions* lie on perpendicular lines. The individual velocity vectors at contact are undefined. The phenomenon is stable under translations and rotations of the complex coordinate. A general real-linear distortion of the diagram, however, need not preserve the right angle.

## Prompt 5

**Zvi:** Can you give more examples of orthogonal collisions in physics, astrophysics, biology, or finance?

**ChatGPT:**

A damped oscillator gives a concrete physical example with the same mathematics. The decay exponents solve $r^2+2\gamma r+\omega_0^2=0$. As $\omega_0^2$ increases across $\gamma^2$ at fixed $\gamma$, two real exponents meet at $-\gamma$ and split vertically. These are exponents, not colliding masses. A population or financial model with the same real two-by-two linearization can show the same transition in its inferred modes; an actual example would require fitting that model and observing its parameters cross the discriminant.

## Prompt 6

**Zvi:** Can you explain in a few words the difference between elastic, plastic, and orthogonal collision?

**ChatGPT:**

Elastic impact preserves total kinetic energy in addition to momentum. Perfectly plastic impact leaves the bodies moving together and dissipates relative kinetic energy. Your orthogonal collision describes the directions traced by root positions before and after coalescence. Energy loss and a right angle are different measurable properties.

## Prompt 7

**Zvi:** So, collision has some geometrical aspects. Do there exist other kinds of collision?

**ChatGPT:**

Yes. In $z^2-t^2=0$, branches $z=t$ and $z=-t$ meet and pass through each other on the real axis. In $z^2-t^4=0$, the branches $z=\pm t^2$ touch at zero with zero speed and separate again. Both have a double root at $t=0$. Their time parametrizations distinguish a crossing from tangential contact.

## Prompt 8

**Zvi:** What about stochastic collision?

**ChatGPT:**

One can randomize the control parameter. For instance, let $T_s$ be a continuous stochastic process and solve $z^2+z+T_s=0$ at observation time $s$. Collision occurs at a hitting time of $1/4$. The midpoint is fixed for every realization. If $T_s$ is Brownian, its paths lack ordinary velocities, so a classical momentum defined by differentiation is unavailable even before a collision.

## Prompt 9

**Zvi:** What happens when you have more than two bodies, for example, three?

**ChatGPT:**

For $z^3=t$, three roots meet at zero. At positive real $t$ they lie at angles $0,120,240$ degrees; at negative $t$ their three rays are rotated by $60$ degrees. Their sum is zero. Thus the right angle in the quadratic example is the two-branch instance of a rotation by $\pi/k$ for $z^k=t$.

## Prompt 10

**Zvi:** What happens when one-dimensional objects collide, for example, consider polynomials with two variables and the roots of the polynomial are two circles that collide?

**ChatGPT:**

Take two unit circles centered at $(\pm d/2,0)$. Their real algebraic union is the zero set of the product of their two defining quadratics. For $d>2$ the circles are disjoint, at $d=2$ they touch at the origin, and for $0<d<2$ they intersect at $(0,\pm\sqrt{1-d^2/4})$. Thus the *intersection points* undergo a square-root transition while the two curves continue to exist.

## Prompt 11

**Zvi:** Can you give a specific example of all the different collisions you mentioned? All the examples should be one-dimensional collisions, meaning that momentum is conserved even after the collision.

**ChatGPT:**

For one-dimensional mechanical examples use two unit masses with initial velocities $(1,-1)$. Elastic rebound gives $(-1,1)$; sticking gives $(0,0)$; a random restitution coefficient $e\in[0,1]$ gives $(-e,e)$. Each outcome has zero total momentum and final kinetic energy $e^2$ in units where the initial energy is one. A genuine right-angle change requires at least two real coordinates. The complex-root picture has two even though the polynomial has one complex variable.

## Prompt 12

**Zvi:** Suppose that our variables are complex numbers $x,y\in \mathbb{C}$. The surface

$$

    P(x,y)=t

$$

can be understood as a physics of two spatial dimensions and one time dimension. I would like to understand the conservation law in such physics.

**ChatGPT:**

At a regular value and fixed real $t$, one holomorphic equation in two complex variables gives two real constraints on four real coordinates, hence a real surface. Varying $t$ gives a three-real-dimensional family there. A path through it must satisfy $P_x\dot x+P_y\dot y=1$, but that one equation generally leaves many possible velocities. To obtain a conservation law choose dynamics, such as a Lagrangian, and identify a symmetry of those dynamics.

## Prompt 13

**Zvi:** Let's call such physics “polynomial physics”. Which polynomials have rotational symmetry
and an analog of angular momentum?

**ChatGPT:**

For a real plane with coordinates $(u,v)$, a polynomial invariant under all ordinary rotations is a polynomial in $u^2+v^2$. In the mechanical model $L=m(\dot u^2+\dot v^2)/2-V(u^2+v^2)$ the conserved quantity is $m(u\dot v-v\dot u)$. If your coordinates $x,y$ are complex, specify the group action first: separate rotations of their phases form a different symmetry group.

## Prompt 14

**Zvi:** I'd like to understand which polynomial physics respects general relativity.

**ChatGPT:**

General relativity needs a Lorentzian metric, a spacetime manifold and field equations relating curvature to stress-energy. A polynomial constraint can define an embedded manifold or a potential for a matter field. It does not uniquely supply those further structures. To test a concrete proposal, give the metric and stress-energy and check Einstein's equation, then specify which metric geodesics represent freely falling test bodies.

## Prompt 15

**Zvi:** I'd like to understand the conservation law and geodesic of the polynomial physics where the polynomial is

$$

    |x|^4+|y|^4+\lambda |x|^2 |y|^2

$$

**ChatGPT:**

Let $F=|x|^4+|y|^4+\lambda|x|^2|y|^2$. On a regular fixed level take the metric induced from Euclidean $\mathbb C^2$. A constant-speed geodesic $q$ has normal acceleration. Differentiating $F(q)=t$ twice gives $\ddot q=-[\dot q^\top(\mathrm{Hess}\,F)\dot q/\|\nabla F\|^2]\nabla F$. The separate phase symmetries conserve $\operatorname{Im}(\bar x\dot x)$ and $\operatorname{Im}(\bar y\dot y)$ for unit mass. A starting point and tangent velocity are still needed. For $\lambda=2$ the level is a round three-sphere and its geodesics are great circles.

## Prompt 16

**Zvi:** Is the set

$$

S=\{(x,y)\in \mathbb{C}^2: |x|^4+|y|^4+\lambda |x|^2 |y|^2=t \}
$$

a Riemannian manifold?

**ChatGPT:**

For real $\lambda$ and $t\ne0$, every nonempty level is regular: Euler's identity for a homogeneous quartic gives $q\cdot\nabla F(q)=4t$. The level is therefore a smooth real three-manifold with its induced positive definite metric. If $\lambda>-2$ the quartic is positive away from zero, so positive levels are compact. At $t=0$ the regular-value argument fails; for $\lambda>-2$ the set reduces to the origin, not a three-dimensional hypersurface.

## Prompt 17

**Zvi:** Is there an analogous principle for momentum, similar to the principle of least action?

**ChatGPT:**

At fixed energy a conservative particle admits Maupertuis' principle: the physical path is stationary for the abbreviated action $\int p\cdot dq$ among appropriate fixed-energy paths with fixed spatial endpoints. The integrand contains momentum, but it is the integral that is stationary. Conservation of a component of momentum follows instead from invariance under translations in the corresponding coordinate.

## Prompt 18

**Zvi:** Summarize the dialogue as a humorous cartoon drawing exaggerating the personalities of me and the AI.

**ChatGPT:**

Here is the cartoon in three panels. Zvi points to two approaching dots: “They share a midpoint. Have I discovered a law of motion?” ChatGPT brings out a giant momentum ledger: “Total: zero. Individual speeds: no entry at contact.” The dots leave vertically. Zvi turns the ledger sideways: “Then the discovery was the angle!” The trajectory figure gives the exact mathematical picture behind the joke.

## Prompt 19

**Zvi:** Can you provide a formal proof of this claim using Lean 4?

**ChatGPT:**

I will formalize the collision identity actually used above. In the complex numbers, completing the square shows that any root at $t=1/4$ equals $-1/2$. The following Mathlib proof uses only field arithmetic and absence of zero divisors. It is supplied as source and has not been compiled here. 
~~~lean
import Mathlib
example (z : ℂ) (h : z^2 + z + 1/4 = 0) : z = -1/2 := by
  have hs : (z + 1/2)^2 = 0 := by linear_combination h
  have hm : (z + 1/2) * (z + 1/2) = 0 := by simpa [pow_two] using hs
  rcases mul_eq_zero.mp hm with hz | hz <;> linear_combination hz
~~~

## Prompt 20

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

Initially the universe $\mathcal U$ consists of mechanical collisions and polynomial roots, and the discourse $\mathcal D$ links them by analogy. Your introduction of $t$ creates an observable trajectory. The learner's reconstruction changes when a fixed sum of positions becomes distinguishable from conservation of velocity at a singular time. The strongest transition occurs when the new term “orthogonal collision” is paired with a testable geometric definition.

## Prompt 21

**Zvi:** What are the weaknesses of the conversation?

**ChatGPT:**

Three ambiguities drove most of the disagreement: position versus momentum, a real parameter versus physical time, and an algebraic constraint versus dynamics. A useful control is $z^2+tz+1$: the root sum is now $-t$, so the stationary-center claim fails. Choosing $b(t)=t^2$ makes even the total formal momentum vary. These controls identify which coefficient assumption made your first observation work.

## Prompt 22

**Zvi:** Can you provide me with a list of relevant academic sources and references in BibTeX format?

**ChatGPT:**

For the distinction between branch geometry, singular level sets and mechanical conservation, two standard book references are below. Neither uses “orthogonal collision” as the name of your observation. 
~~~bibtex
@book{milnor1968singular, author={John Milnor}, title={Singular Points of Complex Hypersurfaces}, publisher={Princeton University Press}, year={1968}}
@book{arnold1989classical, author={V. I. Arnold}, title={Mathematical Methods of Classical Mechanics}, edition={2}, publisher={Springer}, year={1989}}
~~~

[Dialogue index](README.md)
