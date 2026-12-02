# When Worlds Collide

*The Solar System — When Worlds Collide*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Why did Comet Shoemaker–Levy 9 break apart near Jupiter? Can you explain the Roche limit?

**Claude:**

**What happened.** Comet Shoemaker–Levy 9 had been captured into orbit around Jupiter, probably decades earlier. On 7 July 1992 it passed within about **1.3 Jupiter radii of the planet's centre**, only tens of thousands of kilometres above the cloud tops. Jupiter's tidal force pulled the nucleus apart into about 21 visible fragments. The comet was discovered in March 1993 by Carolyn and Eugene Shoemaker and David Levy, already broken, and the fragments struck Jupiter on 16–22 July 1994.

**The Roche limit.** A small body held together only by its own gravity is torn apart if it comes closer than a critical distance to a planet. The reason is that the planet pulls harder on the near side than on the far side.

Here is the simple version, for a rigid sphere of radius $`r`$, mass $`m`$ and density $`\rho_m`$ at distance $`d`$ from a planet of mass $`M`$, radius $`R_p`$ and density $`\rho_p`$:
- **Tidal acceleration** (difference across the body): $`\displaystyle a_{\text{tide}}\approx\frac{2GMr}{d^3}`$.
- **Self-gravity at its surface:** $`\displaystyle a_{\text{self}}=\frac{Gm}{r^2}`$.
- Setting them equal and using $`M=\frac43\pi R_p^3\rho_p`$ and $`m=\frac43\pi r^3\rho_m`$:
  ```math
  d_{\text{Roche}}^{\text{rigid}}=R_p\left(\frac{2\rho_p}{\rho_m}\right)^{1/3}\approx1.26\,R_p\left(\frac{\rho_p}{\rho_m}\right)^{1/3}.
  ```
- **A fluid body** deforms into an elongated shape, which makes it easier to disrupt. Roche's classical result (1849) is
  ```math
  d_{\text{Roche}}^{\text{fluid}}\approx2.44\,R_p\left(\frac{\rho_p}{\rho_m}\right)^{1/3}.
  ```

**For SL9.** Jupiter's mean density is 1.33 g/cm³. Modelling of the break-up suggests a nucleus density of about 0.5 g/cm³ (Asphaug and Benz 1996). So $`(\rho_p/\rho_m)^{1/3}\approx1.39`$, and
```math
d^{\text{rigid}}\approx1.75\,R_J,\qquad d^{\text{fluid}}\approx3.4\,R_J.
```
At 1.3 $`R_J`$ the comet was deep inside both limits.

**Strength matters.** The Roche limit applies to bodies with no tensile strength. A solid rock of 1 m can sit on Jupiter's cloud tops without breaking, because chemical bonds hold it together. Comets are very weak, "rubble piles" of ice and dust with strengths of perhaps pascals to kilopascals. So they behave nearly like fluids, and the simulations of Asphaug and Benz reproduce the string of fragments only if the nucleus was a weak aggregate.

![Two decreasing curves of Roche limit versus density, both above the dashed line at 1.3 Jupiter radii.](fig/solar-worlds-collide-p01-1.svg)

*Figure 1. Roche limit around Jupiter as a function of the comet's density, for a rigid and for a fluid body. At its 1992 approach SL9 was at 1.3 Jupiter radii, inside both limits for any plausible density; a weak rubble pile behaves nearly like the fluid case.*


## Prompt 2

**Zvi:** Why did the fragments of Shoemaker–Levy 9 spread out along a line before they hit Jupiter?

**Claude:**

Because the fragments ended up in **slightly different orbits with slightly different periods**, and period differences accumulate along the orbit, not across it.

**The mechanism.**
1. At break-up, near perijove, the pieces were at slightly different distances from Jupiter, differing by up to the size of the nucleus, about a kilometre. They had almost the same velocity.
2. A piece that is closer to Jupiter has slightly *lower* orbital energy. The energy difference is $`\delta E\approx\frac{GM}{r_p^2}\,\delta r`$.
3. Kepler's third law: the period depends on the energy, $`T\propto|E|^{-3/2}`$, so
   ```math
   \frac{\delta T}{T}=-\frac32\frac{\delta E}{E}=\frac{3a\,\delta r}{r_p^2},
   ```
   using $`|E|=GM/2a`$.

**The amplification is enormous.** SL9's orbit was very elongated: semi-major axis $`a\approx0.165`$ AU $`\approx2.5\times10^7`$ km, period $`T\approx2`$ years, perijove distance $`r_p\approx9\times10^4`$ km. For $`\delta r=1`$ km:
```math
\frac{\delta T}{T}\approx\frac{3\times2.5\times10^7}{(9\times10^4)^2}\approx9\times10^{-3},\qquad\delta T\approx9\times10^{-3}\times2\ \text{yr}\approx6\text{–}7\ \text{days}.
```
That is just about the observed spread: the impacts took place over almost six days, from fragment A on 16 July to W on 22 July 1994.

**Why a line, not a cloud?**
- **Along the orbit**, the period differences make the separation **grow** with time.
- **Across the orbit**, differences in position or velocity produce only **oscillations** around the mean orbit. They stay bounded, of the order of the original size of the nucleus plus the small separation velocities.

So the cloud of debris is stretched into a long, thin "string of pearls" aligned with the orbit. This is the same Keplerian shear that spreads meteoroid streams along a comet's orbit. By the time of impact the train was millions of kilometres long.

![Rising straight line from zero to about 6.5 days at 1 km, over a shaded band up to 6 days.](fig/solar-worlds-collide-p02-1.svg)

*Figure 2. Why the fragments strung out along the orbit. A piece released closer to Jupiter has a slightly shorter period; on SL9's elongated two-year orbit the amplification 3a/r$`_p^2`$ turns a 1 km difference into a 6–7 day difference in arrival time.*


## Prompt 3

**Zvi:** Is there evidence that the asteroid that created the Chicxulub crater broke into pieces before it hit the Earth?

**Claude:**

**Not convincingly. The evidence mostly points to one main impact,** though there are intriguing candidates.

**Against fragmentation:**
- The K–Pg boundary layer is a single layer worldwide, with one iridium spike and one population of spherules, not several.
- The chromium-isotope signature points to a single body of carbonaceous-chondrite composition.
- A body 10 km across is far too large for the atmosphere to break up in the few seconds it spends crossing it. To be broken by *tides*, it would have needed an earlier close pass within the Earth's Roche limit, followed by return on a later orbit. That is possible but not required.

**Candidates for companions:**
- **Nadir crater**, off the coast of Guinea, West Africa, 8.5 km across, buried under sediment (Nicholson et al. 2022). Seismic data date it to the K–Pg boundary within about ±0.3 Myr. Its discoverers suggested it could be a fragment of the same parent body, or part of a cluster of impacts. The dating precision, however, cannot distinguish "same day" from "100,000 years apart".
- **Boltysh** (Ukraine, 24 km) was once proposed as a near-simultaneous companion (Jolley et al. 2010). More precise ⁴⁰Ar/³⁹Ar dating gives 65.39 ± 0.14 Ma, about **650,000 years after** Chicxulub (Pickersgill et al. 2021). So it is not a companion.
- **Silverpit** (North Sea) was once suggested, but it is much younger, if it is an impact at all.
- **A 2.5 mm fossil meteorite** found in K–Pg boundary sediment from the North Pacific (Kyte 1998) is probably a fragment of the impactor itself, not evidence of break-up.

**What fragmentation would look like.** Near-simultaneous impacts would give craters of the same age along a curve, the subject of your next questions. About 15% of near-Earth asteroids are binaries, so *doublet* craters should exist, and some do (see below). But for Chicxulub, a fragment hypothesis needs a precisely dated companion crater, and none exists yet.


## Prompt 4

**Zvi:** Assume that the asteroid broke into $`n`$ pieces aligned on a straight line, all moving with the same velocity vector. Ignoring the Sun, the Moon, the gravity of the Earth, and its rotation, where do the pieces hit the Earth?

**Claude:**

Let me set up coordinates and solve it exactly.

**Setup.** All fragments share the velocity $`\mathbf v=v\,\hat{\mathbf v}`$. Fragment $`i`$ starts at $`\mathbf p_i=\mathbf p_0+s_i\hat{\mathbf u}`$, where $`\hat{\mathbf u}`$ is the direction of the line, and moves along $`\mathbf p_i+t\,\mathbf v`$. The Earth is a sphere $`|\mathbf x|=R`$ at the origin.

**Step 1: project onto the plane perpendicular to $`\hat{\mathbf v}`$.** Write $`\mathbf b_i=\mathbf p_i-(\mathbf p_i\cdot\hat{\mathbf v})\hat{\mathbf v}`$, the *impact-parameter vector*. Projection is linear, so the $`\mathbf b_i`$ lie on a straight line $`\ell`$ in that plane (or at a single point, if $`\hat{\mathbf u}\parallel\hat{\mathbf v}`$, the case of your next question).

**Step 2: hit the sphere.** Fragment $`i`$ hits if $`|\mathbf b_i|<R`$, at the first intersection of its path with the sphere:
```math
\mathbf x_i=\mathbf b_i-\sqrt{R^2-|\mathbf b_i|^2}\;\hat{\mathbf v}.
```

**Step 3: the locus.** Every $`\mathbf x_i`$ is a combination of a point on $`\ell`$ and the vector $`\hat{\mathbf v}`$. So all impact points lie in the **plane $`\Pi`$ that contains $`\ell`$ and is parallel to $`\hat{\mathbf v}`$**. Therefore:

> **The craters lie on an arc of the circle $`\Pi\cap S^2`$**, on the hemisphere facing the incoming fragments.

- It is a **great circle** only if $`\ell`$ passes through the projection of the Earth's centre, that is, if the line of fragments is aimed at the centre.
- Otherwise it is a small circle, at distance $`\mathrm{dist}(0,\ell)`$ from the centre.
- Fragments with $`|\mathbf b_i|\ge R`$ miss.

**Spacing.** Equally spaced fragments do *not* give equally spaced craters. Near the sub-radiant point (where the fragments hit head-on) the spacing on the ground equals the spacing of the $`\mathbf b_i`$. Towards the limb it is stretched by the factor $`R/\sqrt{R^2-b^2}`$, because the impacts become grazing. The orthographic projection, run backwards, describes exactly this distortion.

![Five parallel horizontal arrows at different offsets b hitting a circle; the hit points are marked on its left edge.](fig/solar-worlds-collide-p04-1.svg)

*Figure 3. Cross-section of the plane that contains the line of fragments and the common velocity. Each fragment travels straight until it meets the sphere, so all impact points lie in this plane and therefore on one circle of the Earth. S marks the sub-radiant point, where a head-on fragment lands.*


## Prompt 5

**Zvi:** What happens in the special case in which the line of fragments is parallel to the velocity vector?

**Claude:**

Then the line $`\ell`$ collapses to a **single point**. All the fragments travel along the same straight line, one behind the other, so they **all hit the same spot**, one after another.

- The time between impacts is the spacing divided by the speed. Fragments 100 km apart at 20 km/s arrive 5 s apart.
- Physically, the first impact excavates a crater and throws up a hot vapour plume. Later fragments fall into the growing crater and plume, so the result would be one somewhat larger and more complicated crater, not several separate ones.

This degenerate case is the most natural one physically. Tidal disruption stretches the fragments *along the orbit* (as in the previous answers), so a tidally disrupted train arrives nearly parallel to its velocity. What then separates the craters is the Earth's rotation, the subject of your next question.


## Prompt 6

**Zvi:** Now take the rotation of the Earth into account. If the pieces arrive one after another, what curve do the craters form on the surface of the Earth?

**Claude:**

**Rotation.** The Earth rotates about its axis $`\hat{\mathbf z}`$ with angular velocity $`\Omega=7.29\times10^{-5}`$ rad/s. Fragment $`i`$ hits the inertial point $`\mathbf x_i`$ (from the previous answers) at time
```math
t_i=\frac{-\,\mathbf p_i\cdot\hat{\mathbf v}-\sqrt{R^2-|\mathbf b_i|^2}}{v}.
```
In Earth-fixed coordinates the crater is at
```math
\mathbf y_i=R_z(-\Omega t_i)\,\mathbf x_i,
```
where $`R_z(\alpha)`$ is a rotation by $`\alpha`$ about the axis. The ground under a fixed inertial point moves east, so later fragments land further **west**.

**The parallel case.** All $`\mathbf x_i`$ coincide, so the craters lie on **the circle of latitude through $`\mathbf x_0`$**, spaced in longitude by
```math
\Delta\lambda_i=\Omega\,(t_i-t_0),
```
which is $`R\cos\varphi\,\Omega\,\Delta t`$ in distance on the ground.
- For fragments a few seconds apart, that is only kilometres: about 465 m/s × $`\cos\varphi`$ × the delay.
- For a long train arriving over hours, the chain stretches over tens of degrees of longitude.

**Jupiter did exactly this in 1994.** All 21 SL9 impact sites lie near **latitude 44° S** and are spread in longitude, because Jupiter (rotation period 9.9 h) turned many times during the six days of impacts.

**The general case.** Each point of the arc from Q4 slides along its own circle of latitude by an amount proportional to its arrival delay. For a train tilted with respect to $`\hat{\mathbf v}`$, the delay grows linearly along the train. So the arc is "sheared" in longitude: it becomes a curve that combines the circle with a longitudinal drift. If the arrivals span more than one rotation, the chain wraps around the globe.

![Three rising straight lines on log-log axes: chain length versus arrival spread for latitudes 0, 45 and 70 degrees.](fig/solar-worlds-collide-p06-1.svg)

*Figure 4. Fragments on the same path land on one circle of latitude; while they arrive, the ground moves east at 465 m/s × cos(latitude), so later fragments land further west. A spread of seconds gives kilometres; a train arriving over hours gives a chain tens of degrees long, as the 21 SL9 sites near 44° S on Jupiter showed.*


## Prompt 7

**Zvi:** Now take the gravity of the Earth into account. How do the trajectories bend, and how does this change the geometric locus of the craters?

**Claude:**

**How the trajectories bend.** In the Earth's gravity each fragment follows a **hyperbola** with the Earth's centre at a focus. Its shape is fixed by the speed at infinity $`v_\infty`$ and the impact parameter $`b`$:
```math
h=b\,v_\infty,\qquad p=\frac{h^2}{\mu},\qquad e=\sqrt{1+\left(\frac{b\,v_\infty^2}{\mu}\right)^2},\qquad r(\theta)=\frac{p}{1+e\cos\theta},
```
where $`\mu=GM_\oplus`$. Three consequences follow.

1. **The orbit stays in a plane.** It is the plane containing the Earth's centre, $`\hat{\mathbf v}`$ and $`\hat{\mathbf b}`$. So each impact point is still on the great circle through the sub-radiant point $`S=-R\hat{\mathbf v}`$ in the direction $`\hat{\mathbf b}`$, exactly as without gravity. Only its **angular distance $`\Delta(b)`$ from $`S`$ changes**.

2. **Gravitational focusing.** Fragments are pulled inward. A fragment with offset $`b`$ lands *closer* to $`S`$ than its straight line would. Solving $`r(\theta)=R`$ gives
   ```math
   \Delta=\theta_\infty+\theta_R,\qquad\cos\theta_\infty=-\frac1e,\qquad\cos\theta_R=\frac{p/R-1}{e}\ (\theta_R<0).
   ```
   At $`v_\infty=20`$ km/s, a fragment with $`b=0.5R`$ lands $`27.7^\circ`$ from $`S`$ instead of $`30.0^\circ`$; at 12 km/s, $`24.8^\circ`$.

3. **The target is bigger.** Fragments with $`R<b<b_{\max}`$ that would have missed now hit, where
   ```math
   b_{\max}=R\sqrt{1+\frac{v_{\text{esc}}^2}{v_\infty^2}}.
   ```
   This is 1.15 $`R`$ at 20 km/s and 1.37 $`R`$ at 12 km/s. Grazing fragments land **beyond 90°** from $`S`$: up to 97° at 20 km/s and 107° at 12 km/s, on the "back" side of the Earth.

**The new locus.** Gravity turns the map from the plane of impact parameters to the sphere into a different radial (azimuthal) map, centred on $`S`$: $`\mathbf b\mapsto`$ the point at angle $`\Delta(|\mathbf b|)`$ in the direction $`\hat{\mathbf b}`$.
- A line $`\ell`$ through the origin still maps to a great-circle arc through $`S`$.
- A line *not* through the origin no longer maps exactly onto a plane section of the sphere, so the craters are **no longer exactly on a circle**.
- Numerically the deviation is small. For a train crossing the whole disk at offset $`0.6R`$, the impact points stay within about **20 km** (at 20 km/s) to **40 km** (at 12 km/s) of the best-fitting plane, over arcs thousands of kilometres long (see the program in Q10).

So the qualitative picture is unchanged: an approximate circle, compressed toward the sub-radiant point, extended beyond the limb, and with more hits. Rotation then shears it as before. One more change: gravity accelerates the fragments, so the arrival delays shrink slightly.

![Curves of impact angle versus impact parameter: dashed no-gravity curve ending at 90 degrees at b=R; gravity curves extend to b about 1.15 to 1.4 R and up to about 107 degrees.](fig/solar-worlds-collide-p07-1.svg)

*Figure 5. Angular distance of the impact point from the sub-radiant point S, computed with the dialogue's exact hyperbolic-orbit formula. Gravity bends paths inward (27.7° instead of 30° at b = 0.5R and 20 km/s) and captures fragments beyond b = R, which land more than 90° from S.*


## Prompt 8

**Zvi:** There are chains of craters on Ganymede and Callisto. Can you explain their origin?

**Claude:**

Yes. The crater chains, called *catenae*, on Ganymede and Callisto are the fossil record of comets torn apart by Jupiter, just like Shoemaker–Levy 9.

**What they look like.** These are straight lines of nearly equal craters, evenly spaced and similar in size, tens to hundreds of kilometres long. Examples are **Gipul Catena** on Callisto (about 620 km) and **Enki Catena** on Ganymede (13 craters).

**The explanation** (Melosh and Schenk 1993):
1. A comet passes within Jupiter's Roche limit and is tidally disrupted into a string of fragments.
2. On the next orbit around Jupiter, the train crosses the orbit of a Galilean moon and hits it, nearly parallel to its own length.
3. The moon is small, rotates slowly (it is tidally locked: Callisto's day is 16.7 days), and its gravity is weak. So the fragments arrive within minutes of each other and land in a nearly straight line. The length of the chain reflects the length of the train when it was at the moon.

**Supporting evidence:**
- The chains are found preferentially on the **hemispheres facing Jupiter**, as expected for fragments arriving from close passes of Jupiter.
- The number of chains is consistent with the rate of tidal disruptions inferred from SL9 and from other comets seen to break near Jupiter (Schenk et al. 1996).
- **Secondary-crater chains** (from ejecta of a large impact) look different. They are radial to a primary crater, more irregular, and often overlapping. The isolated, regular catenae do not fit that pattern.

On the Earth's Moon, similar chains such as Davy Catena have been suggested as split comets too. Most lunar chains, though, are secondaries.


## Prompt 9

**Zvi:** Are there known pairs or chains of impact craters on the Earth that were created at the same time?

**Claude:**

Yes, a few. Several famous "pairs" have turned out to be coincidences once dated precisely.

**Accepted or likely doublets:**
- **Ries and Steinheim (Germany), about 14.8 Ma.** Ries is 24 km and Steinheim 3.8 km, about 40 km apart. They are generally interpreted as a binary asteroid impact. The Ries also produced the moldavite tektites of Bohemia (Stöffler et al. 2002).
- **Lockne and Målingen (Sweden), about 458 Ma.** Lockne is about 7.5 km (inner crater) and Målingen about 0.7 km, 16 km apart. Both struck a shallow Ordovician sea at the same time. They are interpreted as a binary asteroid from the L-chondrite parent-body break-up that showered the Earth in the Ordovician (Ormö et al. 2014).
- **Kamensk and Gusev (Russia), about 49 Ma.** These are 25 km and 3 km.
- **Small crater fields** from bodies that broke up in the atmosphere: Sikhote-Alin (1947, Russia, over 100 craters), Campo del Cielo (Argentina), Henbury (Australia), Morasko (Poland), Kaali (Estonia). These are truly simultaneous, but they are scattered over kilometres in a strewn field, not on a curve.

**Pairs that are *not* simultaneous:**
- **Clearwater East and West (Québec).** For decades they were the textbook example of a doublet. ⁴⁰Ar/³⁹Ar dating gave ages of about 460–470 Ma for East and about 290 Ma for West, nearly 200 million years apart (Schmieder et al. 2015).
- **Boltysh and Chicxulub:** about 650 kyr apart (see Q3).
- **Popigai and Chesapeake Bay** (about 35.7 Ma) are close in age but probably separate bodies, perhaps from an asteroid shower.

**How many doublets should there be?** About 15% of near-Earth asteroids are binaries. A binary produces two separate craters only if its components are widely separated, otherwise the craters overlap. Tidal forces during a close Earth pass can separate them (Melosh and Stansberry 1991; Bottke and Melosh 1996). The observed share of doublets among terrestrial craters is a few percent, roughly consistent with this.

**Long chains?** The most interesting proposal is the **Late Triassic "multiple impact"** of Spray, Kelley and Rowley (1998). When the continents are restored to their positions about 214 million years ago, five structures line up along a circle of **palaeolatitude**: Manicouagan (Canada), Rochechouart (France), Saint Martin (Canada), Obolon' (Ukraine) and Red Wing (USA). That is exactly the signature of a fragment train arriving over hours on a rotating Earth (Q6). Later, more precise dating, however, put Rochechouart at about 207 Ma, several million years after Manicouagan. So the chain is not confirmed. Erosion and the small number of preserved craters make it very hard to recognise a true chain on the Earth.


## Prompt 10

**Zvi:** Write a Python program that simulates the impact points of $`n`$ fragments for random directions of arrival and draws them on a map of the Earth.

**Claude:**

Here is a program that does the full calculation from the previous answers: straight-line asymptotes, the exact hyperbolic orbit in the Earth's gravity, and the Earth's rotation during the arrival delays. It draws the craters for several random events on a latitude–longitude map. It also checks the special cases: head-on impact, the capture radius, and the planarity of the locus with and without gravity.

Two modelling choices: tidally disrupted trains are nearly aligned with their velocity, so the train makes a small angle (`tilt_deg`) with $`\mathbf v`$; and the train length (`spacing`) sets the arrival delays.

```python
"""Impact points of n fragments of a broken asteroid, drawn on a latitude-longitude map.

The fragments lie on a straight segment ("train") and share one velocity vector.  Far
from the Earth each fragment moves on a straight line; near the Earth it follows a
hyperbolic Kepler orbit, and the impact point is computed analytically.  Fragments that
are further back along the direction of motion arrive later, and the Earth rotates
in between.  Gravity and rotation can be switched off to compare with the simple cases."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MU = 3.986e14          # GM of the Earth, m^3/s^2
R = 6.371e6            # Earth radius, m
OMEGA = 7.2921e-5      # Earth rotation rate, rad/s (axis = z)

def unit(x):
    return x / np.linalg.norm(x)

def impact_direction(offset, vhat, vinf, gravity=True):
    """Unit vector (inertial frame) to the impact point of a fragment whose straight
    asymptotic path is offset + s*vhat (offset perpendicular to vhat).  None = miss."""
    b = np.linalg.norm(offset)
    ehat = offset / b if b > 0 else np.zeros(3)
    if not gravity:
        if b >= R:
            return None
        delta = np.arcsin(b / R)                       # straight line hits the sphere
    elif b == 0:
        delta = 0.0                                    # head-on
    else:
        p = (b * vinf)**2 / MU                         # semi-latus rectum h^2/mu
        e = np.sqrt(1 + (b * vinf**2 / MU)**2)         # eccentricity of the hyperbola
        if p / (1 + e) >= R:
            return None                                # periapsis above the surface
        theta_inf = np.arccos(-1 / e)                  # true anomaly of incoming asymptote
        theta_R = -np.arccos(np.clip((p / R - 1) / e, -1, 1))  # first time r = R
        delta = theta_inf + theta_R                    # angle from the sub-radiant point
    # the orbit stays in the plane spanned by -vhat and ehat
    return np.cos(delta) * (-vhat) + np.sin(delta) * ehat

def simulate(n=10, vinf=20e3, spacing=20e6, tilt_deg=3.0, gravity=True, rotate=True,
             rng=None, return_inertial=False):
    """Random arrival direction; the train makes an angle tilt_deg with the velocity
    (tidally stretched trains are nearly aligned with the orbit)."""
    rng = rng or np.random.default_rng()
    vhat = unit(rng.standard_normal(3))
    w = unit(np.cross(vhat, rng.standard_normal(3)))     # a direction perpendicular to v
    line = np.cos(np.radians(tilt_deg)) * vhat + np.sin(np.radians(tilt_deg)) * w
    aim = unit(np.cross(vhat, rng.standard_normal(3)))
    centre = rng.uniform(0, 0.5) * R * aim               # where the middle of the train aims
    lonlat, inertial = [], []
    for i in range(n):
        pos = centre + (i - (n - 1) / 2) * (spacing / max(n - 1, 1)) * line
        along = pos @ vhat
        d = impact_direction(pos - along * vhat, vhat, vinf, gravity)
        if d is None:
            continue
        inertial.append(d)
        t = -along / vinf               # arrival time relative to the train's centre
        if rotate:                      # the Earth turns east by OMEGA*t, so in Earth-fixed
            c, s = np.cos(-OMEGA * t), np.sin(-OMEGA * t)   # coordinates the point moves west
            d = np.array([c * d[0] - s * d[1], s * d[0] + c * d[1], d[2]])
        lonlat.append((np.degrees(np.arctan2(d[1], d[0])), np.degrees(np.arcsin(d[2]))))
    out = np.array(lonlat)
    return (out, np.array(inertial)) if return_inertial else out

if __name__ == "__main__":
    # --- checks of the special cases --------------------------------------------
    vh = np.array([1.0, 0, 0])
    print("head-on impact point:", impact_direction(np.array([0, 1e-6, 0]), vh, 20e3))
    print("capture radius / R  :", np.sqrt(1 + 2 * MU / (R * 20e3**2)))
    # Fragments on the line y = s*R, z = 0.6R (perpendicular to v = x-axis).
    # Without gravity the impact points lie exactly on one plane (a circle on the
    # sphere); with gravity they deviate from the best-fitting plane.
    for g, v in ((False, 20e3), (True, 20e3), (True, 12e3)):
        X = [impact_direction(np.array([0, s * R, 0.6 * R]), vh, v, g)
             for s in np.linspace(-1.2, 1.2, 61)]
        X = np.array([x for x in X if x is not None])
        n = np.linalg.svd(X - X.mean(0))[2][-1]          # normal of best-fit plane
        dev = np.abs((X - X.mean(0)) @ n).max() * R / 1e3
        print(f"gravity={g!s:5} v={v/1e3:.0f} km/s: {len(X)} hits, "
              f"max distance from best-fit plane {dev:.1f} km")
    # --- the map -------------------------------------------------------------------
    rng = np.random.default_rng(7)
    plt.figure(figsize=(9, 4.5))
    for k in range(6):
        P = simulate(rng=rng)
        if len(P):
            plt.plot(P[:, 0], P[:, 1], "o-", ms=4, label=f"event {k + 1}: {len(P)} hits")
    plt.xlim(-180, 180); plt.ylim(-90, 90); plt.grid(alpha=0.3)
    plt.xlabel("longitude (deg)"); plt.ylabel("latitude (deg)")
    plt.title("Impact points of fragment trains (gravity + Earth rotation)")
    plt.legend(fontsize=7); plt.tight_layout(); plt.savefig("fragments_map.png", dpi=130)
    print("map saved to fragments_map.png")
```

**Output:**
```
head-on impact point: [-1.  0.  0.]
capture radius / R  : 1.1457852034906295
gravity=False v=20 km/s: 39 hits, max distance from best-fit plane 0.0 km
gravity=True  v=20 km/s: 49 hits, max distance from best-fit plane 19.5 km
gravity=True  v=12 km/s: 61 hits, max distance from best-fit plane 42.3 km
map saved to fragments_map.png
```

**What the output confirms.**
- Without gravity the locus is exactly planar (a circle), as derived in Q4.
- Gravity catches more fragments: 49 and 61 hits out of 61, instead of 39.
- With gravity the locus deviates from a plane by only tens of kilometres.

**On the map.** With a 20,000-km train arriving over about 17 minutes, the Earth turns about 4°. Each event shows up as a short chain of a few hundred to a few thousand kilometres. Near the poles the chains look longer in longitude, an artefact of the map projection. To see SL9-like behaviour, set `spacing=5e9` (days of arrivals): the chains then wrap along a circle of latitude.

**Limitations.**
- The Moon, the Sun, the atmosphere and the Earth's oblateness are ignored.
- The arrival delays use the straight-line approximation $`t=-\text{along}/v_\infty`$. Gravity shortens the delays slightly but does not change the order of arrivals.
- Each fragment is a point, so the program ignores overlapping craters.

![Latitude-longitude map with six short chains of dots in different colours.](fig/solar-worlds-collide-p10-1.svg)

*Figure 6. Output of the dialogue's program: six random arrival directions, each a train of 12 fragments 20,000 km long, with the Earth's gravity and rotation included. Each chain is short and nearly straight because the train is almost aligned with its velocity; misses are dropped.*


## Prompt 11

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.**
- The physics: tidal disruption (the Roche limit), Keplerian shear, and the geometry of rays and hyperbolas meeting a rotating sphere.
- The data: SL9, the catenae of Ganymede and Callisto, and the terrestrial crater record with its dating uncertainties.

**Discourse $`\mathcal D`$.** Two popular narratives were tested:
- that Chicxulub's impactor broke up; there is no convincing evidence;
- that famous crater pairs are doublets; Clearwater turned out to be two impacts 200 million years apart, and Boltysh 650,000 years after Chicxulub.

Precise dating is what separates the stories from the facts.

**Learner $`\mathcal L`$.** The best part of this dialogue is the structure of Q4–Q7. It is a textbook example of **progressive model refinement**:
1. straight lines → an exact theorem (a planar circle);
2. a degenerate case (a single point);
3. rotation (latitude circles, sheared arcs);
4. gravity (focusing, a larger capture radius, loss of exact planarity).

Each step kept what survived from the previous one and identified what broke. The learner also connected the abstract model to real systems (SL9 on Jupiter, the catenae) at the right moments.

**Dynamics.** The program in Q10 closed the loop. It verified the theorem of Q4 numerically (planarity to machine precision) and measured how far gravity breaks it (tens of kilometres). The question "is it still a circle?" thus became a quantitative answer instead of a guess. The SL9 orbit estimate in Q2 (6–7 days of spread per kilometre of break-up separation) is another place where a back-of-the-envelope calculation matched an observation.

**What's missing.**
- The learner never asked how to *test* the model on real data, for example by predicting where a Chicxulub companion would have to be for a given arrival direction, and comparing that with Nadir's position.
- The Moon's influence (it can disrupt or deflect fragments) and atmospheric entry were omitted.
- The question of how a 10-km body could be tidally disrupted by the Earth before impact (it needs an earlier close approach) was raised but not computed.
