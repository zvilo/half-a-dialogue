# An Electron near a Black Hole

*Physics and Cosmology — The Shape of an Electron near a Black Hole*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the Schwarzschild radius of the Sun, and of the Earth?

**Claude:**

The Schwarzschild radius is $`r_s=2GM/c^2`$:
- **Sun** ($`M_\odot=1.989\times10^{30}`$ kg): $`r_s\approx2.95`$ km. The Sun would have to be compressed from a radius of 696,000 km to under 3 km.
- **Earth** ($`5.97\times10^{24}`$ kg): $`r_s\approx8.9`$ mm, about the size of a marble.
- **An electron**, for comparison: $`r_s\approx1.4\times10^{-57}`$ m, absurdly far below the Planck length ($`1.6\times10^{-35}`$ m). Gravitationally, an electron is nowhere near being a black hole.

A useful scaling: $`r_s\approx3\ \text{km}\times(M/M_\odot)`$. The density needed to form a black hole falls like $`M^{-2}`$. A supermassive black hole of $`10^9\,M_\odot`$ has a mean density (mass divided by the volume inside $`r_s`$) lower than that of water.

![Two log-scale bars: Sun about 3 km, Earth about 9 mm.](fig/cosmos-electron-near-black-hole-p01-1.svg)

*Figure 1. The Schwarzschild radius r$`_s`$ = 2GM/c²: about 2.95 km for the Sun and 8.9 mm for the Earth.*


## Prompt 2

**Zvi:** Assume that an electron is a perfect sphere. What would it look like to a distant observer as it approaches the event horizon of a black hole?

**Claude:**

Three effects combine for a distant observer:

1. **It never appears to cross the horizon.** As it approaches $`r_s`$, the light it emits takes longer and longer to climb out. The image asymptotically "freezes" just outside the horizon.
2. **It fades and reddens exponentially.** The redshift of light reaching the distant observer grows like $`e^{t/\tau}`$ with $`\tau=2r_s/c`$ (for a solar-mass hole, $`\tau\approx20\,\mu`$s). Within a fraction of a millisecond, the image becomes too dim and too red to detect. In practice the object "disappears" rather than visibly hovering forever.
3. **Its image is distorted by lensing**:
   - the primary image is displaced and stretched along the direction around the hole;
   - a faint **secondary image** appears on the opposite side, from light that goes partway around the hole;
   - near the photon sphere ($`r=1.5\,r_s`$), further images pile up.

**The shape.** A distant observer does *not* see a Lorentz-flattened pancake. Because of light-travel-time effects (the Terrell–Penrose effect) and lensing, the outline of a small sphere stays approximately circular but becomes rotated, stretched and dimmed. As it nears the horizon, the redshift dominates.

For an actual *electron*, "a perfect sphere" is an idealisation. Quantum mechanically it has no classical surface (question 7). The question is best read as being about a small classical sphere.


## Prompt 3

**Zvi:** The discussion asks us to use special relativity. Is special relativity enough, or do we need general relativity?

**Claude:**

**Special relativity is not enough.** Here is why, and what special relativity still contributes.
- **SR is valid only locally.** By the equivalence principle, a freely falling observer near the hole sees special-relativistic physics in a small enough region. So *local* measurements of the electron (its shape in its own frame, its Lorentz contraction relative to a nearby static observer) can be done with SR.
- **The image seen from far away needs GR.** What a distant observer sees depends on how light travels from near the hole to infinity:
  - gravitational redshift and time dilation (the $`\sqrt{1-r_s/r}`$ factors);
  - bending of light (lensing, multiple images, the shadow);
  - the horizon itself, where the static frame breaks down.
  None of these exist in special relativity.
- **A useful hybrid.** For a body falling from rest at infinity, its speed relative to local static observers is $`v=c\sqrt{r_s/r}`$, so $`\gamma=1/\sqrt{1-r_s/r}`$. That is a special-relativistic statement inside GR. It gives the Lorentz contraction measured locally (question 5). Combining it with GR light propagation gives the image.

So: SR for local kinematics, GR for everything involving the horizon and the observer at infinity.


## Prompt 4

**Zvi:** What is gravitational time dilation, and how does it affect the light emitted near the horizon?

**Claude:**

**Gravitational time dilation.** In the Schwarzschild metric, a clock at rest at radius $`r`$ ticks slower than a clock at infinity:
```math
\frac{d\tau}{dt}=\sqrt{1-\frac{r_s}{r}} .
```
On Earth's surface the effect is about $`7\times10^{-10}`$, enough that GPS satellites (higher up, where clocks run faster) must correct about $`+45\,\mu`$s per day for it.

**Effect on light.** Light emitted by a static source at $`r`$ with frequency $`\nu_{\mathrm{em}}`$ arrives at infinity with
```math
\nu_\infty=\nu_{\mathrm{em}}\sqrt{1-\frac{r_s}{r}},\qquad 1+z=\frac{1}{\sqrt{1-r_s/r}} .
```
- At $`r=4r_s`$: $`1+z\approx1.15`$.
- At $`r=1.01\,r_s`$: $`1+z\approx10`$.
- As $`r\to r_s`$: $`z\to\infty`$. The light is infinitely redshifted, and no signal from the horizon reaches infinity.

**Two consequences for a falling source:**
- Its emitted photons arrive more and more spread out in time: the time dilation of the emission rate.
- The received power falls exponentially at late times: an extra Doppler redshift from the infall, plus the photon-arrival delay, give the $`e^{-t/\tau}`$ fading with $`\tau=2r_s/c`$.

The **same factor** governs the black hole's temperature (Tolman): local temperatures near the horizon are blueshifted, and the Hawking temperature measured at infinity is redshifted.

![Blue curve rising from 0 at r = 1 towards 1; orange curve falling from infinity towards 1.](fig/cosmos-electron-near-black-hole-p04-1.svg)

*Figure 2. Gravitational time dilation for a static emitter: its clocks run at √(1 − r$`_s`$/r) of a distant clock, so its light is redshifted by the inverse factor, which diverges at the horizon. A falling object fades and reddens; it never visibly crosses.*


## Prompt 5

**Zvi:** If the electron falls freely toward the black hole, how does Lorentz contraction change its shape as measured by different observers?

**Claude:**

Lorentz contraction depends on *who* measures. Consider an electron (a small sphere) falling freely from rest at infinity:

1. **In its own rest frame** (a freely falling local inertial frame), the sphere remains a sphere, apart from **tidal deformation**: stretched radially and squeezed sideways ("spaghettification"). For a small electron and a large black hole this is negligible at the horizon.
2. **Measured by a local static observer** at radius $`r`$ (hovering with rockets), the electron passes at speed $`v=c\sqrt{r_s/r}`$, so $`\gamma=(1-r_s/r)^{-1/2}`$. Its **radial** dimension is contracted by\
$`\displaystyle \frac{L_{\mathrm{radial}}}{L_0}=\sqrt{1-\frac{r_s}{r}},`$\
while transverse dimensions are unchanged. Near the horizon, $`\gamma\to\infty`$, and static observers measure an ever-thinner pancake. Static observers can't exist at or inside $`r_s`$, though, so this limit is never reached.
3. **Measured by an observer falling alongside** at a slightly different speed: only a small relative velocity, hence little contraction. There is no absolute shape, only shapes relative to frames.

**And what you *see*** is something else again: the Terrell–Penrose effect (next question), plus gravitational lensing.


## Prompt 6

**Zvi:** What is the Terrell–Penrose effect, and what does a sphere moving close to the speed of light look like in a photograph?

**Claude:**

**The effect.** In 1959, James Terrell and Roger Penrose independently pointed out that **Lorentz contraction is invisible in a photograph**. A camera records photons that arrive simultaneously at the lens, not points measured simultaneously in the observer's frame. Photons from the far side of a moving object left earlier, when the object was elsewhere. This light-travel-time effect combines with the contraction to produce:
- **A sphere always appears with a circular outline**, at any speed (Penrose's theorem: the celestial sphere transforms conformally under Lorentz boosts, and circles map to circles).
- Instead of looking flattened, the object appears **rotated**: you can see parts of its back side. This is "Terrell rotation".
- **Doppler and aberration effects** change the brightness and colour: the approaching side is blueshifted and brighter, and the image is beamed forward.

**For a cube or rod** (an extended object with straight edges), the appearance is a rotated *and* distorted shape. Only spheres keep a perfectly circular outline.

**Near a black hole** the Terrell–Penrose effect still applies locally, but lensing adds stretching, multiple images and the redshift fading. The circular outline of a small sphere is approximately preserved for the primary image when the sphere is small compared with the scale of curvature.


## Prompt 7

**Zvi:** Does an electron have a size at all? What does quantum mechanics say about the “shape” of an electron?

**Claude:**

In quantum field theory (QED), the electron is a **point particle**: it has no measured size and no classical surface.

**Experimental limits on size.** High-energy scattering ($`e^+e^-`$ collisions at LEP) shows no structure down to about $`10^{-18}`$–$`10^{-19}`$ m. The extraordinary agreement between QED and the measured magnetic moment ($`g-2`$, to parts in $`10^{13}`$) also constrains any internal structure. By comparison, the "classical electron radius" $`r_e=e^2/(4\pi\varepsilon_0m_ec^2)\approx2.8\times10^{-15}`$ m is only a length scale, not a size.

**Shape as charge distribution.** What experiments *can* measure is whether the electron's charge cloud (due to virtual particles) is perfectly round, or slightly egg-shaped along its spin axis. That asymmetry is measured as an **electric dipole moment** (EDM). The Standard Model predicts an EDM so tiny ($`\sim10^{-38}`$ e·cm or less) that the electron is "round" to extraordinary precision. The best experimental bound, from the JILA trapped-ion experiment (2023), is
```math
|d_e|<4.1\times10^{-30}\ e\cdot\text{cm}.
```
On a commonly quoted scale (taking the classical radius as the electron's "size"), if the electron were the size of the Earth, any deviation from roundness would be smaller than about the width of an atom. These bounds exclude many proposed extensions of the Standard Model (such as some forms of supersymmetry) that predict larger EDMs.

**Position uncertainty.** In atoms or in motion, the electron's *position* is spread out (a wave function), but that is a probability distribution, not a shape of the particle.

So the question's "perfect sphere" is best understood as a classical idealisation. The real electron is a point-like quantum particle whose charge distribution is round to extraordinary precision (EDM below $`4\times10^{-30}`$ e·cm).


## Prompt 8

**Zvi:** Write a program that draws the image of a sphere near the event horizon, taking gravitational lensing into account.

**Claude:**

Here is a ray tracer. For each pixel of a distant camera, it traces the light ray backwards through Schwarzschild spacetime and checks whether the ray hits the sphere, falls into the hole, or escapes. Rays are traced in their own orbital plane using the exact null-geodesic equation $`u''=-u+\frac32r_su^2`$ ($`u=1/r`$), vectorised over all pixels with RK4. Each sphere pixel is shaded by the gravitational redshift factor $`\sqrt{1-r_s/r}`$ at the point the ray hits.

```python
"""Image of an opaque sphere near a Schwarzschild black hole, seen by a distant camera.
Units G = c = 1 and r_s = 2M = 1.  Every pixel's light ray is traced backwards in its
own orbital plane with   d^2u/dphi^2 = -u + (3/2) r_s u^2,  u = 1/r   (vectorised RK4).
Pixel value: >0 the ray hits the sphere (value = redshift factor sqrt(1 - r_s/r) at the
hit point), -1 the ray falls into the hole, 0 the ray escapes."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RS, R_CAM = 1.0, 60.0

def render(sphere_center, sphere_radius, n=161, fov=6.0, dphi=1e-3, max_turn=3*np.pi):
    ys, zs = np.meshgrid(np.linspace(-fov, fov, n), np.linspace(-fov, fov, n), indexing="ij")
    b = np.hypot(ys, zs) + 1e-12                          # impact parameter of each pixel
    e1 = np.array([1.0, 0.0, 0.0])                         # camera on the +x axis
    e2 = np.stack([np.zeros_like(ys), ys / b, zs / b], -1) # in-plane direction per pixel
    u = np.full(b.shape, 1 / R_CAM)
    du = np.sqrt(np.maximum(1 / b**2 - (1 - RS / R_CAM) / R_CAM**2, 0))
    phi, img = 0.0, np.zeros(b.shape)
    alive = np.ones(b.shape, bool)
    acc = lambda x: -x + 1.5 * RS * x * x
    old = np.seterr(over='ignore', invalid='ignore')     # rays that fell in may overflow; they are masked
    while phi < max_turn and alive.any():
        k1u, k1v = du, acc(u)
        k2u, k2v = du + 0.5*dphi*k1v, acc(u + 0.5*dphi*k1u)
        k3u, k3v = du + 0.5*dphi*k2v, acc(u + 0.5*dphi*k2u)
        k4u, k4v = du + dphi*k3v, acc(u + dphi*k3u)
        u = u + dphi*(k1u + 2*k2u + 2*k3u + k4u)/6
        du = du + dphi*(k1v + 2*k2v + 2*k3v + k4v)/6
        phi += dphi
        escaped = alive & (u < 1 / (2 * R_CAM))
        alive &= ~escaped
        fell = alive & (u >= 1 / RS)
        img[fell] = -1; alive &= ~fell
        r = 1 / np.maximum(u, 1e-9)
        pos = r[..., None] * (np.cos(phi) * e1 + np.sin(phi) * e2)
        hit = alive & (np.sum((pos - sphere_center)**2, -1) <= sphere_radius**2)
        img[hit] = np.sqrt(1 - RS / r[hit]); alive &= ~hit
    np.seterr(**old)
    return img

if __name__ == "__main__":
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    for ax, d in zip(axes, (4.0, 2.0, 1.2)):
        img = render(np.array([0.0, d, 0.0]), 0.4)
        ax.imshow(img.T, origin="lower", cmap="inferno", vmin=-1, vmax=1, extent=[-6, 6, -6, 6])
        ax.set_title(f"sphere (radius 0.4) at r = {d} r_s")
        print(d, "sphere pixels:", int((img > 0).sum()), "shadow pixels:", int((img < 0).sum()),
              "mean redshift factor: %.3f" % img[img > 0].mean())
    plt.tight_layout(); plt.savefig("sphere_near_horizon.png", dpi=120)
```

**Results** (sphere of radius $`0.4\,r_s`$ placed beside the hole, camera at $`60\,r_s`$):

| sphere centre | sphere pixels | shadow pixels | mean redshift factor |
|---|---|---|---|
| $`4.0\,r_s`$ | 112 | 3761 | 0.87 |
| $`2.0\,r_s`$ | 132 | 3682 | 0.72 |
| $`1.2\,r_s`$ | 178 | 3583 | 0.48 |

**What the images show:**
- **The black hole's shadow** has radius $`\approx2.6\,r_s`$, matching the critical impact parameter $`\frac{3\sqrt3}{2}r_s\approx2.598\,r_s`$. That is a good check of the integrator.
- **The primary image** of the sphere is displaced outward and magnified, and as the sphere approaches the hole it grows larger on the sky (lensing magnification).
- **A thin secondary image** (an arc) appears on the opposite side of the shadow, from light that went partway around the hole.
- **Near the horizon the sphere darkens and reddens** (the redshift factor falls to about $`0.48`$ at $`1.2\,r_s`$) and appears projected against the shadow.

In the last case the sphere ($`0.4\,r_s`$ radius at $`1.2\,r_s`$) actually straddles the horizon. Treat it as illustrative. A Doppler factor for a moving (infalling) sphere could be added by multiplying by the local special-relativistic Doppler shift. The run takes under a minute on a laptop at $`161\times161`$ pixels.

![Three square images: black shadow disc in each, with the sphere image becoming an arc hugging the shadow as it gets closer.](fig/cosmos-electron-near-black-hole-p08-1.svg)

*Figure 3. Output of the dialogue's ray tracer (exact light paths in the Schwarzschild metric). Near the hole the sphere's image is stretched into an arc around the shadow and a faint secondary image appears on the other side; its light is dimmed by the redshift factor.*


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** Black holes, light propagation and the electron itself. Here $`\mathcal U`$ is accessed mostly *through computation*: the ray tracer acts as a laboratory, and its output (a shadow of radius $`2.6\,r_s`$, secondary images, redshift factors) is a measurable "Universe response" that can confirm or refute claims.

**Discourse $`\mathcal D`$.** Several layers: special relativity (Lorentz contraction, the Terrell–Penrose effect), general relativity (time dilation, lensing, horizons), and quantum field theory (the point-like electron, EDM bounds). A key contribution of $`\mathcal D`$ was to **sort which theory applies where**: SR locally, GR for the image, QFT for the "shape".

**Learner $`\mathcal L`$.** You, starting from a question ("a perfect spherical electron near a horizon, use special relativity"), and unpacking its hidden assumptions one by one.

**Dynamics:**
- **The question's framing was the main obstacle**, and questioning it (prompt 3: "is SR enough?") was the turning point. The answer split the problem into local kinematics (SR) and global appearance (GR), the most important conceptual move in the dialogue.
- **Multiple notions of "shape" emerged:** shape in the rest frame, shape measured by static observers (contracted by $`\sqrt{1-r_s/r}`$), shape seen in a photograph (circular, by Terrell–Penrose), shape on the sky near a hole (lensed), and quantum "shape" (EDM). Distinguishing measured from seen from intrinsic is a deep lesson that extends well beyond this discussion.
- **The code closed the loop.** Writing a ray tracer moved the learner from receiving facts to producing evidence. The shadow radius matching $`3\sqrt3/2`$ is a self-check that builds trust in the rest of the output.
- **What's missing:** the Doppler effect of the falling sphere, and the time sequence of images (the exponential fading). Adding time to the simulation would let the learner *see* the freezing and fading discussed in prompts 2 and 4.
