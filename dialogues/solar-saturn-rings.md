# How a Ring Becomes a Moon

*The Solar System — Enemies, a Love Story: How a Ring Becomes a Moon*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I think that if a gap forms in the rings, they will turn into a moon. In the riddle, the gap pushes the mass at its edges away, so the gap grows. Where does the mass go?

**Claude:**

Your conjecture is a natural continuation of the riddle, and in the universe of the riddle I think it is right. Here is the argument.

**The gap grows.** From the solution of the riddle, a body at distance $`d`$ from a gap of length $`\varepsilon`$ feels a force of about
```math
F\approx\frac{Gm\lambda\,\varepsilon}{d^2}
```
directed away from the gap. The bodies at the edges of the gap are the closest to it, so they are pushed hardest. They move away from the gap, the gap becomes longer, the force grows, and the process feeds itself.

**The uniform ring is unstable anyway.** The gap is only one perturbation. Suppose the density is slightly higher in some short stretch of the ring. That stretch attracts its neighbors more than they attract each other, so they fall into it and the excess grows. This is the one-dimensional version of the gravitational instability that Jeans found for a uniform cloud of gas. In a gas, pressure resists the collapse on short scales; in the universe of the riddle there is no pressure and no rotation, so nothing resists it on any scale.

**Where does the mass go?** The edges of the gap are pushed away from it, and they push into the mass ahead of them. So two dense "rims" form on the two sides of the gap and move toward each other around the far side of the circle. Meanwhile, the small clumps that form everywhere fall into each other. By symmetry, the two halves of the ring should meet at the point opposite the gap, the only point where the gap exerts no force. If colliding bodies stick together, I would expect the ring to end as a single body, a moon, opposite the gap.

This is a prediction, not a proof. The best way to test it is to simulate the ring, which is the subject of the next prompt. And the rings of Saturn are a different universe: they rotate, and they live in the tidal field of the planet. We will need to come back to that.


## Prompt 2

**Zvi:** Can you write a program that simulates the universe of the riddle: $`N`$ bodies on a circle that attract each other along the circle, with a gap, where two bodies merge when they collide? What happens to the ring?

**Claude:**

Yes. Here is a direct $`N`$-body simulation of the universe of the riddle.

**The model.**
- $`N`$ equal bodies with total mass $`1`$ are placed evenly on the circle ($`G=1`$, so $`\lambda=1/2\pi`$).
- The bodies within $`0.15`$ radians of the angle $`0`$ are removed: a gap of $`0.3`$ radians.
- Two bodies attract each other with $`G m_i m_j/d^2`$, where $`d`$ is the length of the shorter arc between them, directed along that arc. To avoid the infinite force at contact, the force is softened to $`1/(d^2+s^2)`$ with $`s`$ half the initial spacing.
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

The gap more than doubles in the first 0.1 time units, as the riddle predicts. The ring then breaks into many small clumps, the clumps merge into larger ones, and at $`t\approx1.94`$ the last two bodies collide. All the mass that was left after cutting the gap ($`572/600\approx0.953`$) is in a single body, a moon, at the angle $`\pi`$, exactly opposite the gap. So your conjecture holds in this universe: the gap turns the ring into a moon.

![Tree of merging paths: bodies spread from 0 to 2π at the top merge downward into two thick branches that meet at π near time 1.94.](fig/solar-saturn-rings-p02-1.svg)

*Figure 1. The paths of the bodies in the simulated universe of the riddle (600 bodies, a gap of 0.3 radians). The angle is measured from the center of the gap, so the gap sits at both edges, and time runs downward; a line thickens as its body gains mass. The ring breaks into clumps that merge, and at time 1.94 the last two bodies collide into one moon at angle π, opposite the gap.*


## Prompt 3

**Zvi:** In the simulation, the moon forms exactly opposite the gap. Why there? And what happens to a ring without a gap?

**Claude:**

**Why opposite the gap.** The initial state is symmetric under the reflection $`\theta\mapsto-\theta`$, which maps the gap to itself. Newton's equations preserve this symmetry, so the mass distribution stays symmetric for all time, and the final single body must sit at a point that the reflection maps to itself: either at $`0`$, the center of the gap, or at $`\pi`$, the point opposite it. The gap pushes the mass away from $`0`$ (that is the solution of the riddle), and the point $`\pi`$ is the only point on which the gap exerts no force. The two rims of the gap move around the circle toward $`\pi`$ from both sides and meet there. That is where the moon forms.

**A ring without a gap.** A perfectly uniform ring is an equilibrium, but an unstable one. I ran it twice: once with the bodies exactly evenly spaced (the only perturbations are the rounding errors of the computer) and once with random displacements of one millionth of the spacing. Both rings collapsed into a single moon, after about $`4.1`$ and $`5.2`$ time units, at places that have nothing to do with any feature of the initial ring. With a gap, the collapse took between $`1.9`$ and $`2.2`$ time units in all the runs.

So the gap does not cause the collapse; the ring would collapse anyway. The gap speeds the collapse up by a factor of about two, and it decides where the moon is born.

**Why small clumps form first.** A rough linear analysis shows why the ring breaks into many small clumps before it forms one moon. Displace the bodies by $`\xi=A\sin(kx)`$. The density changes by $`\delta\lambda=-\lambda\,\partial\xi/\partial x`$, and integrating the softened $`1/d^2`$ force over the perturbation gives
```math
\ddot\xi\approx 2G\lambda\,k^2\ln\!\left(\frac{1}{ks}\right)\xi
\qquad (ks\ll1),
```
so the perturbation grows at the rate $`\gamma\approx k\sqrt{2G\lambda\ln(1/ks)}`$. The growth rate increases with the wavenumber $`k`$: the shortest scales, down to the softening length $`s`$, grow fastest. The ring first breaks into small clumps, which then merge hierarchically, as the figure of the simulation shows. This estimate assumes a small perturbation of an infinite uniform line, so it describes only the beginning of the collapse.


## Prompt 4

**Zvi:** How do we know that the simulation is right? What should we check?

**Claude:**

A simulation is an argument, and an argument has to be checked. These are the checks I would make, and what they showed.

**1. Conservation laws.** The forces are internal and the collisions conserve momentum, so the total momentum $`\sum m_iv_i`$ must stay exactly zero. In the first version of the program it drifted, and the drift exposed an error: two bodies at exactly opposite points pulled each other *in the same direction*. The direction of the shorter arc is not defined at the distance $`\pi`$, and the function that wraps angles mapped $`+\pi`$ and $`-\pi`$ to the same value. The fix comes from the riddle itself: a body at the antipode pulls equally in both directions, so its force is zero. Energy is not a useful check here, because the collisions are inelastic.

**2. Physical plausibility.** In the first version, some bodies moved around the whole circle many times at enormous speeds. That cannot be right in a collapsing ring. The cause was that fast bodies passed through each other within a single time step, because the program looked for collisions only after each step. Now it predicts the separation of every pair of neighbors at the end of the step and merges the pair if they would collide.

**3. Convergence.** The result should not depend on the numerical parameters. After the fixes, I varied them one at a time:

| run | time to one moon | where |
|---|---|---|
| $`N=600`$, $`\Delta t=10^{-3}`$ (base) | 1.94 | opposite the gap |
| $`N=1200`$, $`\Delta t=5\times10^{-4}`$ | 1.97 | opposite the gap |
| softening doubled | 1.87 | opposite the gap |
| collision distance divided by 4 | 1.94 | opposite the gap |
| gap of 0.1 rad instead of 0.3 | 2.22 | opposite the gap |
| gap and 5% random displacements | 1.99 | opposite the gap |

The total momentum stayed below $`10^{-12}`$ in all runs.

**4. Limiting cases.** Without a gap, the exactly symmetric ring should stay at rest until rounding errors grow, and then collapse at a random place; it does.

**5. Comparison with theory.** The early growth of the gap should follow the force of the riddle, and the early clumping should start on the smallest scales, as the linear estimate of the previous answer predicts. Both are visible in the simulation.

The lesson is that the first version of the program produced a plausible-looking answer with two real errors in it. Only the checks found them.


## Prompt 5

**Zvi:** The rings of Saturn have many gaps, but they have not turned into a moon. What stops the particles of the rings from gathering into a moon?

**Claude:**

Two things that the universe of the riddle does not have: the tide of Saturn and the rotation of the rings. The first is the subject of this answer, and the second of the next one.

**The Roche limit.** A clump of ring particles is held together by its own gravity, but the gravity of Saturn pulls harder on its near side than on its far side. Close to the planet, this tidal stretching wins. For a fluid body of density $`\rho_m`$ near a planet of radius $`R`$ and density $`\rho_P`$, the classical Roche limit is
```math
d_{\mathrm{Roche}}\approx2.44\,R\left(\frac{\rho_P}{\rho_m}\right)^{1/3}.
```
For Saturn, $`\rho_P=687`$ kg/m³ and $`R_S=60{,}268`$ km. For a moon of solid ice, $`\rho_m\approx917`$ kg/m³, this gives $`d_{\mathrm{Roche}}\approx2.22\,R_S\approx133{,}600`$ km, inside the outer A ring. The main rings extend from about $`1.11`$ to $`2.27\,R_S`$, so they lie almost entirely inside the limit, while Mimas, the innermost large round moon, orbits at $`3.08\,R_S`$.

**A particle-scale version.** Two touching icy particles stay together only if they lie inside their common Hill sphere, the region where their mutual gravity beats the tide. For two equal spheres of density $`\rho`$ on an orbit of radius $`a`$, the ratio of the Hill radius of the pair to the sum of their radii is
```math
r_p=\frac{a}{R_S}\left(\frac{\rho}{12\,\rho_S}\right)^{1/3}.
```
For solid ice this gives $`r_p\approx0.67`$ in the C ring ($`a\approx1.4R_S`$), $`0.82`$ in the B ring ($`1.7R_S`$), $`0.96`$ in the middle of the A ring ($`2R_S`$), and $`1.09`$ at the outer edge of the A ring ($`2.27R_S`$). Porous particles have a lower density and a smaller $`r_p`$. So gravitational sticking is impossible in the inner rings and becomes marginal only near the outer edge of the main rings. This is a simple estimate, but it already says where a moon could start: at the edge.

**Self-gravity is still there.** Inside the rings, the particles do feel each other. In the A and B rings, they gather into elongated, tilted clumps called self-gravity wakes, about as long as the instability allows. The tide and the differential rotation of the rings shear the wakes apart as fast as they form, so they never become moons (Salo's simulations reproduced them in 1992, and Cassini observed their effect on the brightness of the rings).

**The gaps are not seeds of moons.** The gaps of Saturn's rings are not regions where mass is missing by chance. They are kept open by moons (Pan in the Encke gap, Daphnis in the Keeler gap) and by resonances (Mimas at the edge of the B ring). So the logic runs in the other direction: in Saturn's rings, the moons make the gaps.


## Prompt 6

**Zvi:** The rings rotate around Saturn, but the universe of the riddle does not rotate. How does rotation change the instability?

**Claude:**

Rotation changes the instability in two ways.

**Epicycles.** In a rotating disk, a particle that is pulled toward a clump does not simply fall into it. Because angular momentum is conserved, a particle displaced inward moves faster than its surroundings and swings back outward, and a particle displaced outward lags behind and swings back inward. It oscillates around its circular orbit at the *epicyclic frequency* $`\kappa`$; for Keplerian orbits, $`\kappa`$ equals the orbital frequency $`\Omega`$. This oscillation acts like a spring that resists collapse on large scales.

**Shear.** Inner particles orbit faster than outer ones. A clump that starts to form is stretched along the orbit and torn apart unless its gravity can hold it together faster than the shear destroys it.

**Toomre's criterion.** Toomre combined these effects with the random velocities of the particles, which act like pressure on small scales. A disk of stars is stable against collapse when
```math
Q=\frac{\sigma\kappa}{3.36\,G\Sigma}>1,
```
where $`\sigma`$ is the dispersion of the radial velocities and $`\Sigma`$ is the mass per unit area. (For a fluid disk the constant $`3.36`$ becomes $`\pi`$.) Random velocities stabilize short scales, rotation stabilizes long scales, and only if the disk is cold and massive enough ($`Q<1`$) is there a range of scales in between that collapses.

**The universe of the riddle.** It does not rotate, so $`\kappa=0`$; and its bodies start at rest, so $`\sigma=0`$. Then $`Q=0`$, and every scale is unstable, which is what the simulation showed. (A one-dimensional ring cannot have epicycles at all: a body on the circle has no room to swing inward or outward. Rotating the whole circle rigidly changes nothing.)

**The rings of Saturn.** In the A and B rings, the particles are cold, with random velocities of millimeters per second, and the rings are close to the threshold. That is why self-gravity wakes form. But the tide of Saturn and the shear prevent the wakes from becoming bound bodies. Inside the Roche limit, every moon is a moon that fails.


## Prompt 7

**Zvi:** So where can a ring give birth to a moon? Is there evidence that some of the moons of Saturn were born from its rings?

**Claude:**

**Where.** At the outer edge of the rings, near and beyond the Roche limit. Rings spread: collisions between particles carry angular momentum outward, so most of the mass slowly moves inward toward the planet while a small part moves outward. The part that moves outward crosses the Roche limit, where the tide no longer wins. There, self-gravity can gather the particles into clumps, the clumps into moonlets, and the moonlets into small moons.

**Evidence from Saturn.**

1. **The small moons near the edge.** Just outside the main rings orbit Atlas, Prometheus, Pandora, Janus, and Epimetheus. Charnoz, Salmon, and Crida simulated the spreading of the rings beyond the Roche limit and the accretion of the material that crosses it. Their model reproduces these moons and suggests that they formed within the last ten million years, much later than Saturn itself.

2. **Their densities and shapes.** Cassini measured densities of about half the density of water ice for the small inner moons (about 340–500 kg/m³). Porco and her colleagues concluded that these moons grew by accumulating porous ring material onto denser cores. A moon made of the same stuff as the rings, loosely packed, is what accretion from a ring would produce.

3. **The flying saucers.** Pan, in the Encke gap, and Atlas, just outside the A ring, have sharp equatorial ridges that make them look like flying saucers. Charnoz and his colleagues proposed that the ridges are piles of ring particles that fell onto the moons after the moons had formed and the rings had flattened.

4. **A moon caught at birth?** In April 2013, Cassini photographed a bright arc about 1,200 km long and bumps at the very edge of the A ring. Murray and his colleagues attributed them to the gravity of a small embedded object, nicknamed Peggy, that may have formed in the ring and may be leaving it. The object itself was too small to be seen.

So yes: Saturn's rings are still making moons, but only at their edge.


## Prompt 8

**Zvi:** What happens to a moon after it is born at the edge of the ring? What does it do to the ring?

**Claude:**

**The moon moves outward.** A moon at the edge of the ring exchanges angular momentum with it through resonances, in the same way as Pan in the Encke gap: it takes angular momentum from the ring particles inside its orbit and pushes them inward, and it gains angular momentum and moves outward. Saturn's tides push in the same direction for a moon outside the synchronous orbit, where the orbital period equals Saturn's rotation period of about 10.6 hours; that orbit lies at about $`1.85\,R_S`$, inside the B ring, so every moon born at the edge of the rings is pushed outward.

**The moon shapes the ring.** As it moves away, the moon holds the edge of the ring inward. The ring does not first make a gap and then a moon; it makes a moon, and the moon then makes the gap or confines the edge.

**The moons merge and grow.** Moonlets that form one after another at the edge migrate outward at different speeds, catch up with each other, and merge. Crida and Charnoz modeled this process analytically. When the ring spreads slowly, it produces a sequence of moons whose masses increase with their distance from the Roche limit, following a specific mass-distance relation. This relation matches the regular moons of Saturn from Pandora to Titan, and it also matches the regular moons of Uranus and Neptune. Crida and Charnoz therefore suggested that Uranus and Neptune once had massive rings that gave birth to their moons and then disappeared.

**The ring is used up.** Each moon carries away ring material, and the ring loses mass both outward (to the moons) and inward (to the planet). A ring is therefore not a permanent structure but a factory that slowly consumes itself.


## Prompt 9

**Zvi:** Could our own Moon have formed from a ring around the Earth?

**Claude:**

Very possibly, and in a sense it is the leading theory.

**The giant impact.** According to the giant-impact hypothesis, the Moon formed after a collision between the young Earth and a body about the size of Mars. The collision threw molten and vaporized rock into orbit, where it settled into a disk around the Earth. Most of this material lay inside the Roche limit of the Earth, which for rock of lunar density is about
```math
2.44\,R_E\left(\frac{5514}{3344}\right)^{1/3}\approx2.9\,R_E.
```

**From disk to Moon.** Ida, Canup, and Stewart, and later Kokubo, Ida, and Makino, followed such a disk with $`N`$-body simulations. The disk spread, the material that crossed the Roche limit gathered into moonlets, and the moonlets merged into a single large moon on a nearly circular orbit just outside the Roche limit. The whole process took less than a year, and the moon collected only part of the disk (in Kokubo's simulations, 10–55%); the rest fell onto the Earth.

**The connection with Saturn.** Crida and Charnoz placed the Moon in the same picture as the moons of the giant planets. When a ring spreads slowly, as Saturn's rings do today, it gives birth to a family of moons whose masses increase with distance. When a ring spreads quickly, as a hot and massive impact disk does, it gives birth to a single large moon. They suggested that this is the case of the Earth, and also of Pluto and Charon.

**What remains open.** The giant-impact hypothesis has its own puzzles, such as the near-identical isotopic composition of the Earth and the Moon, and newer models follow the disk with fluid dynamics inside the Roche limit and $`N`$-body accretion outside it. But in all of them, the Moon is assembled from a disk of debris at the Roche limit. In that sense, our Moon was born from a ring.

So the answer to your conjecture, after nine prompts: in the universe of the riddle, a gap turns a ring into a moon. In real rings, tides and rotation prevent that inside the Roche limit; but at the edge of a ring, moons are born, and the moons then make the gaps.
