# Mathematical Pendulum

*Approximation — Mathematical Pendulum*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you define the harmonic oscillator?

**Claude:**

The **harmonic oscillator** is a system whose restoring force is proportional to the displacement:
```math
m\ddot x=-kx\qquad\Longleftrightarrow\qquad\ddot x+\omega^2x=0,\quad\omega=\sqrt{k/m}.
```
Example: a mass on an ideal spring (Hooke's law).

**Solution.** $`x(t)=A\cos(\omega t+\varphi)`$, with amplitude $`A`$ and phase $`\varphi`$ set by the initial conditions. The period $`T=2\pi/\omega`$ **does not depend on the amplitude** (isochronism).

**Energy.** $`E=\tfrac12m\dot x^2+\tfrac12kx^2`$ is conserved. In the phase plane $`(x,p=m\dot x)`$, trajectories are ellipses, and the area of the ellipse is $`2\pi E/\omega`$.

**Why it's everywhere.** Any system near a stable equilibrium behaves like a harmonic oscillator for small oscillations: expand the potential $`V(x)=V(x_0)+\frac12V''(x_0)(x-x_0)^2+\dots`$, and the quadratic term dominates. Molecular vibrations, electrical LC circuits, small pendulum swings, and the modes of a field all reduce to harmonic oscillators.

**Quantum version.** Energies are $`E_n=\hbar\omega(n+\frac12)`$, equally spaced, with a non-zero ground-state energy $`\frac12\hbar\omega`$.


## Prompt 2

**Zvi:** Can you explain the connection between your answer and Morse functions?

**Claude:**

The connection is the **Morse lemma**, which says that near a non-degenerate critical point, every smooth function looks like a quadratic form.

**Morse functions.** A smooth function $`V`$ is Morse if at each critical point ($`\nabla V=0`$) the Hessian is non-degenerate. The **Morse lemma**: near such a point, there are coordinates in which
```math
V=V(x_0)-y_1^2-\dots-y_\lambda^2+y_{\lambda+1}^2+\dots+y_n^2,
```
where $`\lambda`$ is the **index** (the number of negative eigenvalues of the Hessian).

**For mechanics:**
- **Index 0 (minimum):** the potential is locally a positive quadratic, $`V\approx\sum\frac12k_iy_i^2`$, so small motions are **harmonic oscillators**, one per normal mode.
- **Index $`>0`$ (saddle or maximum):** some directions are $`-y^2`$, giving "inverted oscillators" $`\ddot y=+\kappa y`$ with exponentially growing solutions: unstable equilibria.

**For the energy function.** The Hamiltonian $`H=\frac{p^2}{2m}+V(x)`$ is itself a function on phase space. At a minimum of $`V`$, $`H`$ has a Morse critical point of index 0, and its level sets near it are ellipses: the harmonic-oscillator orbits.

**Morse theory: topology changes at critical values.** As the energy $`E`$ increases, the level set $`\{H=E\}`$ changes topology only when $`E`$ passes a critical value. For the pendulum, the energy levels below the unstable equilibrium (inverted pendulum, index 1) are closed loops around the bottom; at the critical energy the level set becomes a figure-eight-like separatrix; above it, the orbits go around the circle (rotations). That's exactly the transition from oscillation to rotation.


## Prompt 3

**Zvi:** What is a mathematical pendulum? What is the difference between a mathematical pendulum and a harmonic oscillator?

**Claude:**

A **mathematical (simple) pendulum** is an idealization: a point mass $`m`$ on a massless, rigid rod of length $`l`$, swinging without friction in a uniform gravitational field. With $`\theta`$ the angle from the vertical:
```math
ml\ddot\theta=-mg\sin\theta\qquad\Longleftrightarrow\qquad\ddot\theta+\omega_0^2\sin\theta=0,\quad\omega_0=\sqrt{g/l}.
```
(A *physical* pendulum is a real rigid body; its equation has the same form with an effective length.)

**Differences from the harmonic oscillator**

| | harmonic oscillator | mathematical pendulum |
|---|---|---|
| equation | $`\ddot x+\omega^2x=0`$ (linear) | $`\ddot\theta+\omega_0^2\sin\theta=0`$ (nonlinear) |
| period | independent of amplitude | grows with amplitude, $`\to\infty`$ at $`\theta_0\to\pi`$ |
| solutions | $`\cos,\sin`$ | Jacobi elliptic functions |
| motions | oscillations only | oscillations, separatrix, full rotations |
| configuration space | line $`\mathbb{R}`$ | circle $`S^1`$ |

**The relation:** for small angles, $`\sin\theta\approx\theta`$, and the pendulum becomes a harmonic oscillator with $`\omega=\sqrt{g/l}`$. Galileo's claim that the period doesn't depend on the amplitude is true only in this limit; Huygens found that the cycloidal pendulum is exactly isochronous.

![Closed oval contours around 0 and 2 pi, wavy open contours above and below, separated by an orange eye-shaped separatrix.](fig/approx-mathematical-pendulum-p03-1.svg)

*Figure 1. Phase portrait of the pendulum. Closed curves are oscillations (near the bottom they are the ellipses of the harmonic oscillator); open curves are full rotations; the orange separatrix through the unstable top position separates them. The energy is a Morse function with minima at θ = 0 and saddles at θ = ±π.*


## Prompt 4

**Zvi:** Can you solve the mathematical pendulum equation?

**Claude:**

Yes. The solution uses Jacobi elliptic functions.

**Energy integral.** Multiply by $`\dot\theta`$ and integrate:
```math
\tfrac12\dot\theta^2-\omega_0^2\cos\theta=-\omega_0^2\cos\theta_0,
```
where $`\theta_0`$ is the amplitude (turning point). Using $`\cos\theta=1-2\sin^2\frac\theta2`$,
```math
\dot\theta^2=4\omega_0^2\Big(\sin^2\frac{\theta_0}2-\sin^2\frac\theta2\Big).
```

**Substitution.** Let $`k=\sin\frac{\theta_0}{2}`$ (the **modulus**) and $`\sin\frac\theta2=k\sin\varphi`$. Then the equation becomes $`\dot\varphi^2=\omega_0^2(1-k^2\sin^2\varphi)`$, so
```math
\omega_0t=\int_0^\varphi\frac{d\phi}{\sqrt{1-k^2\sin^2\phi}}=F(\varphi,k),
```
the incomplete elliptic integral of the first kind. Inverting gives $`\varphi=\mathrm{am}(\omega_0t,k)`$, the Jacobi amplitude, and $`\sin\varphi=\mathrm{sn}(\omega_0t,k)`$.

**Solution (oscillation, $`\theta_0< \pi`$, starting at $`\theta=0`$ moving upward):**
```math
\theta(t)=2\arcsin\big(k\,\mathrm{sn}(\omega_0t,k)\big),\qquad k=\sin\frac{\theta_0}{2}.
```

**Period.**
```math
T=\frac{4K(k)}{\omega_0}=4\sqrt{\frac lg}\,K(k),
```
where $`K(k)=F(\pi/2,k)`$ is the complete elliptic integral. For small $`\theta_0`$, $`K\to\pi/2`$ and $`T\to2\pi\sqrt{l/g}`$.

**Other regimes**
- **Separatrix** ($`\theta_0=\pi`$, $`k=1`$): $`\theta(t)=4\arctan(e^{\omega_0t})-\pi`$, taking infinite time to approach the top.
- **Rotation** (energy above the top): $`\theta(t)=2\,\mathrm{am}\big(\omega_0t/\kappa,\kappa\big)`$ with $`\kappa<1`$ determined by the energy, $`\kappa^2=\dfrac{2\omega_0^2}{\frac12\dot\theta^2_{\text{bottom}}}`$.

![Curve rising slowly from 1 and then steeply near 180 degrees, with a dashed quadratic approximation.](fig/approx-mathematical-pendulum-p04-1.svg)

*Figure 2. Period of the mathematical pendulum relative to 2π√(l/g), from the complete elliptic integral K (computed with the arithmetic–geometric mean, T/T₀ = 1/AGM(1, cos(θ₀/2))). It is 18% longer at 90° and diverges as the amplitude approaches 180°.*


## Prompt 5

**Zvi:** Can you write explicitly $`K(k)`$, the complete elliptic integral?

**Claude:**

```math
K(k)=\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}}=\int_0^1\frac{dt}{\sqrt{(1-t^2)(1-k^2t^2)}}\qquad(0\le k<1).
```

**Series.** Expanding $`(1-k^2\sin^2\varphi)^{-1/2}`$ binomially and integrating term by term:
```math
K(k)=\frac\pi2\sum_{n=0}^\infty\left(\frac{(2n)!}{2^{2n}(n!)^2}\right)^2k^{2n}=\frac\pi2\Big(1+\frac14k^2+\frac9{64}k^4+\frac{25}{256}k^6+\dots\Big).
```
In hypergeometric notation, $`K(k)=\frac\pi2\,{}_2F_1\big(\tfrac12,\tfrac12;1;k^2\big)`$.

**Arithmetic–geometric mean (fast computation).** Gauss discovered
```math
K(k)=\frac{\pi}{2\,\mathrm{AGM}\big(1,\sqrt{1-k^2}\big)},
```
where the AGM iterates $`a\leftarrow\frac{a+b}{2}`$, $`b\leftarrow\sqrt{ab}`$, which converges quadratically. A few iterations give machine precision. (It's the same arithmetic-mean idea as the rectangle algorithm for square roots.)

**Pendulum period expansion.** With $`k=\sin\frac{\theta_0}2`$:
```math
T=2\pi\sqrt{\frac lg}\Big(1+\frac{\theta_0^2}{16}+\frac{11\,\theta_0^4}{3072}+\dots\Big).
```
At $`\theta_0=90^\circ`$ the period is about 18% longer than the small-angle value; it diverges logarithmically as $`\theta_0\to\pi`$: $`K(k)\approx\ln\frac{4}{\sqrt{1-k^2}}`$.


## Prompt 6

**Zvi:** Can you solve the general equation

```math
l m \frac{d^2 \theta}{ d t^2}= -m g f(\theta)
```


**Claude:**

For any $`f`$, the equation can be solved **by quadrature**, using energy conservation, though the result is a closed-form function only for special $`f`$.

**Energy integral.** Write $`\ddot\theta=-\omega_0^2f(\theta)`$ with $`\omega_0^2=g/l`$, and let $`F(\theta)=\int_0^\theta f`$ (the potential, per unit $`\omega_0^2`$). Multiplying by $`\dot\theta`$:
```math
\tfrac12\dot\theta^2+\omega_0^2F(\theta)=E .
```
So
```math
t=\int_{\theta(0)}^{\theta}\frac{d\vartheta}{\sqrt{2\big(E-\omega_0^2F(\vartheta)\big)}} .
```
This gives $`t`$ as a function of $`\theta`$; the solution $`\theta(t)`$ is its inverse.

**Period of oscillation** between turning points $`\theta_-< \theta_+`$ (where $`\omega_0^2F=E`$):
```math
T(E)=2\int_{\theta_-}^{\theta_+}\frac{d\vartheta}{\sqrt{2\big(E-\omega_0^2F(\vartheta)\big)}} .
```

**When is the inverse an explicit function?**
- If $`E-\omega_0^2F`$ is a polynomial of degree $`\le2`$ in $`\theta`$: trigonometric functions (harmonic oscillator).
- Degree 3 or 4 (in $`\theta`$, or in a variable like $`\cos\theta`$): elliptic functions. Examples: the pendulum, the Duffing oscillator $`f=\theta+\varepsilon\theta^3`$.
- Higher degree: hyperelliptic integrals, whose inverses aren't single-valued functions of $`t`$ in general.

**Qualitative behavior** follows from the potential $`F`$: oscillations around its minima, separatrices through its maxima, and the period $`T(E)`$ near a minimum $`\theta^*`$ tends to $`2\pi/\big(\omega_0\sqrt{f'(\theta^*)}\big)`$.


## Prompt 7

**Zvi:** What about the specific equation

```math
l m \frac{d^2 \theta}{ d t^2}= -m g \sin(\alpha \theta)
```

where $`\alpha\in \mathbb{R}`$?

**Claude:**

This one reduces exactly to the ordinary pendulum by rescaling the angle.

**Substitution.** Let $`\phi=\alpha\theta`$ (for $`\alpha>0`$). Then
```math
\ddot\phi=\alpha\ddot\theta=-\frac{g\alpha}{l}\sin\phi,
```
a pendulum with frequency $`\omega_\alpha=\sqrt{g\alpha/l}`$.

**Solution (oscillation around $`\theta=0`$, amplitude $`\theta_0< \pi/\alpha`$):**
```math
\theta(t)=\frac2\alpha\arcsin\big(k\,\mathrm{sn}(\omega_\alpha t,k)\big),\qquad k=\sin\frac{\alpha\theta_0}{2},\qquad T=\frac{4K(k)}{\omega_\alpha}=4\sqrt{\frac{l}{g\alpha}}\,K(k).
```

**Interpretation**
- The force has period $`2\pi/\alpha`$ in $`\theta`$, so there are stable equilibria at $`\theta=2\pi j/\alpha`$ and unstable ones at $`\theta=(2j+1)\pi/\alpha`$. Larger $`\alpha`$ means more, narrower potential wells, and faster small oscillations ($`\omega_\alpha\propto\sqrt\alpha`$).
- **$`\alpha<0`$:** $`\sin(\alpha\theta)=-\sin(|\alpha|\theta)`$, so $`\theta=0`$ becomes unstable (an inverted pendulum) and the stable equilibria are at $`\theta=\pi/|\alpha|+2\pi j/|\alpha|`$; shifting $`\theta`$ by $`\pi/|\alpha|`$ reduces it to the case above.
- **$`\alpha=0`$:** no force; uniform motion.
- If $`\theta`$ is a true angle (on a circle), $`\alpha`$ should be an integer for the force to be single-valued; for non-integer $`\alpha`$, $`\theta`$ lives on the line.


## Prompt 8

**Zvi:** In general, any continuous periodic function $`f`$ can be approximated by a Fourier series. I'd like to have the same statement, but instead of sine and cosine, use the Jacobi elliptic functions.

**Claude:**

Yes, and there's a clean way to do it: Fourier series in the **amplitude variable**.

**The key fact.** $`\mathrm{sn}(u,k)=\sin\big(\mathrm{am}(u,k)\big)`$ and $`\mathrm{cn}(u,k)=\cos\big(\mathrm{am}(u,k)\big)`$, where $`\mathrm{am}`$ is an increasing bijection from $`[0,4K)`$ onto $`[0,2\pi)`$, with $`\frac{d}{du}\mathrm{am}(u)=\mathrm{dn}(u)`$.

**Statement.** Let $`f`$ be continuous with period $`4K`$. Then $`f`$ can be uniformly approximated by polynomials in $`\mathrm{sn}\,u`$ and $`\mathrm{cn}\,u`$, and if $`f`$ is smooth (say $`C^1`$), it has a uniformly convergent expansion
```math
f(u)=\frac{a_0}2+\sum_{n\ge1}\Big(a_n\cos\big(n\,\mathrm{am}\,u\big)+b_n\sin\big(n\,\mathrm{am}\,u\big)\Big),
```
with
```math
a_n=\frac1\pi\int_0^{4K}f(u)\cos\big(n\,\mathrm{am}\,u\big)\,\mathrm{dn}(u)\,du,\qquad b_n=\frac1\pi\int_0^{4K}f(u)\sin\big(n\,\mathrm{am}\,u\big)\,\mathrm{dn}(u)\,du .
```
Each basis function is a polynomial in the Jacobi functions: $`\cos(n\,\mathrm{am}\,u)=T_n(\mathrm{cn}\,u)`$ and $`\sin(n\,\mathrm{am}\,u)=\mathrm{sn}\,u\;U_{n-1}(\mathrm{cn}\,u)`$, with Chebyshev polynomials $`T_n,U_{n-1}`$.

**Proof.** Substitute $`\varphi=\mathrm{am}\,u`$: $`g(\varphi)=f(u)`$ is $`2\pi`$-periodic and continuous, so ordinary Fourier theory applies to $`g`$, and $`d\varphi=\mathrm{dn}(u)\,du`$ gives the weight. Density of polynomials in $`\mathrm{sn},\mathrm{cn}`$ also follows from Stone–Weierstrass, since $`(\mathrm{sn},\mathrm{cn})`$ separates points of the period.

**Orthogonality.** The functions are orthogonal with respect to the weight $`\mathrm{dn}(u)\,du`$, not $`du`$. For $`k\to0`$, $`\mathrm{am}\,u\to u`$, $`\mathrm{dn}\,\to1`$, and this is the usual Fourier series.

**An alternative with weight $`du`$.** The periodic eigenfunctions of the Lamé equation $`y''+\big(h-\nu(\nu+1)k^2\mathrm{sn}^2u\big)y=0`$ form a complete orthogonal system on a period with the ordinary weight $`du`$, by Sturm–Liouville theory for periodic problems. They're the most "elliptic" analogue of sines and cosines, but less explicit.


## Prompt 9

**Zvi:** So now we can combine the Fourier series of the Jacobi elliptic functions together with the solution of the equation

```math
l m \frac{d^2 \theta}{ d t^2}= -m g \sin(\alpha \theta)
```

for $`\alpha \in \mathbb{N}`$ to get a general solution of the equation

```math
l m \frac{d^2 \theta}{ d t^2}= -m g f(\theta)
```


**Claude:**

The idea is attractive, but it runs into the nonlinearity: **solutions of nonlinear equations can't be superposed.** If $`\theta_1`$ solves $`\ddot\theta=-\omega^2\sin\theta`$ and $`\theta_2`$ solves $`\ddot\theta=-\omega^2\sin2\theta`$, then $`\theta_1+\theta_2`$ doesn't solve $`\ddot\theta=-\omega^2(\sin\theta+\sin2\theta)`$, because $`\sin(\theta_1+\theta_2)\ne\sin\theta_1+\sin\theta_2`$. Fourier series work for linear equations because the response to a sum is the sum of responses; for the pendulum that's false.

**What does work**

**1. Expand the solution, not the force.** For any $`f`$, the motion is periodic (between turning points), so the solution itself has an expansion in a basis adapted to its period, such as the elliptic Fourier basis from the previous answer. The coefficients come from the quadrature formula, not from superposition.

**2. Exact elliptic solutions for two harmonics.** If $`f(\theta)=c_1\sin\theta+c_2\sin2\theta`$, the potential is $`F=-c_1\cos\theta-\frac{c_2}2\cos2\theta`$. With $`u=\cos\theta`$,
```math
\dot u^2=\sin^2\theta\,\dot\theta^2=(1-u^2)\cdot2\Big(E+\omega_0^2\big(c_1u+\tfrac{c_2}2(2u^2-1)\big)\Big),
```
a **quartic** polynomial in $`u`$. So $`u(t)=\cos\theta(t)`$ is an elliptic function of $`t`$ (expressible with Weierstrass's $`\wp`$). The solution is elliptic, but with new parameters, not a sum of the separate solutions.

**3. Beyond two harmonics.** With $`\sin3\theta`$ or higher, $`\dot u^2`$ is a polynomial of degree $`\ge5`$ in $`u`$, and the inversion becomes a hyperelliptic problem. The solutions are no longer elliptic functions of $`t`$.

**4. Perturbation theory.** If the extra harmonics are small, $`f=\sin\theta+\varepsilon g(\theta)`$, the Lindstedt–Poincaré method or averaging expands the solution around the pendulum solution, with corrections expressed in elliptic functions, order by order in $`\varepsilon`$.

So the general solution of $`\ddot\theta=-\omega_0^2f(\theta)`$ is always given by the quadrature; elliptic functions describe it exactly when the potential is (in a suitable variable) a polynomial of degree at most 4.


## Prompt 10

**Zvi:** It is well known that the simplest solution of the Kepler problem describing planetary motion is a circle. When we project the circular motion of the planet onto one of the axes, we get a harmonic oscillator. I'd like to extend this result to the general solution of the Kepler problem, where the planet's trajectory is an ellipse rather than a circle.

**Claude:**

There's an exact and beautiful extension: the elliptical Kepler orbit is a harmonic oscillator **in a different time variable**, and even more strikingly, it's the **square** of a harmonic-oscillator orbit.

**1. Eccentric anomaly: harmonic in a new time.** For an ellipse with semi-axes $`a,b`$, eccentricity $`e=\sqrt{1-b^2/a^2}`$, and the Sun at the focus (origin):
```math
x=a(\cos E-e),\qquad y=b\sin E,
```
where the **eccentric anomaly** $`E`$ is related to time by **Kepler's equation**
```math
M=E-e\sin E,\qquad M=nt=\frac{2\pi t}{T}.
```
As functions of $`E`$, $`x`$ and $`y`$ are pure harmonic oscillations, the projections of a uniform circular motion (on the auxiliary circle, then squeezed vertically by $`b/a`$). As functions of $`t`$ they aren't: the planet moves faster near the Sun. The clock is reparametrized by $`dt=\frac{1-e\cos E}{n}dE`$.

**2. Fourier series in time: Bessel functions.** Expanding in the mean anomaly $`M`$ (Lagrange, Bessel):
```math
\frac xa=-\frac32e+\sum_{n\ge1}\frac2n\,J_n'(ne)\cos(nM),\qquad\frac yb=\frac2e\sum_{n\ge1}\frac{J_n(ne)}{n}\sin(nM).
```
(I checked both numerically for $`e=0.5`$.) For $`e\to0`$ only $`n=1`$ survives, giving the harmonic oscillator. Bessel functions were introduced precisely for this problem.

**3. Kepler as the square of Hooke (Bohlin, Levi-Civita).** Write the plane as $`\mathbb{C}`$. A harmonic oscillator (Hooke's law, force toward the center) has orbits
```math
w(\tau)=A\cos\tau+iB\sin\tau,
```
ellipses **centered** at the origin. Square them:
```math
z=w^2=\frac{A^2-B^2}{2}+\frac{A^2+B^2}{2}\cos2\tau+iAB\sin2\tau .
```
This is an ellipse with semi-axes $`a=\frac{A^2+B^2}2`$, $`b=AB`$, centered at $`\frac{A^2-B^2}2`$, so its focal distance is $`\sqrt{a^2-b^2}=\frac{A^2-B^2}2`$: the origin is a **focus**. The map $`w\mapsto w^2`$ sends Hooke orbits to Kepler orbits, with $`2\tau=E`$ the eccentric anomaly and a change of time $`dt\propto|z|\,d\tau`$. Arnold called this the duality between Newton's and Hooke's laws. In 3D, the Kustaanheimo–Stiefel transformation does the same with a 4D oscillator, and it's used to regularize collisions in celestial mechanics.

So: the circular orbit is a harmonic oscillator in time $`t`$; the elliptical orbit is a harmonic oscillator in eccentric-anomaly time, and the square of a harmonic oscillator.


## Prompt 11

**Zvi:** Can you write Wolfram Mathematica code that takes the parameters $`a,b`$ of the ellipse and shows the coordinates $`x(t)`$ and $`y(t)`$ of the motion?

**Claude:**

Here's a function that solves Kepler's equation numerically and plots $`x(t)`$, $`y(t)`$ and the orbit. Time is measured in orbital periods.

```mathematica
KeplerMotion[a_?Positive, b_?Positive] /; b <= a :=
 Module[{ecc, ecAnom, x, y},
  ecc = Sqrt[1 - (b/a)^2];
  (* eccentric anomaly from Kepler's equation u - ecc Sin[u] == 2 Pi t *)
  ecAnom[t_?NumericQ] := Module[{u},
    u /. FindRoot[u - ecc Sin[u] == 2 Pi t, {u, 2 Pi t + ecc Sin[2 Pi t]}]];
  x[t_?NumericQ] := a (Cos[ecAnom[t]] - ecc);   (* Sun at the origin (focus) *)
  y[t_?NumericQ] := b Sin[ecAnom[t]];
  GraphicsRow[{
    Plot[{x[t], y[t]}, {t, 0, 2},
     PlotLegends -> {"x(t)", "y(t)"}, AxesLabel -> {"t (periods)", None},
     PlotLabel -> "coordinates"],
    ParametricPlot[{x[t], y[t]}, {t, 0, 1}, AspectRatio -> Automatic,
     Epilog -> {Red, PointSize[Large], Point[{0, 0}]},
     PlotLabel -> "orbit (Sun at the focus)"]},
   ImageSize -> 800]]

KeplerMotion[2, 1.2]

(* interactive version *)
Manipulate[KeplerMotion[a, b], {{a, 2}, 0.5, 3}, {{b, 1.2}, 0.1, a}]
```

**What to look for.** For $`a=b`$ (a circle), $`x(t)`$ and $`y(t)`$ are pure cosine and sine. As $`b/a`$ decreases, $`x(t)`$ develops sharp troughs (fast passage near the Sun at perihelion, where $`x=a(1-e)`$ is closest) and flat crests (slow motion at aphelion), and $`y(t)`$ becomes asymmetric in the same way.

**Notes**
- `E` is a protected symbol in Mathematica (Euler's number), so I named the eccentric anomaly `ecAnom`.
- The starting value $`M+e\sin M`$ makes `FindRoot` converge quickly for all $`e<1`$.
- I haven't run this code. If `Plot` is slow because of the `FindRoot` inside, precompute a table of $`E`$ values and interpolate.
- To compare with the Bessel series, add `-3/2 ecc a + a Sum[2/n BesselJ'[n, n ecc] ... ]`; Mathematica writes the derivative as `Derivative[0, 1][BesselJ][n, n ecc]`.


## Prompt 12

**Zvi:** What happens if you look at the trajectory in Einstein's general relativity in the context of Kepler's or Newton's trajectory?

**Claude:**

In general relativity, Newton's closed ellipses become **precessing ellipses**: the orbit doesn't close, and the perihelion advances a little each revolution.

**The orbit equation.** For a test mass in the Schwarzschild field of a mass $`M`$, with $`u=1/r`$, $`\varphi`$ the angle, and $`h`$ the angular momentum per unit mass:
```math
\text{Newton:}\quad\frac{d^2u}{d\varphi^2}+u=\frac{GM}{h^2},\qquad\text{Einstein:}\quad\frac{d^2u}{d\varphi^2}+u=\frac{GM}{h^2}+\frac{3GM}{c^2}u^2 .
```
Newton's equation is a harmonic oscillator in $`\varphi`$ (the Binet equation), with solution $`u=\frac{GM}{h^2}(1+e\cos\varphi)`$: an ellipse. The relativistic term $`\frac{3GM}{c^2}u^2`$ makes the "oscillator" nonlinear, like going from the harmonic oscillator to the pendulum.

**Perihelion precession.** To first order, the solution is $`u\approx\frac{GM}{h^2}\big(1+e\cos((1-\delta)\varphi)\big)`$ with $`\delta=\frac{3G^2M^2}{c^2h^2}`$, so the perihelion advances per orbit by
```math
\Delta\varphi=\frac{6\pi GM}{c^2a(1-e^2)} .
```
For Mercury this is about $`43''`$ per century, the anomaly that Newtonian theory couldn't explain and that Einstein derived in 1915.

**Strong field: new phenomena.** Close to the black hole the orbits change qualitatively:
- there's an **innermost stable circular orbit** at $`r=6GM/c^2`$;
- unstable circular orbits for light at $`r=3GM/c^2`$ (the photon sphere);
- "zoom–whirl" orbits that wind around the black hole several times before returning;
- plunging orbits that fall in.

So the Kepler problem's hidden symmetry (the conserved Runge–Lenz vector, which keeps ellipses closed) is broken by relativity, and the exact solutions involve elliptic functions, as the next answer shows.

![A blue ellipse around a star and an orange rosette of rotated ellipses.](fig/approx-mathematical-pendulum-p12-1.svg)

*Figure 3. Orbits from the Binet equation u″ + u = GM/h² (blue, a fixed ellipse) and with the general-relativistic term 3GMu²/c² (orange, strongly exaggerated). The extra term makes the perihelion advance each turn, giving a rosette; solving it exactly brings in Weierstrass elliptic functions.*


## Prompt 13

**Zvi:** Can you show me how elliptic functions and Weierstrass functions appear in exact solutions of general relativity?

**Claude:**

**Schwarzschild orbits (Hagihara, 1931).** Multiplying the orbit equation by $`2u'`$ and integrating:
```math
\Big(\frac{du}{d\varphi}\Big)^2=\frac{2GM}{c^2}u^3-u^2+\frac{2GM}{h^2}u+C,
```
a **cubic** polynomial in $`u`$. A general fact: if $`(u')^2=au^3+bu^2+cu+d`$, then
```math
u(\varphi)=\frac4a\,\wp(\varphi-\varphi_0;g_2,g_3)-\frac{b}{3a},\qquad g_2=\frac{b^2}{12}-\frac{ac}{4},\qquad g_3=-\frac{b^3}{216}+\frac{abc}{48}-\frac{a^2d}{16},
```
where $`\wp`$ is the Weierstrass elliptic function, satisfying $`\wp'^2=4\wp^3-g_2\wp-g_3`$. With $`G=c=1`$, $`a=2M`$, $`b=-1`$:
```math
u(\varphi)=\frac{2}{M}\,\wp(\varphi-\varphi_0;g_2,g_3)+\frac{1}{6M}.
```
For bound orbits, $`\wp`$ is periodic in $`\varphi`$ with a real period slightly larger than $`2\pi`$; the excess is the perihelion advance, now exact rather than first-order. For timelike orbits $`g_2=\frac1{12}-\frac{M^2}{h^2}`$.

**Light rays.** For null geodesics, $`(u')^2=2Mu^3-u^2+\frac1{b^2}`$ with impact parameter $`b`$, so $`g_2=\frac1{12}`$ and $`g_3=\frac1{216}-\frac{M^2}{4b^2}`$. The exact deflection angle is an elliptic integral (Darwin, 1959), reducing to Einstein's $`4M/b`$ for large $`b`$. When $`g_2^3=27g_3^2`$ the discriminant vanishes and the elliptic function degenerates to elementary functions: that's the photon sphere at $`b=3\sqrt3M`$, the critical impact parameter that defines the black hole's shadow.

**Other exact solutions**
- **Kerr (rotating) black holes:** the geodesic equations separate (thanks to the Carter constant), and bound orbits are solved with elliptic functions and integrals; Fujita and Hikida gave the analytic solutions for bound timelike orbits in 2009.
- **With a cosmological constant** (Schwarzschild–de Sitter), the polynomial becomes higher degree and the solutions are **hyperelliptic**; Hackmann and Lämmerzahl solved them in 2008 using the Jacobi inversion problem.
- **Cosmology:** Friedmann models with matter, curvature and a cosmological constant (and radiation) have scale factors expressed through Weierstrass functions, because the Friedmann equation $`\dot a^2=\text{polynomial}(a)`$ has the same structure.

So the pattern is the one from the pendulum: whenever an energy equation has the form $`(\text{derivative})^2=\text{polynomial of degree 3 or 4}`$, the exact solution is elliptic; higher degrees give hyperelliptic functions.
