# The Rings of Saturn

*The Solar System — Enemies, a Love Story: The Rings of Saturn*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** In the universe of this discussion, what force acts on a body near the gap? Why does it look as if the empty arc repels the body, even though gravity only attracts?

**Claude:**

**Short answer.** The body is pushed away from the gap. Nothing repels it; it is pulled more strongly by the side of the ring that has no gap.

**The trick: a gap is a negative mass.** A ring with a gap is the sum of two rings:
- a complete uniform ring, whose forces cancel on every body, and
- a short arc of *negative* mass density $`-\lambda`$ placed exactly on the gap.

By the superposition principle, the force on the body is the force of the negative arc alone. A negative mass attracts with a negative sign, that is, it repels. Put the body at distance $`d`$ from the near edge of a gap of length $`\varepsilon`$, with the whole gap inside the half of the circle on the body's side ($`d+\varepsilon\le\pi`$). Then
```math
F=Gm\lambda\int_d^{d+\varepsilon}\frac{dx}{x^2}
=Gm\lambda\left(\frac1d-\frac1{d+\varepsilon}\right)
=\frac{Gm\lambda\,\varepsilon}{d\,(d+\varepsilon)},
```
directed away from the gap. Far from a short gap ($`d\gg\varepsilon`$), this is $`F\approx Gm\lambda\varepsilon/d^2`$: exactly Newton's law for a point mass $`-\lambda\varepsilon`$, with the sign reversed.

**Who feels it most.** The force grows like $`1/d`$ as the body approaches the edge of the gap, so the bodies at the edges are pushed hardest. The body at the point opposite the gap feels no force at all, because the two half-circles around it are equal.

**Why it looks like repulsion.** Each body is pulled by its neighbors on both sides. On the side of the gap, some of the "friends" are missing, so the other side wins. An observer who sees only the motion would say that the empty arc repels. This is a familiar idea in physics: in a semiconductor, a missing electron (a hole) behaves like a positive charge; and in cosmology, the Milky Way and its neighbors move away from a large underdense region of the universe, which Hoffman and his colleagues called the "dipole repeller". In all three cases the enemy is only the absence of friends.


## Prompt 2

**Zvi:** Now replace the circle by an infinite line with a uniform density of mass. Is this world in equilibrium? What force does a gap exert there, and what is different from the ring?

**Claude:**

**Equilibrium.** On an infinite line with uniform density $`\lambda`$, the force from the matter on one side of a body is
```math
Gm\lambda\int_s^\infty\frac{dx}{x^2}=\frac{Gm\lambda}{s},
```
where $`s`$ is the distance to the nearest neighbor (for bodies with spacing $`h`$, the sum is $`Gm\lambda\,\pi^2/(6h)`$). This is finite, and the two sides cancel. So the infinite line is a genuine equilibrium. This is not obvious: in a uniform *three-dimensional* universe, the pull of distant shells does not weaken with distance, the total force is not well defined, and Jeans had to use a trick (later called the "Jeans swindle") to talk about the equilibrium at all. On the line, the matter beyond distance $`R`$ contributes only $`Gm\lambda/R`$, which goes to zero.

**The gap.** The calculation of the previous answer holds without change:
```math
F=\frac{Gm\lambda\,\varepsilon}{d\,(d+\varepsilon)},
```
directed away from the gap, at every distance $`d`$.

**What is different on the ring.**
1. *A horizon.* On the ring, a body interacts only with the half-circle on each side, so the formula holds only while the gap is in the near half ($`d+\varepsilon\le\pi`$). The body opposite the gap feels nothing. On the line, every body feels the gap, however far.
2. *A finite world.* The ring has a finite mass, $`2\pi\lambda`$. The two edges of the gap move around the circle and meet at the antipode, so the whole ring can end as one body. On the line, the edges move away from each other forever, and the line breaks into infinitely many clumps.
3. *Scale.* A ring of radius $`R`$ looks like a line to a body that is close to the gap: when $`d\ll\pi R`$, the two answers agree. The ring is the line with its two ends glued together far away.


## Prompt 3

**Zvi:** In our world, gravity falls like $`1/r^2`$ because space has three dimensions. If space itself were one-dimensional, what would Newton's law look like, and what would the gap do?

**Claude:**

**Gauss's law decides.** The $`1/r^2`$ law is not an accident: the field lines of a point mass spread over a sphere whose area grows like $`r^2`$. In a space of $`n`$ dimensions, the "sphere" has area proportional to $`r^{n-1}`$, so the force falls like $`1/r^{n-1}`$. In one dimension the "sphere" is two points, the field lines do not spread at all, and the force does not depend on the distance:
```math
F=2\pi G_1\,m_1m_2\quad\text{toward the other mass,}
```
where $`G_1`$ is the constant of one-dimensional gravity. The potential grows linearly, $`\phi=2\pi G_1 m|x|`$, so nothing can ever escape. The same law describes infinite parallel sheets of matter in our three-dimensional space, and Rybicki used it in 1971 to solve exactly the statistical mechanics of a one-dimensional self-gravitating gas.

**The infinite line is no longer an equilibrium.** Each side of a body pulls with $`2\pi G_1 m\lambda\times(\text{length of that side})`$, which is infinite. The uniform infinite line is not well defined, just like the uniform three-dimensional universe.

**The ring is fine.** If the force acts along the shorter arc, each half-circle pulls with $`2\pi G_1 m\lambda\pi`$, and the two cancel. Now cut a gap of length $`\varepsilon`$ in the half on one side. The net force is
```math
F=2\pi G_1\,m\lambda\,\varepsilon,
```
away from the gap, *for every body*, however far it is, as long as the gap lies in its near half. In one-dimensional space, the gap pushes the whole ring equally: the "repulsion" does not fade with distance.

**The comparison.** The ring world uses three-dimensional gravity confined to a circle. There, the gap mostly affects its neighbors, and the ring responds locally: the edges move first. In true one-dimensional gravity, the ring would respond as a whole, with each half moving toward the antipode.


## Prompt 4

**Zvi:** Is the uniform ring stable? Where does the mass at the edges of the gap go?

**Claude:**

**The gap grows.** The bodies at the edges of the gap feel the largest force, so they move away from it. The gap becomes longer, the push grows, and the process feeds itself.

**The ring is unstable even without the gap.** Suppose a short stretch of the ring is slightly denser than the rest. It attracts its neighbors more than they attract each other, so they fall into it and the excess grows. This is the one-dimensional version of the instability that Jeans found for a uniform cloud of gas. In a gas, pressure resists the collapse on short scales; in the ring world there is no pressure and no rotation, so nothing resists it.

**Which scales grow fastest.** Displace the bodies by $`\xi=A\sin(kx)`$. The density changes by $`\delta\lambda=-\lambda\,\partial\xi/\partial x`$, and integrating the $`1/d^2`$ force over the perturbation, softened at a short distance $`s`$, gives
```math
\ddot\xi\approx 2G\lambda\,k^2\ln\!\left(\frac{1}{ks}\right)\xi\qquad(ks\ll1).
```
The perturbation grows at the rate $`\gamma\approx k\sqrt{2G\lambda\ln(1/ks)}`$, which increases with $`k`$. So the shortest scales grow fastest: the ring first breaks into many small clumps, which then merge.

**Where the mass goes.** The edges of the gap push into the mass ahead of them, so two dense rims form and move around the circle toward the antipode, sweeping up the clumps on the way. By symmetry, they should meet at the point opposite the gap. If colliding bodies stick together, the ring should end as a single body there. The next prompt tests this prediction.


## Prompt 5

**Zvi:** Can you write a program that simulates the ring world: $`N`$ bodies on a circle that attract each other along the circle and merge when they collide? What happens to the ring?

**Claude:**

Yes. Here is a direct $`N`$-body simulation of the ring world.

**The model.**
- $`N`$ equal bodies with total mass $`1`$ are placed evenly on the circle ($`G=1`$, so $`\lambda=1/2\pi`$).
- The bodies within $`0.15`$ radians of the angle $`0`$ are removed: a gap of $`0.3`$ radians.
- Two bodies attract each other with $`Gm_im_j/d^2`$, where $`d`$ is the length of the shorter arc between them, directed along that arc. To avoid the infinite force at contact, the force is softened to $`1/(d^2+s^2)`$ with $`s`$ half the initial spacing.
- When two neighbors would come closer than a fifth of the spacing during the next time step, they collide and merge, conserving mass and momentum.
- The equations are integrated with the leapfrog method.

```python
import numpy as np

TWO_PI = 2 * np.pi

def wrap(d):
    """Angle difference in [-pi, pi)."""
    return (d + np.pi) % TWO_PI - np.pi

def simulate(N=600, gap=0.3, T=10.0, dt=1e-3, soft_frac=0.5, merge_frac=0.2,
             G=1.0, M=1.0, record_every=10):
    h = TWO_PI / N
    theta = -np.pi + h * (np.arange(N) + 0.5)        # evenly spaced bodies
    if gap > 0:
        theta = theta[np.abs(theta) > gap / 2]       # the gap, centred at angle 0
    m = np.full(theta.size, M / N)
    v = np.zeros(theta.size)
    ids = np.arange(theta.size)
    s, delta = soft_frac * h, merge_frac * h

    def accel(th, m):
        d = wrap(th[None, :] - th[:, None])          # arc from body i to body j
        sgn = np.sign(d) * (np.abs(d) < np.pi - 1e-9)  # an antipodal body exerts no force
        return G * np.sum(m[None, :] * sgn / (d * d + s * s), axis=1)

    a = accel(theta, m)
    times, snaps = [], []
    for k in range(int(round(T / dt)) + 1):
        if k % record_every == 0:
            times.append(k * dt); snaps.append((ids.copy(), theta.copy(), m.copy(), v.copy()))
        v += 0.5 * dt * a                             # half kick
        order = np.argsort(theta)
        theta, v, m, ids = theta[order], v[order], m[order], ids[order]
        while theta.size > 1:                         # collisions merge neighbours
            g = (np.roll(theta, -1) - theta) % TWO_PI
            g_next = g + dt * (np.roll(v, -1) - v)
            hit = np.where(g_next < delta)[0]
            if theta.size == 2: hit = hit[:1]
            if hit.size == 0: break
            i = hit[np.argmin(g_next[hit])]; j = (i + 1) % theta.size
            mt = m[i] + m[j]
            theta[i] = wrap(theta[i] + m[j] / mt * g[i])          # centre of mass
            v[i] = (m[i] * v[i] + m[j] * v[j]) / mt               # momentum conserved
            ids[i] = ids[i] if m[i] >= m[j] else ids[j]; m[i] = mt
            theta, v, m, ids = (np.delete(x, j) for x in (theta, v, m, ids))
            order = np.argsort(theta)
            theta, v, m, ids = theta[order], v[order], m[order], ids[order]
        theta = wrap(theta + dt * v)                  # drift
        a = accel(theta, m)
        v += 0.5 * dt * a                             # half kick
    return np.array(times), snaps

times, snaps = simulate()
```

**What happens.** Time is measured in units of $`1/\sqrt{G\lambda}=\sqrt{2\pi}\approx2.5`$, the natural time scale of the ring. With $`N=600`$ (572 bodies after the gap is cut):

| time ($`1/\sqrt{G\lambda}`$) | bodies | heaviest body | largest empty arc (rad) |
|---|---|---|---|
| 0 | 572 | 0.002 | 0.30 |
| 0.1 | 516 | 0.035 | 0.70 |
| 0.2 | 91 | 0.075 | 1.14 |
| 0.4 | 18 | 0.158 | 1.92 |
| 0.8 | 5 | 0.275 | 3.29 |
| 1.94 | 1 | 0.953 | — |

The gap more than doubles in the first 0.1 time units. The ring then breaks into many small clumps, the clumps merge into larger ones, and at $`t\approx1.94`$ the last two bodies collide. All the mass that was left after cutting the gap ($`572/600\approx0.953`$) is in a single body, a moon, at the angle $`\pi`$, exactly opposite the gap.

**Checks.** The total momentum must stay zero; in a first version it drifted, which exposed an error (two bodies at exactly opposite points pulled each other in the same direction; the fix is that an antipodal body exerts no force). In another version, fast bodies passed through each other within one time step; the program now predicts collisions before each step. After these fixes, the result is robust: with $`N=1200`$ and half the time step, the moon forms at $`t=1.97`$; with double softening, at $`1.87`$; with a four times smaller collision distance, at $`1.94`$; always opposite the gap, and the total momentum stays below $`10^{-12}`$.

![Tree of merging paths: bodies spread from 0 to 2π at the top merge downward into two thick branches that meet at π near time 1.94.](fig/solar-saturn-rings-p05-1.svg)

*Figure 1. The paths of the bodies in the simulated ring world (600 bodies, a gap of 0.3 radians). The angle is measured from the center of the gap, so the gap sits at both edges, and time runs downward; a line thickens as its body gains mass. The ring breaks into clumps that merge, and at time 1.94 the last two bodies collide into one moon at angle π, opposite the gap.*


## Prompt 6

**Zvi:** In the simulation, the ring ends as a single moon exactly opposite the gap. Why there?

**Claude:**

**Symmetry.** The initial state is symmetric under the reflection $`\theta\mapsto-\theta`$, which maps the gap to itself. Newton's equations preserve this symmetry, so the ring stays symmetric for all time, and a single final body must sit at a point that the reflection maps to itself: either at $`0`$, the center of the gap, or at $`\pi`$, the point opposite it. The gap pushes the mass away from $`0`$, and $`\pi`$ is the only point on which the gap exerts no force. The two rims of the gap move toward $`\pi`$ from both sides and meet there.

**A ring without a gap.** A perfectly uniform ring is an equilibrium, but an unstable one. I ran it twice: once with the bodies exactly evenly spaced (the only perturbations are rounding errors) and once with random displacements of one millionth of the spacing. Both rings collapsed into a single moon, after about $`4.1`$ and $`5.2`$ time units, at places that have nothing to do with any feature of the initial ring. With a gap, the collapse took between $`1.9`$ and $`2.2`$ time units in all the runs.

So the gap does not cause the collapse; the ring would collapse anyway. The gap speeds the collapse up by a factor of about two, and it decides where the moon is born.


## Prompt 7

**Zvi:** Let us travel across the rings of Saturn, from the clouds of the planet outward. What do we meet on the way?

**Claude:**

Here is the journey, from the clouds outward. Distances are from the center of Saturn, whose equatorial radius is $`R_S=60{,}268`$ km. The boundaries are rounded; different studies place them slightly differently.

| region | distance (km) | distance ($`R_S`$) | what we meet |
|---|---|---|---|
| empty zone | 60,300–66,900 | 1.00–1.11 | almost nothing: the region where Cassini dived in 2017 |
| D ring | 66,900–74,500 | 1.11–1.24 | faint, dusty, almost transparent |
| C ring | 74,500–92,000 | 1.24–1.53 | dark, semi-transparent, with narrow ringlets and small gaps |
| B ring | 92,000–117,500 | 1.53–1.95 | the brightest and most massive ring, opaque in places |
| Cassini Division | 117,500–122,200 | 1.95–2.03 | a 4,700-km "division" that is not empty, only thinner |
| A ring | 122,200–136,800 | 2.03–2.27 | the Encke gap (Pan) and the Keeler gap (Daphnis) near its outer edge |
| F ring | about 140,200 | 2.33 | a narrow, braided, clumpy ring between Prometheus and Pandora |
| G ring | about 166,000–175,000 | 2.75–2.90 | faint dust with a bright arc |
| E ring | about 180,000–480,000 | 3–8 | a broad haze of ice grains from the geysers of Enceladus |

**Four things to notice on the way.**
1. *The particles.* The main rings are made almost entirely of water ice, in pieces from centimeters to several meters. Their total mass, measured by Cassini in 2017, is about $`1.5\times10^{19}`$ kg, roughly 40% of the mass of the moon Mimas.
2. *The rings are not uniform.* The B ring alone contains structure on every scale, from hundreds of kilometers down to the limit of resolution.
3. *The sharp edges are made by moons.* The outer edge of the B ring is held by a resonance with Mimas: B-ring particles there orbit Saturn exactly twice for each orbit of Mimas. The outer edge of the A ring is held by a similar resonance with the co-orbital moons Janus and Epimetheus.
4. *The tour crosses the Roche limit.* The main rings lie inside it, and the first moons appear just outside: Atlas, Prometheus, Pandora, Janus, Epimetheus. We will come back to this.


## Prompt 8

**Zvi:** The main rings are tens of thousands of kilometers wide, but only tens of meters thick. Why are they so thin and so flat?

**Claude:**

**Why a disk.** Imagine a cloud of icy particles orbiting Saturn in all directions. When two particles collide, they lose energy (ice collisions are inelastic), but the total angular momentum around the axis of Saturn does not change. For a fixed angular momentum, the state with the least energy is a flat disk of circular orbits around that axis. Collisions drive the cloud toward this state: the motion perpendicular to the disk, which carries no angular momentum around the axis, is damped first.

**Why in the equatorial plane.** Saturn is flattened by its rotation, and its gravity makes inclined orbits precess at rates that depend on the distance. Collisions between particles on orbits that precess at different rates damp the inclinations, so the disk settles into the equatorial plane of the planet.

**Why so thin.** The thickness of a ring is roughly the distance a particle can move vertically during one orbit:
```math
h\sim\frac{c}{\Omega},
```
where $`c`$ is the random velocity of the particles and $`\Omega`$ the orbital frequency. Collisions keep $`c`$ at millimeters per second. With $`c=2`$ mm/s, this gives about 7 m in the C ring ($`1.3R_S`$) and 14 m in the A ring ($`2R_S`$), in line with the local thickness of about ten meters inferred from Cassini observations.

**A scale model.** The main rings are about 70,000 km wide and about 10 m thick, a ratio of about $`1.4\times10^{-7}`$. If we scaled them down to the thickness of a sheet of paper (0.1 mm), they would be about 700 m wide. (Some features stand higher: at the equinox of 2009, Cassini saw shadows cast by structures up to a few kilometers tall at the outer edge of the B ring, raised by the moons.)


## Prompt 9

**Zvi:** Could a spacecraft fly through the rings? Has any spacecraft crossed them?

**Claude:**

**Flying across the main rings: no.** A spacecraft that crosses the ring plane moves at tens of kilometers per second relative to the particles. At 30 km/s, a 1-cm ice grain (0.5 g) carries about $`2\times10^5`$ J, the energy of about 50 g of TNT; even a 1-mm grain carries about 200 J. The B ring is opaque, and even the "thin" C ring and Cassini Division have optical depths of about 0.1, which means that a spacecraft crossing them would hit many particles. No spacecraft has crossed the main rings.

**Crossings that did happen.** Every spacecraft that visited Saturn crossed the plane of the rings, but always where the rings are faint:
- *Pioneer 11* (1979) crossed outside the main rings, and on the way discovered the F ring.
- *Voyager 2* (1981) crossed near the faint G ring, and its instruments recorded the impacts of thousands of tiny dust grains.
- *Cassini* (2004) entered orbit by crossing the ring plane through the gap between the F and G rings, with its large antenna turned forward as a shield.
- *Cassini's Grand Finale* (April–September 2017): in 22 orbits, Cassini dived through the narrow region between the top of the atmosphere and the innermost faint rings, at about 34 km/s relative to Saturn. On these orbits it measured the gravity of the rings, and hence their mass, and sampled ring material falling toward the planet. On September 15, 2017, it plunged into Saturn.

**Traversing the rings slowly.** There is a gentler way, at least in principle. A particle in the rings moves at 17–24 km/s around Saturn, but relative to its neighbors it moves at only millimeters per second. A spacecraft placed on a circular orbit in the ring plane would move *with* the particles; the shear across a 10-m spacecraft is only about 3 mm/s. If it then spiraled slowly inward, keeping its orbit nearly circular, the collisions would be as gentle as bumping into snowballs. At a radial speed of 1 m/s, the trip across the 70,000 km of the main rings would take about two years. This is a thought experiment, not a plan: entering such an orbit and steering through an opaque ring are not solved problems.


## Prompt 10

**Zvi:** Which part of the rings of Saturn, or of the rings of the other planets, is most like the universe of this discussion?

**Claude:**

**Narrow rings.** The ring world of this discussion is a one-dimensional ring, and the closest things in nature are the narrow rings, which are much longer than they are wide.

**The F ring.** At 140,200 km, just outside the A ring, the F ring has a narrow bright core surrounded by fainter strands. It lies close to the Roche limit for ice, where clumping and tearing apart compete, and it is full of clumps that form and dissolve. Its shepherd moon Prometheus approaches it once per orbit and pulls out streamers of material, leaving channels in the ring; Murray and his colleagues compared Cassini images with numerical simulations and showed how Prometheus creates these structures.

**Neptune's ring arcs.** The outer ring of Neptune, the Adams ring, is not uniform: most of its material is gathered in a few bright arcs (named Liberté, Égalité, Fraternité, and Courage). These are clumps in a narrow ring, as in the simulation, but they have a different origin. Namouni and Porco showed that they are held in place by a resonance with the moon Galatea, which traps the material in a set of stable sites along the ring.

**Narrow ringlets.** Uranus has a family of narrow rings, and the C ring and Cassini Division of Saturn contain narrow ringlets inside gaps. Their sharp edges are kept by moons and resonances, not by self-gravity.

**The difference.** In the ring world, clumps form by self-gravity along the ring, and nothing opposes it. In real narrow rings, clumps form and dissolve under the competition between self-gravity, the tide of the planet, and the pull of nearby moons. The F ring, sitting at the Roche limit, is the place where the ring world comes closest to being true.


## Prompt 11

**Zvi:** In the simulation, the ring became a moon. Why have the rings of Saturn remained a ring?

**Claude:**

The ring world lacks two things that the rings of Saturn have: the tide of Saturn and the rotation of the rings.

**The Roche limit.** A clump of ring particles is held together by its own gravity, but Saturn pulls harder on its near side than on its far side. Close to the planet, this tidal stretching wins. For a fluid body of density $`\rho_m`$ near a planet of radius $`R`$ and density $`\rho_P`$, the classical Roche limit is
```math
d_{\mathrm{Roche}}\approx2.44\,R\left(\frac{\rho_P}{\rho_m}\right)^{1/3}.
```
For Saturn, $`\rho_P=687`$ kg/m³; for solid ice, $`\rho_m\approx917`$ kg/m³, which gives $`d_{\mathrm{Roche}}\approx2.22R_S\approx133{,}600`$ km, inside the outer A ring. The main rings extend to $`2.27R_S`$, so they lie almost entirely inside the limit. A simpler test makes the same point: two touching icy particles stay together only if they fit inside the region where their mutual gravity beats the tide (their Hill sphere), and for solid ice this happens only near the outer edge of the A ring.

**Rotation.** In a rotating disk, a particle pulled toward a clump does not simply fall into it; conservation of angular momentum makes it oscillate around its orbit at the epicyclic frequency $`\kappa`$, and the faster inner particles shear any clump along the orbit. Toomre showed that a disk with random velocities $`\sigma`$ and surface density $`\Sigma`$ is stable when
```math
Q=\frac{\sigma\kappa}{3.36\,G\Sigma}>1 .
```
The ring world has $`\kappa=0`$ and $`\sigma=0`$, so $`Q=0`$ and every scale collapses.

**Self-gravity is still there.** In the A and B rings, the particles do gather into elongated, tilted clumps called self-gravity wakes, reproduced in Salo's simulations of 1992. But the tide and the shear tear them apart as fast as they form. Inside the Roche limit, every moon is a moon that fails. Moons form only outside it.


## Prompt 12

**Zvi:** Back to the simulation. Suppose we see a single snapshot of the ring world. Can the width of the gap and the size of the largest body tell us how much time has passed since the gap formed?

**Claude:**

Yes, and the simulation provides two clocks. I ran it twice, with initial gaps of 0.3 and 0.1 radians, and recorded the width of the gap and the mass of the heaviest body (as a fraction of the original ring).

| time ($`1/\sqrt{G\lambda}`$) | gap 0.3: width (rad) | gap 0.3: heaviest | gap 0.1: width (rad) | gap 0.1: heaviest |
|---|---|---|---|---|
| 0 | 0.30 | 0.002 | 0.12 | 0.002 |
| 0.1 | 0.70 | 0.035 | 0.48 | 0.033 |
| 0.2 | 1.14 | 0.075 | 0.90 | 0.072 |
| 0.4 | 1.92 | 0.158 | 1.64 | 0.150 |
| 0.8 | 3.29 | 0.275 | 2.98 | 0.313 |
| 1.94 | one moon | 0.953 | 5.1 | 0.502 |
| 2.22 | — | — | one moon | 0.983 |

**The gap clock.** The gap widens at an almost constant rate, about 4 radians per time unit at first, and the *growth* of the gap is nearly the same for both runs: at $`t=0.4`$ it has grown by 1.62 and 1.52 radians. So the width of the gap minus its initial width measures the time since the gap formed. The clock keeps running until the end and speeds up as the rims approach the antipode.

**The moon clock.** The heaviest body grows at nearly the same rate in both runs, about $`0.35`$–$`0.4`$ of the ring per time unit at first. This clock does not depend on the gap at all: it measures the time since the ring began to clump, which here is the moment the gap was cut. After $`t\approx0.8`$ it becomes a staircase, jumping only when large clumps merge, so it is precise early and coarse late.

**Is the rate physical?** The rate of the gap clock could have depended on the numerical details. It does not, much: at $`t=0.1`$ the width is 0.66, 0.70, and 0.74 radians with $`N=300`$, 600, and 1200 bodies, and 0.67 with double softening. I do not have a derivation of the constant rate; the rims sweep up mass as they move, which keeps them from accelerating freely, but this is an observation from the simulation, not a theorem.

**Two clocks, two events.** In this simulation, both clocks started together. In a ring that had been clumping for a while before the gap opened, the moon clock would read more than the gap clock, and the difference would date the gap.

![Two panels: gap width rising almost linearly from near zero to 2π for two runs, and heaviest-body mass rising in steps from 0 to about 1.](fig/solar-saturn-rings-p12-1.svg)

*Figure 2. Two clocks in the ring world. (a) The width of the gap grows at an almost constant rate, and its growth hardly depends on the initial width (0.3 or 0.1 radians). (b) The mass of the heaviest body grows at nearly the same rate in both runs, first smoothly and then in steps as large clumps merge, until a single moon holds the whole ring. Time is in units of 1/√(Gλ).*


## Prompt 13

**Zvi:** In the rings of Saturn, small moons keep gaps open: Pan in the Encke gap and Daphnis in the Keeler gap. How does the width of a gap depend on the size of its moon?

**Claude:**

**The mechanism.** A small moon inside the ring pushes the ring particles away from its orbit: each time a particle passes the moon, the moon's gravity gives its orbit a small kick, and collisions convert the kick into a drift away from the moon. Viscosity (collisions between particles) spreads the ring back into the gap. The edge of the gap is where the two balance.

**The balance.** Following Goldreich and Tremaine and Lissauer, Shu, and Cuzzi, the torque that a moon of mass ratio $`\mu=m/M_S`$ exerts on the ring beyond a distance $`x`$ from its orbit is about
```math
T\approx0.4\,\mu^2\Sigma a^4\Omega^2\left(\frac{a}{x}\right)^3,
```
where $`a`$ is the orbital radius, $`\Omega`$ the orbital frequency, and $`\Sigma`$ the surface density of the ring. The viscous flux of angular momentum is $`3\pi\nu\Sigma a^2\Omega`$. Setting them equal gives the half-width of the gap:
```math
x^3=\frac{0.4\,\mu^2a^5\Omega}{3\pi\nu},
\qquad\text{so}\qquad
w=2x\propto\mu^{2/3}\nu^{-1/3}.
```
For moons of equal density, $`\mu\propto R^3`$, so **the width of the gap grows like the square of the radius of the moon**.

**Pan and Daphnis.** Lissauer, Shu, and Cuzzi used this idea in 1981 to predict that a moonlet sits in the Encke gap, and Showalter found Pan in Voyager images ten years later.

| | mass (kg) | gap width (km) | half-width in Hill radii | implied viscosity |
|---|---|---|---|---|
| Pan, Encke gap | $`4.95\times10^{15}`$ | 325 | 8.5 | 40 cm²/s |
| Daphnis, Keeler gap | $`7.7\times10^{13}`$ | 42 | 4.3 | 5 cm²/s |

Pan's gap implies a viscosity of tens of square centimeters per second, the order of magnitude that is usually inferred for the A ring. But the simple law is not perfect: at equal viscosity, the masses predict a width ratio of 16, while the observed ratio is about 8. Either the viscosity near the outer edge of the A ring is lower, or the theory, which assumes that the gap is much wider than the moon's sphere of influence (its Hill radius), is stretched for Daphnis.

**Too small for a gap.** The same balance gives a minimum size. Requiring the half-width to exceed about two Hill radii, with a viscosity of 40–100 cm²/s, gives a minimum radius of about 3–4 km. Smaller moonlets cannot clear a full gap; they leave only two short, partial gaps, shaped like a propeller. Tiscareno and his colleagues found such "propellers" in Cassini images of the A ring, made by moonlets about 100 m across.


## Prompt 14

**Zvi:** Can a gap and its moon serve as a clock? How long does it take a moon to open its gap, and how long would the gap take to close without the moon?

**Claude:**

**How long to open.** A particle at distance $`x`$ from the moon drifts away at a speed of about
```math
\frac{dx}{dt}\approx\frac{1.2}{\pi}\,\mu^2a\Omega\left(\frac{a}{x}\right)^4 ,
```
so the time to clear a gap of half-width $`x`$ is about $`x/(dx/dt)`$. For Pan, this is about $`2\times10^4`$ years; for Daphnis, about $`3\times10^3`$ years.

**How long to close.** Without the moon, viscosity would fill the gap in about $`x^2/\nu`$: about $`2\times10^5`$ years for the Encke gap and $`3\times10^4`$ years for the Keeler gap.

**What kind of clock this is.** These two times are not independent: the width of the gap is set by their balance. After about $`10^4`$–$`10^5`$ years, a gap forgets how it began and settles to the width that its moon and the viscosity dictate. So a gap in Saturn's rings is a clock that keeps resetting. Its width tells us the mass of the moon and the viscosity of the ring, not the age of the ring.

**Comparison with the ring world.** In the ring world, nothing closes the gap, so it grows until the ring has become a moon, and its width measures the time since it formed. In Saturn's rings, the moon in the middle of the gap is pushed equally from both sides, so it does not move, and the gap stays in a steady state. To measure longer times, we need a clock that does not reset: a moon that is pushed from one side only. That is the next prompt.


## Prompt 15

**Zvi:** The rings push the small moons just outside them outward. Can the distances of these moons from the edge of the rings, and their sizes, tell us the age of the rings?

**Claude:**

**The migration clock.** A moon just outside the rings is pushed by the ring from one side only, so it moves outward, while the edge of the ring is pushed inward. Take Prometheus, which orbits 2,610 km outside the edge of the A ring. With the torque formula of the previous answers, a mass of $`1.6\times10^{17}`$ kg, and a surface density of about 400 kg/m² for the outer A ring, the torque is about $`10^{13}`$ N m, and Prometheus moves outward at about 0.24 m per year. Dividing its distance from the edge by this speed gives about $`10^7`$ years. Because the torque grows as the moon approaches the edge (like $`x^{-3}`$), integrating backward gives a shorter time: Prometheus was at the edge of the ring about 3 million years ago.

**The short-time-scale problem.** Goldreich and Tremaine noticed this problem in 1982: the small moons near the rings could not have been migrating for the age of the solar system. There are three ways out: the moons are young; the torques are weaker than the simple formula suggests (the surface density and the coefficient are uncertain); or the migration does not proceed smoothly. Prometheus and its neighbor Pandora interact through resonances, and Poulet and Sicardy showed that their motion is chaotic, so a simple backward integration of one moon is not reliable.

**The size clock.** Charnoz, Salmon, and Crida simulated the rings as they spread beyond the Roche limit. Material that crosses the limit gathers into moonlets, the moonlets migrate outward and merge, and the model reproduces Atlas, Prometheus, Pandora, Janus, and Epimetheus, formed within roughly the last 10 million years. In this picture, a moon farther from the edge is older and has had more time to grow, so masses increase with distance. Crida and Charnoz later showed that the same process explains the mass–distance relation of the regular moons of Saturn, Uranus, and Neptune.

**Back to the simulation.** This is the same pair of clocks we found in the ring world: the distance that the material has traveled (the gap there, the distance from the edge here) and the mass that has gathered into the largest body.


## Prompt 16

**Zvi:** So are the rings of Saturn young or old?

**Claude:**

The question is open, and the best evidence points in two directions.

**Evidence that the rings are young.**
- *Mass.* In the Grand Finale, Cassini measured the gravity of the rings. Iess and his colleagues found a mass of about $`1.5\times10^{19}`$ kg, about 40% of the mass of Mimas, and concluded that such light rings are probably between 10 and 100 million years old.
- *Cleanliness.* The rings are more than 95% water ice, yet a steady rain of dark micrometeoroids falls on them. Kempf and his colleagues measured this rain with Cassini's dust analyzer and concluded that the rings cannot have been exposed to it for more than a few hundred million years.
- *Moons.* The migration clock of the previous answer gives a few million years for the small moons near the edge.

**Evidence that the rings may be old.**
- Crida and his colleagues argued that the evidence for young rings is not conclusive: a massive ring spreads quickly when it is young and slowly when it is old, so a light ring today can be ancient, and processes that remove or hide the pollution were not fully included.
- Hyodo, Genda, and Madeira simulated the impacts of micrometeoroids at ring speeds and found that most of the impactor vaporizes and leaves the rings instead of sticking to the ice. If so, the rings can stay clean, and look young, for billions of years.

**What the clocks tell us.** Each clock measures the time since its own reset. The gaps reset in $`10^4`$–$`10^5`$ years. The small moons near the edge suggest millions of years, but they may be younger than the rings. Pollution measures the time since the ice was last clean, if pollution sticks. So the answer depends on which clock we trust, and the rings of Saturn may be old rings with young moons and young gaps. As in the ring world, nothing here repels anything; but the rings, their gaps, and their moons keep pushing each other apart.
