# Two Time Dimensions

*The Solar System — Two Time Dimensions*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** The solar system gives us two clocks, the day and the year. Are they two time dimensions?

**Claude:**

No. They are two clocks, but they measure one time.

**Two phases on a torus.** At any moment we can read two phases: the time of day (where the Earth is in its rotation) and the time of year (where it is in its orbit). Each phase is a point on a circle, so the pair is a point on a torus. As time passes, the point moves along a straight line on the torus, with slope
```math
\frac{\text{one day}}{\text{one year}}=\frac{1}{365.24219}.
```

**Why this is one dimension.** The line has a single direction. The Earth cannot move forward in the day without moving forward in the year by exactly $`1/365.24219`$ of a turn. A second time dimension would be a second, *independent* direction of change, in which the time of year could advance while the time of day stood still.

**The calendar problem.** Because $`365.24219`$ is not a rational number with a small denominator, the line never closes: it winds around the torus forever and covers it densely. A calendar approximates the slope by a fraction. The continued fraction of the fractional part, $`0.24219=[0;4,7,1,3,24,\dots]`$, gives the approximations $`1/4`$ (the Julian calendar), $`7/29`$, $`8/33`$, and $`31/128`$. The Gregorian calendar uses $`97/400=0.2425`$, which is too long by about $`0.0003`$ days per year. The Moon adds a third clock, and the Hebrew calendar fits three phases on one line of time.


## Prompt 2

**Zvi:** What would it mean for the universe to have two time dimensions? How would the metric, the distance between events, change?

**Claude:**

**The metric.** In our world, the interval between two events is
```math
ds^2=-c^2dt^2+dx^2+dy^2+dz^2 ,
```
with one minus sign: the signature $`(1,3)`$. With two time dimensions, it becomes
```math
ds^2=-c^2dt_1^2-c^2dt_2^2+dx^2+dy^2+dz^2 ,
```
the signature $`(2,3)`$. Every event needs five coordinates.

**The time plane.** The two times form a plane in which the geometry is Euclidean: a rotation of the $`(t_1,t_2)`$ plane does not change $`ds^2`$. So there is no preferred direction of time. A clock, a planet, or an observer moves through spacetime along some direction in the time plane, and different objects may use different directions.

**Timelike and spacelike.** An interval is timelike when the time part dominates, $`c^2(dt_1^2+dt_2^2)>dx^2+dy^2+dz^2`$. As we will see in the following prompts, this simple change of one sign has drastic consequences for prediction, for causality, and for the stability of matter. Tegmark surveyed what happens for every combination of space and time dimensions.


## Prompt 3

**Zvi:** With two times, the history of a planet is a surface, not a curve. Can you write Newton's second law for a planet in such a world?

**Claude:**

**The history is a surface.** With two times, the position of a planet is a function of both, $`\mathbf{x}(t_1,t_2)`$: its history is a two-dimensional sheet in space, not a curve.

**Newton's law.** The natural generalization of the action $`\int\left(\tfrac12m\dot{\mathbf{x}}^2-V\right)dt`$ is
```math
S=\iint\left[\frac m2\left(\left|\frac{\partial\mathbf{x}}{\partial t_1}\right|^2+\left|\frac{\partial\mathbf{x}}{\partial t_2}\right|^2\right)-V(\mathbf{x})\right]dt_1\,dt_2 ,
```
and its equation of motion is
```math
m\left(\frac{\partial^2\mathbf{x}}{\partial t_1^2}+\frac{\partial^2\mathbf{x}}{\partial t_2^2}\right)=-\nabla V(\mathbf{x})=-\frac{GMm}{|\mathbf{x}|^3}\,\mathbf{x}.
```
The second derivative in time has become a **Laplacian in time**.

**Strange free motion.** Without a force, each coordinate of $`\mathbf{x}`$ is a harmonic function of $`(t_1,t_2)`$, the real part of an analytic function of $`t_1+it_2`$. Uniform motion, $`\mathbf{x}=\mathbf{v}_1t_1+\mathbf{v}_2t_2`$, is a solution, but so is $`x=t_1^2-t_2^2`$: a free body that accelerates in one time and decelerates in the other.

**Circular orbits still exist.** If the planet uses only one direction in the time plane, $`\tau=t_1\cos\alpha+t_2\sin\alpha`$, the equation reduces to the ordinary Kepler problem in $`\tau`$, and the circular orbit $`\mathbf{x}=R(\cos\omega\tau,\sin\omega\tau)`$ with $`\omega^2=GM/R^3`$ is a solution. The Earth *can* orbit the Sun in a two-time world. The question is whether anyone can predict that it will.


## Prompt 4

**Zvi:** In our world, the position and the velocity of the Earth today determine its orbit forever. Is this still true with two time dimensions?

**Claude:**

**In our world, yes.** Newton's law is a second-order ordinary differential equation. The position and velocity at one instant determine a unique solution, and it depends continuously on them: a small error in the initial data gives a small error in the orbit, at least for a while.

**With two times, not in a useful way.** The natural initial data are the position and its $`t_1`$-derivative along a whole line in the time plane, say $`t_1=0`$ for all $`t_2`$. But the equation is elliptic, like the equation of an electrostatic potential, and for elliptic equations this initial value problem is **ill-posed**, a term Hadamard introduced. A problem is well-posed when a solution exists, is unique, and depends continuously on the data. Here the third condition fails.

**Hadamard's example.** For the Laplace equation $`u_{t_1t_1}+u_{t_2t_2}=0`$, take the data $`u(0,t_2)=0`$ and $`u_{t_1}(0,t_2)=\sin(kt_2)/k`$. The solution is
```math
u(t_1,t_2)=\frac{\sinh(kt_1)\sin(kt_2)}{k^2}.
```
As $`k`$ grows, the data become arbitrarily small, but the solution at $`t_1=1`$ grows like $`e^k/(2k^2)`$. With $`k=100`$, data of size $`10^{-4}`$ produce a solution of size $`10^{39}`$ at $`t_1=1`$.

So the present determines the future only in the sense that an exact, infinitely precise knowledge of the data picks one solution. Any error, however small, can destroy the prediction.


## Prompt 5

**Zvi:** Can you write a program that follows a small error in the initial position of a planet, in our world and in a world with two times?

**Claude:**

Yes. Instead of the full Kepler problem, I follow a small radial perturbation $`u`$ of a circular orbit, in units where the orbital frequency is $`1`$.
- In our world: $`u''=-u`$, so an initial error only oscillates.
- With two times: $`u_{t_1t_1}+u_{t_2t_2}=-u`$.

The data are given along the line $`t_1=0`$, periodic in $`t_2`$ with period $`2\pi`$. A Fourier mode $`e^{ikt_2}`$ then satisfies $`\partial_{t_1}^2u_k=(k^2-1)\,u_k`$, so for $`k>1`$ it grows like $`\cosh\!\left(\sqrt{k^2-1}\,t_1\right)`$. The program solves this exactly, mode by mode, so there is no numerical error to blame.

```python
import numpy as np

KAPPA = 1.0   # orbital (epicyclic) frequency

def evolve_two_time(u0, t1):
    """Exact solution of u_t1t1 + u_t2t2 = -KAPPA^2 u with u(0,t2) = u0 and u_t1(0,t2) = 0.
    u0 holds the data at N equally spaced points of a period 2*pi in t2."""
    N = u0.size
    k = np.fft.fftfreq(N, d=1.0 / N)            # integer wavenumbers in t2
    lam2 = k**2 - KAPPA**2
    growth = np.where(lam2 > 0, np.cosh(np.sqrt(np.abs(lam2)) * t1),
             np.where(lam2 < 0, np.cos(np.sqrt(np.abs(lam2)) * t1), 1.0))
    return np.real(np.fft.ifft(np.fft.fft(u0) * growth))

A, eps, threshold = 1e-3, 1e-10, 1e-3          # perturbation, measurement error, failure
rng = np.random.default_rng(1)
ts = np.linspace(0, 1.0, 2001)
for N in (64, 256, 1024, 4096):
    clean = A * np.ones(N)
    noisy = clean + eps * rng.standard_normal(N)
    err = np.array([np.max(np.abs(evolve_two_time(noisy, t) - evolve_two_time(clean, t)))
                    for t in ts])
    horizon = ts[np.argmax(err > threshold)]
    print(f"N={N:5d}: the error reaches 1e-3 at t1 = {horizon:.4f} "
          f"({horizon / (2 * np.pi):.2%} of an orbit)")
```

**Results.** The initial error is $`10^{-10}`$, and the prediction fails when the error reaches the size of the perturbation itself, $`10^{-3}`$:

| data points along $`t_2`$ | highest wavenumber | prediction horizon |
|---|---|---|
| 64 | 32 | 9.1% of an orbit |
| 256 | 128 | 2.2% of an orbit |
| 1024 | 512 | 0.55% of an orbit |
| 4096 | 2048 | 0.14% of an orbit |

In our world, the same error stays at $`10^{-10}`$ forever. In the two-time world, an error ten million times smaller than the perturbation takes over within a few percent of one orbit.

![Log plot of error versus time: a flat orange line at 1e-10 and three blue curves rising steeply, the steepest for 1024 points.](fig/solar-two-time-dimensions-p05-1.svg)

*Figure 1. Prediction fails in a world with two times. A planet's radius is perturbed by 10⁻³, and the initial data along the line t₁ = 0 carry random errors of 10⁻¹⁰. With one time dimension (orange), the error never grows. With two (blue), it reaches the size of the perturbation within a few percent of an orbit, and sooner the more finely the data are known (64, 256 or 1024 points).*


## Prompt 6

**Zvi:** Is the problem in the computer or in the equation? What happens to the prediction when we measure the initial data more precisely?

**Claude:**

**The equation.** The program solves each Fourier mode exactly; the growth $`\cosh\!\left(\sqrt{k^2-1}\,t_1\right)`$ belongs to the equation itself. The computer only decides which wavenumbers are present: with $`N`$ data points, the highest is $`N/2`$.

**More precision, less prediction.** The time at which an error $`\varepsilon`$ grows to a size $`\delta`$ is about
```math
t^*\approx\frac{\ln(\delta/\varepsilon)}{k_{\max}} ,
```
so the horizon is inversely proportional to the finest scale at which the data are known: four times more data points give a horizon four times shorter, as in the table of the previous answer. If we knew the data perfectly, at every scale, any error at an arbitrarily small scale would destroy the prediction at once. The horizon goes to zero.

**Compare with chaos.** Our own solar system is chaotic too, and chaos also limits prediction, over millions of years. But in a chaotic system, errors grow at a fixed rate, so ten times better measurements buy a fixed extra amount of prediction time. In the two-time world, better measurements make things worse. This is a much more severe failure than chaos: it is a failure of the very idea of predicting from initial data.


## Prompt 7

**Zvi:** In our world, the light cone separates the past from the future. What happens to the light cone with two time dimensions?

**Claude:**

**In our world.** The timelike vectors form a double cone, and the two halves are disconnected: a future-pointing timelike vector cannot be turned continuously into a past-pointing one without passing through the light cone. This lets every observer agree on which direction is the future, and it gives an order of cause and effect.

**With two times.** A vector $`(t_1,t_2,\mathbf{x})`$ is timelike when $`c^2(t_1^2+t_2^2)>|\mathbf{x}|^2`$. For a fixed spatial part, the time part only has to lie outside a circle in the time plane. Now rotate it around that circle: the vector stays timelike the whole time, and after half a turn, "forward in $`t_1`$" has become "backward in $`t_1`$". The set of timelike vectors is **connected**. There is no invariant distinction between past and future, and no light cone that orders events into causes and effects.


## Prompt 8

**Zvi:** Could a planet then return to its own past? Would the grandfather paradox be unavoidable?

**Claude:**

Yes, and very easily.

**A closed timelike curve.** Consider a planet at a fixed position that moves around a circle in the time plane, $`(t_1,t_2)=T(\cos s,\sin s)`$. Every piece of this path is purely in time, so the path is timelike, and after one turn the planet returns to the event it started from. With two time dimensions, closed timelike curves exist even in flat, empty spacetime.

**One time dimension is not immune.** Gödel found in 1949 a solution of Einstein's equations, a rotating universe with one time dimension, that contains closed timelike curves. But in our world they require exotic spacetimes. With two times, they are everywhere.

**The paradox.** On such a curve, a planet could collide with its own earlier self and knock it off the curve. The usual way out is the principle of self-consistency: only histories that are consistent around the loop are allowed. The paradox is avoided, but at a price: the state of the world is constrained by its own future. This is the same price that appears in prompt 11.


## Prompt 9

**Zvi:** Would atoms and particles still be stable?

**Claude:**

Probably not. Dorling argued in 1970 that with more than one time dimension, particles that are stable in our world could decay; the example usually quoted is a proton decaying into a neutron, a positron, and a neutrino, which is forbidden in our world because the neutron is heavier than the proton.

**Why.** In our world, a particle of mass $`m`$ has energy and momentum on the mass shell $`E^2-|\mathbf{p}|^2c^2=m^2c^4`$, a two-sheeted hyperboloid, and energy conservation forbids a particle at rest from decaying into heavier particles. With two times, there are two energies, and the mass shell $`E_1^2+E_2^2-|\mathbf{p}|^2c^2=m^2c^4`$ is connected. Momenta pointing in different directions of the time plane can partly cancel, so a light particle can carry enough "energy" to produce heavier ones.

**Consequences.** Without stable protons and electrons, there would be no atoms, no chemistry, no planets, and no astronomers. This argument depends on assuming that the rest of physics carries over to two times, but it shows how deeply the number of time dimensions is tied to the stability of matter.


## Prompt 10

**Zvi:** Ehrenfest showed that planets have stable orbits only in three dimensions of space. Is there a similar argument for the number of time dimensions?

**Claude:**

**Ehrenfest's argument.** In $`n`$ dimensions of space, Gauss's law makes gravity fall like $`1/r^{n-1}`$. A planet with angular momentum $`L`$ moves in the effective potential
```math
V_{\text{eff}}(r)=\frac{L^2}{2mr^2}-\frac{k}{r^{\,n-2}}\qquad(n\ge3).
```
For $`n=3`$, the centrifugal barrier $`1/r^2`$ wins at small distances and gravity wins at large ones, so there is a minimum: a stable circular orbit. For $`n\ge4`$, gravity falls at least as fast as the barrier, the minimum disappears, and a planet either falls into its sun or escapes. (For $`n=2`$, gravity grows logarithmically and all orbits are bounded.) Ehrenfest made this argument in 1917, and applied a similar one to the stability of atoms.

**Tegmark's extension to time.** Tegmark asked the same question about the number of time dimensions, using the type of the equations instead of the shape of orbits. With one time dimension, the wave equation is hyperbolic and its initial value problem is well-posed: physics is predictable. With no time dimension, the equations are elliptic and nothing evolves. With two or more, the equations are "ultrahyperbolic", like the planet equation of prompt 3, and the initial value problem is ill-posed. Combining both arguments, he concluded that only three dimensions of space and one of time give both stable structures and predictable laws.


## Prompt 11

**Zvi:** Are there special initial conditions that make prediction possible after all?

**Claude:**

Yes, in a restricted sense. Craig and Weinstein showed that for the ultrahyperbolic wave equation, the initial value problem becomes well-posed if the data are restricted to a special subspace defined by a **nonlocal constraint**.

In the planet example, this is easy to see. The trouble comes only from the Fourier modes with $`k>1`$, which grow; the modes with $`k<1`$ oscillate. If the data contain only the harmless modes, the evolution is stable and the planet is predictable.

**The catch.** The constraint is nonlocal: to check it, one must know the data along the whole initial line, not just near one point. An observer with local information cannot verify it, and any local disturbance, such as a single collision, breaks it. A two-time world could be predictable only if its whole history conspired to be so, which is close to the self-consistency principle of closed timelike curves in prompt 8.


## Prompt 12

**Zvi:** Are there physical theories with two time dimensions that physicists take seriously?

**Claude:**

Yes. The best-known is the **two-time physics** of Itzhak Bars, developed since the late 1990s.

**The idea.** Bars starts from a spacetime with four dimensions of space and two of time, and adds a gauge symmetry (the group $`Sp(2,\mathbb{R})`$, acting on position and momentum together) that removes one dimension of space and one of time. What remains is an ordinary world with three dimensions of space and one of time. Different ways of fixing the gauge give different "shadows" of the same two-time system: a free particle, a hydrogen atom, a particle in curved spacetime. The two-time description reveals hidden symmetries that relate these seemingly different systems.

**The status.** Bars extended the framework to field theory and to the Standard Model. It is a serious mathematical framework, but it is not mainstream, and there is no experimental evidence for a second time dimension. Note that it avoids the problems of the previous prompts precisely by not allowing the second time to act as an independent time: the symmetry removes it.


## Prompt 13

**Zvi:** Could a second time dimension be curled up into a tiny circle, like the extra space dimensions of string theory?

**Claude:**

Not without new trouble.

**Closed timelike curves are built in.** If the second time $`t_2`$ is a circle of radius $`R`$, then moving around that circle is a closed timelike curve through every point of spacetime. The paradoxes of prompt 8 would be everywhere, at the scale of $`R`$.

**Tachyons.** A compact space dimension of radius $`R`$ produces a tower of heavy particles (Kaluza–Klein modes) with masses of about $`n\hbar/(Rc)`$, which can be too heavy to see if $`R`$ is small. A compact time dimension does the opposite. With the signature $`(2,3)`$, a mode with momentum $`p_2=n\hbar/R`$ along the circle satisfies
```math
E^2=|\mathbf{p}|^2c^2+m^2c^4-\left(\frac{n\hbar c}{R}\right)^2 ,
```
so its effective mass squared, $`m^2-(n\hbar/Rc)^2`$, becomes negative. A small circle produces a tower of **tachyons**, which signal an unstable world rather than a hidden one.

So the trick that hides extra space dimensions makes extra time dimensions worse.


## Prompt 14

**Zvi:** So why does our universe have exactly one time dimension? Is the answer anthropic?

**Claude:**

That is Tegmark's suggestion, and it is a reasonable one, with limits.

**The argument.** Observers need two things: stable structures (atoms, planets on stable orbits) and predictable laws (to store information, to plan, and to evolve). With more than three dimensions of space, there are no stable orbits or atoms; with fewer, structures may be too simple. With more than one time dimension, the laws are unpredictable; with none, nothing happens. If many universes with different numbers of dimensions exist, observers can only find themselves in a world with three dimensions of space and one of time.

**The limits.**
- Anthropic arguments are hard to test, because the other universes cannot be observed.
- The argument assumes that the rest of physics (second-order equations, Gauss's law) carries over unchanged to other dimensions.
- A deeper theory might fix the number of dimensions without any selection, for example by the way extra dimensions are compactified in string theory, or by the way spacetime emerges from something more basic.

**Back to the solar system.** Babylonian astronomers predicted eclipses with the 18-year saros cycle, and today we compute eclipses thousands of years into the past and future. That this is possible at all, that the position and velocity of the Moon today determine its position centuries from now, is a gift of having a single time.
