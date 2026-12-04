# Four Sons, Four Forces

*Physics and Cosmology — Four Sons, Four Forces*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** There are four sons in the Haggadah and four fundamental forces in the universe. Three of them were unified in the early universe, and gravity seems to be the odd one out. What property sets the electromagnetic force apart from the other three?

**Claude:**

Gravity is the obvious candidate for the odd son: it has not been unified with the others, we have no tested quantum theory of it, it couples to all energy, its carrier (if it exists) would have spin 2 instead of spin 1, and it is weaker than the others by dozens of orders of magnitude.

But electromagnetism has a property that the other three do not share. **It is the only linear force.** Maxwell's equations in vacuum are linear: the field of two charges is exactly the sum of their fields, and the field does not act on itself. The equations of the other three are not linear:
- the strong force (quantum chromodynamics) and the weak force are described by non-Abelian gauge theories, whose force carriers carry the very charge they respond to;
- gravity is described by general relativity, whose field carries energy, and energy is the source of gravity.

In particle language: the photon carries no electric charge, so it does not interact with other photons; gluons carry color charge, the $`W`$ and $`Z`$ bosons carry weak charge, and the graviton would carry energy, so each of them interacts with its own kind.

Two other properties come close to this one. The photon is massless and its field is not confined, so the electric force reaches to infinity in a pure $`1/r^2`$ law; the weak force is short-ranged because its carriers are massive, and the strong force is confined inside hadrons. And of the four, electromagnetism is the force whose two faces, electric and magnetic, we see in everyday life. We can test all three candidates in the following prompts.


## Prompt 2

**Zvi:** My first answer: electromagnetism is still a “coupled” force, since the electric and the magnetic fields combine into one tensor $`F_{\mu\nu}`$. Is this really unique to electromagnetism?

**Claude:**

**What is right.** The electric and magnetic fields are components of one antisymmetric tensor,
```math
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu ,
```
and a Lorentz boost mixes them: a pure electric field for one observer is partly magnetic for another. In this sense electromagnetism is "two forces in one".

**What is not unique.** The other forces have the same structure:
- In the strong force, the gluon field strength $`G^a_{\mu\nu}`$ has chromoelectric and chromomagnetic parts, one pair for each of the eight colors.
- The same is true of the weak field $`W^a_{\mu\nu}`$.
- Gravity has a magnetic side too. A moving or rotating mass produces a "gravitomagnetic" field, analogous to the magnetic field of a moving charge, and in the full theory the curvature (the Weyl tensor) splits into electric and magnetic parts. Gravity Probe B measured the gravitomagnetic effect of the rotating Earth, the dragging of frames, on gyroscopes in orbit: $`37.2\pm7.2`$ milliarcseconds per year, against a prediction of $`39.2`$.

**What remains.** Electromagnetism is the only force whose magnetic side we meet in daily life (magnets, motors, compasses). This is a fact about scales, not about structure: the magnetic sides of the strong and weak forces are hidden inside nuclei, and the magnetic side of gravity is tiny. As a mathematical criterion, the first answer does not single out electromagnetism.


## Prompt 3

**Zvi:** My second answer: the photon carries no electric charge, so electromagnetism is not coupled to itself. What do “Abelian” and “non-Abelian” mean, and in what sense does gravity attract gravity?

**Claude:**

**Abelian and non-Abelian.** Every force of the Standard Model is a gauge theory, built on a group of symmetry transformations.
- Electromagnetism uses the group $`U(1)`$: multiplication by a phase $`e^{i\alpha}`$. Two such transformations commute, $`e^{i\alpha}e^{i\beta}=e^{i\beta}e^{i\alpha}`$, so the group is *Abelian*.
- The weak force uses $`SU(2)`$ and the strong force uses $`SU(3)`$, groups of matrices that do not commute: *non-Abelian*, the case that Yang and Mills worked out in 1954.

**Why it matters.** In a non-Abelian theory, the field strength contains an extra term,
```math
G^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu+g\,f^{abc}A^b_\mu A^c_\nu ,
```
where the constants $`f^{abc}`$ measure how much the group fails to commute. That term makes the field equations nonlinear and means that the force carriers carry charge: gluons emit and absorb gluons, and $`W`$ and $`Z`$ bosons interact with each other. For $`U(1)`$, all $`f^{abc}=0`$, the extra term disappears, and the photon is neutral.

**Gravity attracts gravity.** The source of gravity is energy and momentum, and the gravitational field itself carries energy. So the field is a source of more field, and Einstein's equations are nonlinear. This nonlinearity is measurable: it contributes to the precession of Mercury's orbit and dominates the last moments of merging black holes.

**One caution.** The photon is not coupled to itself, but it is coupled to the charged $`W^\pm`$ bosons. Electromagnetism is not isolated from the other forces; it simply does not talk to itself.


## Prompt 4

**Zvi:** If photons do not interact with one another, can two beams of light scatter off each other?

**Claude:**

**Classically, no.** Maxwell's equations are linear, so two light beams pass through each other without effect.

**Quantum mechanically, yes, very weakly.** A photon can briefly turn into a virtual electron–positron pair, and a second photon can scatter off that pair. In 1936 Heisenberg and Euler calculated the result: the vacuum behaves as a slightly nonlinear medium, and light can scatter off light. The effect is extraordinarily small for visible light, because the probability falls with the fourth power of the fine-structure constant and with high powers of the ratio of the photon energy to the electron mass.

**Observed in 2017.** The ATLAS collaboration at the Large Hadron Collider found evidence of light-by-light scattering in collisions of lead nuclei that pass near each other without touching. Their intense electric fields act as clouds of photons, and a few of these photons scattered off each other into pairs of photons.

So the second answer survives with a precision: photons have no *direct* self-interaction. They interact only through charged particles. Gluons, by contrast, interact directly, at the level of the basic equations.


## Prompt 5

**Zvi:** What does self-interaction do to the strong force at short and at long distances?

**Claude:**

Self-interaction turns the strong force upside down compared with electromagnetism.

**Electromagnetism: screening.** Around an electron, virtual electron–positron pairs polarize the vacuum and partly screen the charge. Close to the electron, we see more of its bare charge, so the coupling grows slowly at short distances: the fine-structure constant rises from about $`1/137`$ at low energies to about $`1/128`$ at the energy of the $`Z`$ boson, about 7%.

**The strong force: antiscreening.** Virtual quark pairs screen color in the same way, but virtual gluons, which carry color themselves, spread the color charge out and more than cancel the screening. Gross and Wilczek and, independently, Politzer showed in 1973 that the strong coupling therefore *decreases* at short distances: **asymptotic freedom**. Inside a proton, quarks behave almost as free particles.

**At long distances: confinement.** The same effect makes the coupling grow at long distances. The field between a quark and an antiquark collapses into a narrow tube, and the potential grows linearly:
```math
V(r)\approx-\frac{4}{3}\frac{\alpha_s\hbar c}{r}+\sigma r ,
```
with a string tension $`\sigma`$ of about $`0.9`$ GeV/fm, a force of about $`1.4\times10^5`$ N, the weight of about 15 tonnes, between two quarks. Pulling them apart costs so much energy that a new quark–antiquark pair is created, and we never see a free quark. What leaks out of a proton is only a residual force, carried by pions between nucleons.


## Prompt 6

**Zvi:** My third answer: electromagnetism is the only force without an exponential component. Can you write the potential of each of the four forces?

**Claude:**

| force | potential | range |
|---|---|---|
| electromagnetism | $`V(r)=\dfrac{q_1q_2}{4\pi\varepsilon_0 r}`$ | infinite |
| gravity (Newton) | $`V(r)=-\dfrac{Gm_1m_2}{r}`$ | infinite |
| weak force | $`V(r)\propto\dfrac{e^{-r/\lambda}}{r}`$, $`\lambda=\dfrac{\hbar}{m_Wc}`$ | about $`2.5\times10^{-18}`$ m |
| strong force (between quarks) | $`V(r)\approx-\dfrac{4}{3}\dfrac{\alpha_s\hbar c}{r}+\sigma r`$ | confined |
| strong force (between nucleons) | $`V(r)\propto-\dfrac{e^{-r/\lambda}}{r}`$, $`\lambda=\dfrac{\hbar}{m_\pi c}`$ | about $`1.4\times10^{-15}`$ m |

The exponential factor $`e^{-r/\lambda}`$ is the signature of a massive force carrier. Yukawa found it in 1935: he argued that the short range of the nuclear force requires a carrier with a mass of about 200 electron masses, and the pion was discovered twelve years later. For the weak force, the carriers are the $`W`$ and $`Z`$ bosons, with masses of about 80 and 91 GeV.

**A problem for the third answer.** In vacuum, Newton's gravity has exactly the same $`1/r`$ form as Coulomb's law, with no exponential. So the third answer separates electromagnetism from the weak and strong forces, but not yet from gravity. To complete it, we must find the exponential of gravity.


## Prompt 7

**Zvi:** Where is the exponential component of gravity? I think that the exponential of gravity is dark energy.

**Claude:**

I think you are right, with one important precision: the exponential of gravity is in time, not in distance.

**Dark energy in Einstein's equations.** With a cosmological constant $`\Lambda`$, Einstein's equations read
```math
G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}.
```
In the Newtonian limit, the potential of a point mass becomes
```math
\phi(r)=-\frac{GM}{r}-\frac{\Lambda c^2}{6}r^2,
\qquad
a(r)=-\frac{GM}{r^2}+\frac{\Lambda c^2}{3}\,r .
```
This is the same structure as the metric function $`f(r)=1-2GM/(c^2r)-\Lambda r^2/3`$ of the Schwarzschild–de Sitter black hole in the previous section. The second term is a repulsion that grows with distance.

**Where the exponential appears.** In a universe dominated by the cosmological constant, the Friedmann equation becomes $`(\dot a/a)^2=\Lambda c^2/3`$, whose solution is
```math
a(t)\propto e^{H_\Lambda t},\qquad H_\Lambda=\sqrt{\Lambda c^2/3}.
```
With the Planck values ($`H_0=67.4`$ km/s/Mpc, $`\Omega_\Lambda=0.685`$), $`H_\Lambda=H_0\sqrt{\Omega_\Lambda}\approx1.8\times10^{-18}`$ s$`^{-1}`$: an e-folding time of 17.5 billion years, and a doubling time of 12.1 billion years. Our universe is entering this phase now; the accelerating expansion was discovered in 1998–1999 from distant supernovae by the teams of Riess and Perlmutter.

**Two kinds of exponential.** In the Yukawa potential, a force decays exponentially with distance. Dark energy does something different: it makes distances grow exponentially with time. The effect on distant bodies is the same in spirit, since their effective attraction weakens and eventually loses. Whether $`\Lambda`$ belongs to gravity (the left side of Einstein's equations) or to the energy of the vacuum (the right side) is a question of interpretation; the equation is the same. In your sense, the exponential of gravity is dark energy.


## Prompt 8

**Zvi:** Here is an analogy. Two swimmers try to reach each other in a river whose water stretches: every piece of water moves away from its neighbors at a speed proportional to the distance between them. Close together, the swimmers meet; far apart, the water carries them away faster than they can swim, and two corks floating at rest drift apart exponentially. The swimmers are gravity, and the stretching water is dark energy. Is this a good analogy? Where does it fail?

**Claude:**

It is a good analogy, and it captures four things correctly.
1. **Near and far.** Close swimmers meet, distant ones are carried apart. There is a definite distance at which the swimmers' effort equals the stretching of the water, the zero-gravity radius of the next prompt.
2. **Bound systems do not stretch.** Swimmers holding hands stay together while the water stretches around them. In the same way, atoms, planets, and galaxies do not expand; only the distances between unbound systems grow.
3. **The exponential.** If every piece of water recedes from its neighbors at a speed proportional to the distance, the distance between two corks grows exponentially. This is exactly the behavior $`a(t)\propto e^{H_\Lambda t}`$.
4. **No center.** Every cork sees the others receding, and none is special, as in Hubble's law.

**Where it fails.**
1. **Water is a medium.** A river has a rest frame and friction, and a swimmer can measure its speed relative to the water. Space has no such medium; there is no current to swim against, only the growth of distances.
2. **A river flows in one direction.** Cosmic expansion is the same in all directions. A better picture is a pool whose water wells up everywhere from the bottom and spreads out in all directions.
3. **One law or two.** In the analogy, the swimmers and the water are separate things. In general relativity, the attraction and the cosmological constant appear in the same equation, which is your point that dark energy is part of gravity. The analogy keeps them apart for clarity.

A suggested wording: "Two swimmers try to reach each other in a pool whose water wells up everywhere and spreads in all directions. Close together, they meet; far apart, the spreading water carries them apart faster than they can swim."


## Prompt 9

**Zvi:** How far must the swimmers be before the water wins? Compute the distance at which dark energy balances the attraction of the Sun, of the Milky Way, and of the Local Group.

**Claude:**

The swimmers win where the inward pull $`GM/r^2`$ is larger than the outward push $`H_\Lambda^2r`$. The two are equal at the **zero-gravity radius**
```math
r_0=\left(\frac{GM}{H_\Lambda^2}\right)^{1/3}=\left(\frac{3GM}{\Lambda c^2}\right)^{1/3}.
```
With $`H_\Lambda=1.81\times10^{-18}`$ s$`^{-1}`$:

| attracting body | mass (solar masses) | zero-gravity radius |
|---|---|---|
| Sun | 1 | 111 pc |
| Milky Way | $`10^{12}`$ | 1.1 Mpc |
| Local Group | $`3\times10^{12}`$ | 1.6 Mpc |
| Virgo cluster | $`10^{15}`$ | 11 Mpc |

The galaxy masses are round values; since $`r_0\propto M^{1/3}`$, an error of a factor of two in the mass changes the radius by only 26%.

**In the solar system, dark energy is irrelevant.** At the distance of the Earth, the push of dark energy is $`8\times10^{-23}`$ of the pull of the Sun, and at Neptune $`2\times10^{-18}`$.

**Around the Local Group, it matters.** The zero-gravity radius of the Local Group is comparable to the distances of its outer members. Galaxies inside it are held by the group; galaxies outside it join the expansion of the universe. Teerikorpi and Chernin studied how the velocities of nearby galaxies can be used to locate this radius.

![Log-log plot of acceleration versus distance: four falling blue lines cross one rising orange line at about 111 pc, 1.1 Mpc, 1.6 Mpc and 11 Mpc.](fig/cosmos-four-forces-p09-1.svg)

*Figure 1. The swimmers and the water. The inward pull of gravity, GM/r², falls with distance (blue, for four bodies), while the outward push of dark energy, H_Λ² r, grows with distance and is the same for every body (orange). Where they cross, at the zero-gravity radius (dots), the push takes over. Computed with the Planck 2018 values H₀ = 67.4 km/s/Mpc and Ω_Λ = 0.685; the galaxy masses are round values.*


## Prompt 10

**Zvi:** Dark energy also hides distant galaxies from us: their light will never reach us. Does this mean that electromagnetism has an exponential component after all?

**Claude:**

It means that dark energy limits the reach of every signal, light included. In an accelerating universe, there is a **cosmic event horizon**: light emitted today by a galaxy beyond a certain distance will never reach us, because the space between us grows faster than the light can cross it. With the Planck parameters, this distance is about 16.7 billion light-years (5.1 Gpc) today.

But this is not a property of the electromagnetic force. Coulomb's law has no exponential; the horizon comes from the geometry of spacetime, that is, from gravity, and it applies equally to light, to gravitational waves, and to any other signal. So the observation supports your thesis rather than weakening it: the exponential belongs to gravity, and gravity imposes it on all the other forces at cosmological distances.


## Prompt 11

**Zvi:** Can the photon behave as if it had a mass?

**Claude:**

**In vacuum, as far as we know, no.** Experiments limit the photon mass to less than about $`10^{-18}`$ eV/$`c^2`$, which corresponds to a range $`\hbar/(m_\gamma c)`$ of more than $`2\times10^{11}`$ m, about the distance from the Sun to the Earth; Goldhaber and Nieto reviewed these limits and the methods behind them.

**In matter, yes.** Where charges are free to move, they respond to a field and give electromagnetism an exponential component.
- **Plasma.** The free charges surrounding a charge screen it, and its potential becomes $`e^{-r/\lambda_D}/r`$, with the Debye length $`\lambda_D`$: about 10 m in the solar wind near the Earth, and a few millimeters in the ionosphere. Electromagnetic waves below the plasma frequency cannot propagate, as if the photon had a mass.
- **Superconductors.** A magnetic field is expelled from a superconductor (the Meissner effect) and penetrates only a thin layer, decaying exponentially with the London penetration depth, typically tens of nanometers. Inside the superconductor, the photon behaves as a massive particle.

In 1963, Anderson pointed out that this mechanism, a gauge field acquiring mass through its interaction with a medium, is consistent with gauge invariance and might give mass to the carriers of other forces. A year later, Higgs and others built the mechanism that gives mass to the $`W`$ and $`Z`$ bosons. So the photon has an exponential component wherever matter provides one, and nowhere else.


## Prompt 12

**Zvi:** Could the exponential of gravity come from a mass of the graviton instead of from dark energy?

**Claude:**

It is a real possibility that physicists have studied.

**A Yukawa graviton.** If the graviton had a mass $`m_g`$, Newton's potential would become $`-GMe^{-r/\lambda_g}/r`$, with $`\lambda_g=\hbar/(m_gc)`$, and gravity would fade exponentially beyond $`\lambda_g`$. The detection of gravitational waves from the black-hole merger GW150914 gave a bound: the waves would have dispersed if the graviton were massive, and LIGO found $`m_g<1.2\times10^{-22}`$ eV/$`c^2`$, or a Compton wavelength $`h/(m_gc)`$ larger than $`10^{13}`$ km.

**Massive gravity and cosmic acceleration.** A graviton with a mass of the order of $`\hbar H_0\approx10^{-33}`$ eV would have a range comparable to the size of the observable universe. Theories of massive gravity, reviewed by de Rham, explore whether such a mass could produce an accelerating expansion without a cosmological constant. This mass is about $`10^{11}`$ times below the LIGO bound, so that test does not exclude it; but massive gravity faces difficult theoretical problems, and so far the cosmological constant fits the observations well.

**Two kinds of exponential again.** A massive graviton would weaken gravity exponentially with distance, like the weak force. The cosmological constant adds a repulsion growing with distance and an exponential expansion in time. Either way, gravity would have an exponential component, and electromagnetism would remain the only force without one.


## Prompt 13

**Zvi:** At high energies, the strong, the weak, and the electromagnetic forces are unified. Is electromagnetism still the exception there?

**Claude:**

**Electroweak unification.** In the model of Glashow, Weinberg, and Salam, the weak and electromagnetic forces come from the group $`SU(2)\times U(1)_Y`$. The photon is not one of the original bosons; it is a mixture,
```math
A=\sin\theta_W\,W^3+\cos\theta_W\,B ,
```
of the neutral boson $`W^3`$ of the non-Abelian group $`SU(2)`$ and the boson $`B`$ of $`U(1)_Y`$. When the universe cooled below about 100 GeV, roughly $`10^{-12}`$ seconds after the Big Bang, the Higgs field broke this symmetry. Three bosons became massive, the $`W^\pm`$ and the $`Z`$, and only one combination stayed massless and unbroken: the photon of $`U(1)_{\text{em}}`$.

**Grand unification.** In the $`SU(5)`$ model of Georgi and Glashow, all three forces are parts of one simple non-Abelian group, and electric charge is one of its generators. This explains why electric charge is quantized, why the charge of the proton is exactly opposite that of the electron.

**So at high energies, the exception disappears.** The photon is one gauge boson in a non-Abelian family. Electromagnetism becomes the exceptional son only after symmetry breaking: it is the Abelian remnant that survived the cooling of the universe unbroken and massless. The two points of view of the opening question are therefore two epochs: at the beginning, gravity stood apart; today, electromagnetism stands apart.


## Prompt 14

**Zvi:** So which son is the exception? Write a balanced summary: two or three sentences each on the strong force, the weak force, and gravity, and then on the electromagnetic force.

**Claude:**

**The strong force.** A non-Abelian theory based on $`SU(3)`$: the gluons carry color charge and interact with one another. This self-interaction produces asymptotic freedom at short distances and confinement at long distances, and the residual force between nucleons decays exponentially with a range of about $`1.4\times10^{-15}`$ m.

**The weak force.** A non-Abelian theory based on $`SU(2)`$, whose carriers also interact with one another. Its $`W`$ and $`Z`$ bosons are massive, so its potential decays exponentially, with a range of about $`2\times10^{-18}`$ m.

**Gravity.** General relativity is nonlinear: the gravitational field carries energy and therefore acts on itself. Its Newtonian potential has the pure $`1/r`$ form, but the cosmological constant, dark energy, adds a repulsion that grows with distance and drives an exponential expansion in time, weakening the effective attraction between very distant bodies.

**The electromagnetic force, the exception.** An Abelian theory based on $`U(1)`$: Maxwell's equations are linear, the photon carries no charge and does not interact with itself, and in vacuum its potential is a pure $`1/r`$ with no exponential component. It gains an exponential only inside matter, in plasmas and superconductors.

So the property that the strong force, the weak force, and gravity share, and electromagnetism lacks, is nonlinearity: self-interaction, together with an exponential component. Electromagnetism is the only linear son.


## Prompt 15

**Zvi:** And which of the four sons of the Haggadah is the electromagnetic force?

**Claude:**

A playful answer, with reasons.
- **The simple son** is electromagnetism. His equations are linear, he does not talk to himself, and his voice carries to infinity unchanged. He is also the son we understand best: quantum electrodynamics is the most precisely tested theory in physics.
- **The wicked son**, who refuses to take part, is gravity: he will not sit at the table of unification. Yet he is the one who holds the whole household together, and through dark energy, the one who will eventually send the distant guests away.
- **The wise son** is the strong force. He asks the right questions, and his answers are subtle: free at short distances and confined at long ones.
- **The son who does not know how to ask** is the weak force. He speaks rarely and only at very short range, but without him the Sun would not shine, since the first step of the fusion of hydrogen in the Sun is a weak process.

The Haggadah gives each son a different answer, and physics does the same: each force needs its own theory, and the question of a single answer for all four remains open.
