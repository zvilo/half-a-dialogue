# Energy Conservation

*Dark Matter and Dark Energy — Energy Conservation in a Dark World*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is a conservative field? State the conditions in terms of the curl and the potential.

**Claude:**

A force field $`\mathbf F(\mathbf x)`$ (independent of time) is **conservative** if the work it does along a path depends only on the endpoints. Equivalent conditions, on a simply connected region:
1. **Path independence:** $`\int_\gamma\mathbf F\cdot d\mathbf x`$ depends only on the endpoints of $`\gamma`$.
2. **Zero circulation:** $`\oint\mathbf F\cdot d\mathbf x=0`$ for every closed loop.
3. **A potential exists:** $`\mathbf F=-\nabla U`$ for some scalar function $`U`$ (the potential energy).
4. **Zero curl:** $`\nabla\times\mathbf F=0`$.

Conditions 1–3 are always equivalent. Condition 4 is equivalent to them **if the region is simply connected**. Counterexample: the field $`\mathbf F=\frac{(-y,x)}{x^2+y^2}`$ on the plane minus the origin has zero curl but circulation $`2\pi`$ around the origin.

**Energy conservation.** For a particle moving in a conservative field, $`E=\frac12mv^2+U(\mathbf x)`$ is constant, since $`\frac{dE}{dt}=m\mathbf v\cdot\dot{\mathbf v}+\nabla U\cdot\mathbf v=(\mathbf F+\nabla U)\cdot\mathbf v=0`$.

**An important subtlety for later.** The definition assumes $`\mathbf F`$ does **not depend explicitly on time**. A field can be curl-free at every instant, $`\mathbf F(\mathbf x,t)=-\nabla U(\mathbf x,t)`$, and still fail to conserve energy if $`U`$ changes with time.


## Prompt 2

**Zvi:** Is the gravitational field of two fixed masses conservative?

**Claude:**

Yes. Each mass $`M_i`$ at a fixed position $`\mathbf x_i`$ produces the field $`-\nabla U_i`$ with
```math
U_i(\mathbf x)=-\frac{GM_im}{|\mathbf x-\mathbf x_i|} .
```
By superposition, the total field is $`-\nabla U`$ with $`U=U_1+U_2`$, a single-valued potential (defined everywhere except at the two masses). Its curl is zero, and since $`U`$ doesn't depend on time, the energy $`E=\frac12mv^2+U`$ of a test body is conserved.

The region excluding two points is not simply connected in 2D, but in 3D removing points leaves it simply connected. Either way, the existence of a global potential settles the question: path integrals are path-independent.


## Prompt 3

**Zvi:** Now the masses move apart according to $`x_1=-2^{t}`$ and $`x_2=2^{t}`$. What is the gravitational potential energy at $`x=0`$ of a body with mass $`m`$ at time $`t`$? Is the field still conservative?

**Claude:**

Take two masses $`M`$ at $`x_1(t)=-2^t`$ and $`x_2(t)=2^t`$, and a body of mass $`m`$ at $`x=0`$.

**Potential energy at $`x=0`$:**
```math
U(0,t)=-\frac{GMm}{2^t}-\frac{GMm}{2^t}=-\frac{2GMm}{2^t}=-2GMm\,2^{-t}.
```
At $`t=0`$ it is $`-2GMm`$, and it rises toward $`0`$ as the masses recede.

**The force at $`x=0`$** is zero at all times, by symmetry: the two pulls cancel. So a body placed at rest at $`x=0`$ stays there.

**Is the field conservative?**
- **At each instant**, the field is the gradient of the instantaneous potential $`U(\mathbf x,t)`$ (in the Newtonian, instantaneous-action picture), so it is curl-free. In that sense it is "instantaneously conservative".
- **But it is not conservative in the energy sense.** $`U`$ depends explicitly on time, so the work done along a path depends on *when* you traverse it, and mechanical energy is not conserved. Formally,\
$`\displaystyle \frac{dE}{dt}=\frac{\partial U}{\partial t}\neq0 .`$

So the honest answer is: **curl-free at every moment, but not conservative**, because the potential is time-dependent.

![Left: two mirror-image exponential position curves and a flat line at zero. Right: potential energy rising from -2 to 0.](fig/cosmos-energy-conservation-p03-1.svg)

*Figure 1. The dialogue's thought experiment. The force on a body at x = 0 is zero at all times, yet its potential energy U = −2GMm·2⁻ᵗ rises towards zero: the field is time-dependent, so energy of the body alone is not conserved (∂U/∂t ≠ 0); the moving masses do the bookkeeping.*


## Prompt 4

**Zvi:** Is the energy of a body that stays at $`x=0`$ conserved? If not, where does the energy go?

**Claude:**

**No.** The body at $`x=0`$ has zero kinetic energy at all times (no force, no motion), while its potential energy increases:
```math
E(t)=U(0,t)=-2GMm\,2^{-t},\qquad \frac{dE}{dt}=2\ln2\;GMm\,2^{-t}>0 .
```
Over the whole motion, from $`t=0`$ to $`t\to\infty`$, the body's energy rises by $`2GMm`$.

**Where does the energy come from?** From **whatever moves the masses apart**. The masses are pulled toward the body (and toward each other) by gravity. To move them outward on the prescribed schedule $`x=\pm2^t`$, an external agent must do work against that attraction. Part of that work is exactly the increase in the body's potential energy: the gravitational binding between the body and the masses is "unbound".

**Including everything:** for the full system (masses, body and the external agent, or whatever drives the masses), energy is conserved. The paradox arises only because the masses' motion is **prescribed** rather than **dynamical**. A prescribed motion is an external, time-dependent constraint, and such systems generally don't conserve their own energy. If the masses instead moved freely under gravity (say, thrown apart fast enough to escape), their kinetic energy would decrease by exactly the amount the body's potential energy increases, and the total would stay constant.


## Prompt 5

**Zvi:** Noether's theorem connects the conservation of energy with symmetry under time translation. Which symmetry is broken in our example?

**Claude:**

**Time-translation symmetry.** Noether's theorem says: if the Lagrangian $`L(q,\dot q,t)`$ does not depend explicitly on $`t`$, then the energy
```math
E=\sum_i\dot q_i\frac{\partial L}{\partial\dot q_i}-L
```
is conserved. More precisely, $`\frac{dE}{dt}=-\frac{\partial L}{\partial t}`$.

**In our example**, the body's Lagrangian is
```math
L=\tfrac12m\dot x^2-U(x,t),\qquad U(x,t)=-\frac{GMm}{|x+2^t|}-\frac{GMm}{|x-2^t|},
```
which depends **explicitly on time** through the prescribed positions of the masses. Shifting the experiment in time ($`t\to t+\tau`$) changes the physics: starting at $`t=0`$ or at $`t=5`$ gives different forces, because the masses are elsewhere. **The symmetry is broken by the externally imposed motion.** Hence $`dE/dt=\partial U/\partial t\neq0`$.

**Restoring the symmetry.** Make the masses dynamical, part of the system with their own kinetic terms. The full Lagrangian then has no explicit time dependence, time-translation symmetry is restored, and total energy is conserved. This is a general lesson: **energy non-conservation signals a system that isn't closed**, one whose environment changes in time. That's the key to the cosmological questions that follow, where the "environment" is the expanding spacetime itself.


## Prompt 6

**Zvi:** Is energy conserved in an expanding universe? What happens to the energy of a photon whose wavelength is stretched by the expansion?

**Claude:**

In the usual sense, **no**, and the photon is the clearest example.

**The photon.** As the universe expands by a factor $`a`$, a photon's wavelength stretches proportionally: $`\lambda\propto a`$, so its energy $`E=hc/\lambda\propto a^{-1}`$. A CMB photon has lost about 99.9% of its energy since recombination ($`z\approx1100`$). The total energy of radiation in a comoving volume falls as $`a^{-1}`$, since the number of photons is conserved while each loses energy.

**Where does it go?** There's no universally accepted "where". The honest answer is that **there is no global energy-conservation law in an expanding universe**, because the expanding spacetime lacks **time-translation symmetry**. By Noether's theorem, no symmetry means no conserved energy. The expansion acts like the receding masses of our toy example: a time-dependent background.

**Two useful ways to talk about it:**
- **"Work done on the expansion":** for a comoving volume $`V\propto a^3`$ containing radiation with pressure $`p=\rho c^2/3`$, the first law $`dE=-p\,dV`$ holds exactly. The radiation loses energy as if it did work pushing the volume outward. This is the Friedmann fluid equation, $`\dot\rho=-3H(\rho+p/c^2)`$.
- **"Gravitational energy"** (with care): one can try to assign negative energy to the gravitational field so that the total is conserved. But in general relativity such assignments are coordinate-dependent pseudotensors, so this is bookkeeping, not a physical law.

**Local conservation does hold:** $`\nabla_\mu T^{\mu\nu}=0`$ (next questions). What fails is the passage from local to global.

![Three straight log-log lines: steep orange, less steep blue and flat violet.](fig/cosmos-energy-conservation-p06-1.svg)

*Figure 2. Energy densities against the scale factor. Matter is only diluted; radiation is diluted and each photon is redshifted, so it falls faster; the vacuum energy density stays constant, so the energy in a comoving volume grows. In general relativity there is no global energy conservation law for an expanding universe.*


## Prompt 7

**Zvi:** If the density of dark energy stays constant while the universe expands, where does the additional energy come from?

**Claude:**

The same mechanism, run backwards: **negative pressure**.

Dark energy (a cosmological constant) has pressure $`p=-\rho c^2`$. Apply the first law to a comoving volume $`V`$:
```math
dE=-p\,dV=+\rho c^2\,dV .
```
As the volume grows, the energy inside grows by exactly $`\rho c^2\,dV`$, which is what keeps $`\rho`$ constant: $`E=\rho c^2V`$ with $`\rho`$ fixed. The fluid equation confirms it: $`\dot\rho=-3H(\rho+p/c^2)=0`$ when $`p=-\rho c^2`$.

**So "where does it come from?"**
- In the local thermodynamic picture: from the work done by negative pressure. A positive-pressure gas *loses* energy when it expands, by pushing outward. A negative-pressure (tension) medium *gains* energy when stretched, like a stretched rubber band, though the analogy isn't perfect.
- In the global picture: nowhere, because global energy isn't conserved in an expanding universe. There is no time-translation symmetry, hence no Noether charge.

**How big is it?** Today dark energy is about $`68\%`$ of the total. Within a fixed comoving volume, its energy content has grown like $`a^3`$. The total amount of dark energy within our current horizon is enormous (of order $`10^{71}`$ J), and all of it "appeared" as space expanded.

Physicists differ in phrasing (some prefer to say "gravitational energy becomes more negative to compensate"), but the robust statement is: **local conservation holds exactly, and there is no meaningful global conservation law to violate.**


## Prompt 8

**Zvi:** How is the law of conservation of energy formulated in general relativity?

**Claude:**

In general relativity, energy conservation is **local**:
```math
\nabla_\mu T^{\mu\nu}=0 .
```
Here $`T^{\mu\nu}`$ is the stress–energy tensor of matter and fields, and $`\nabla_\mu`$ the covariant derivative. It follows automatically from Einstein's equations, because the Einstein tensor satisfies the Bianchi identity $`\nabla_\mu G^{\mu\nu}=0`$. Physically, energy and momentum can't appear or vanish at a point, and in a small freely falling laboratory they are conserved as in special relativity.

**Why there's no global law in general.** To turn a local conservation law into a global one, you integrate over space. With $`\nabla_\mu`$ instead of $`\partial_\mu`$, that requires a **Killing vector**, a symmetry of spacetime:
- If spacetime has a timelike Killing vector $`\xi^\nu`$ (it is static or stationary), then $`J^\mu=T^{\mu}{}_{\nu}\xi^\nu`$ satisfies $`\nabla_\mu J^\mu=0`$ and gives a conserved total energy. Examples: the **Komar mass** of a black hole, and energies in Schwarzschild or Kerr spacetimes.
- **Asymptotically flat** spacetimes have well-defined total energies at infinity: the **ADM energy** (at spatial infinity) and the **Bondi energy** (at null infinity). The Bondi energy *decreases* as gravitational waves carry energy away. That is how we know binary pulsars lose energy, and why the Hulse–Taylor binary spirals in.
- **Expanding FRW universes** have no timelike Killing vector, so no global energy conservation.

**Gravitational energy** is not localisable. By the equivalence principle, you can always choose a frame in which the gravitational field vanishes at a point. **Pseudotensors** (Einstein, Landau–Lifshitz) give conserved totals with ordinary derivatives, but depend on coordinates. Quasi-local definitions (Brown–York, Hawking mass) assign energy to finite regions, with various trade-offs.

So: **local conservation always; global conservation when spacetime has the right symmetry or asymptotics.** Our toy problem (moving masses) and the expanding universe both fail global conservation for the same reason: no time-translation symmetry.


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** Two layers: a toy universe (two masses receding as $`\pm2^t`$ with a test body between them) and the real expanding universe (redshifting photons, constant dark-energy density). The toy universe plays the role of a *controlled experiment*, where everything can be computed exactly.

**Discourse $`\mathcal D`$.** Classical mechanics (conservative fields, curl, potentials), Noether's theorem, cosmology (Friedmann's fluid equation, $`dE=-p\,dV`$) and general relativity ($`\nabla_\mu T^{\mu\nu}=0`$, Killing vectors, ADM and Bondi energies).

**Learner $`\mathcal L`$.** You, building an argument step by step: from a textbook definition, to a constructed counterexample, to its diagnosis through symmetry, to cosmology.

**Dynamics:**
- **The pedagogical design was excellent:** a *minimal model* (prompt 3) captured the essential physics of the cosmological puzzle before the cosmology appeared. The receding masses break time-translation symmetry exactly as the expanding universe does. Once the learner sees where the energy goes in the toy (to the agent moving the masses), the cosmological answer (there is no global bookkeeping without symmetry) feels natural rather than mysterious.
- **One subtle point was sharpened:** "curl-free" and "conservative" coincide only for time-independent fields. The toy problem lives exactly in the gap between them, and recognising this gap is the conceptual heart of the dialogue.
- **Noether's theorem (prompt 5) closed the triangle:** symmetry ↔ conservation, and broken symmetry ↔ non-conservation, in both the toy and the cosmos.
- **What could be added:** a quantitative cosmological counterpart of the toy computation, for example the energy lost by CMB photons in a comoving volume since recombination, against the energy gained by dark energy over the same period. That would let the learner compare numbers rather than only concepts, strengthening the $`\mathcal L`$–$`\mathcal U`$ edge.
