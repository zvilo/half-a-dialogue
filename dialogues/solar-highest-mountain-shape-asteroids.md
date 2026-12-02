# The Highest Mountain and the Shape of Asteroids

*The Solar System — The Highest Mountain and the Shape of Asteroids*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the highest mountain in the solar system?

**Claude:**

It depends on how you measure, but by the usual measures there are two champions of similar height.

**Olympus Mons on Mars.**
- It rises about **22 km** above the Martian reference level (the "datum") and about 22–26 km above the surrounding plains.
- It is about **600 km wide**, roughly the size of Poland or Arizona, and is surrounded by a cliff (scarp) up to 8 km high.
- Its slopes are gentle, only about 5°, so a person standing on it would not notice they were on a mountain. Its summit caldera is about 80 km across.

**The central peak of the Rheasilvia basin on the asteroid Vesta.**
- It rises about **20–25 km** above the floor of the basin, as measured by NASA's Dawn spacecraft.
- It is a rebound peak in the middle of a 500-km impact basin, on an asteroid only 525 km across.
- By some measures it rivals or exceeds Olympus Mons.

**Other giants:**
- Boösaule Montes on Io (about 17.5 km);
- the equatorial ridge of Saturn's moon Iapetus (up to about 20 km);
- Ascraeus, Arsia and Pavonis Mons on Mars (14–18 km).

**On the Earth:**
- **Mount Everest:** 8,849 m above sea level.
- **Mauna Kea:** 4,207 m above sea level, but about 10.2 km from its base on the ocean floor.
- **Chimborazo** (Ecuador): its summit is the point farthest from the Earth's centre, because of the equatorial bulge.

![Horizontal bars of mountain height, Vesta and Mars at the top near 22 km, Everest at the bottom near 9 km.](fig/solar-highest-mountain-shape-asteroids-p01-1.svg)

*Figure 1. The highest mountains in the Solar System, as quoted in the dialogue (black whiskers show quoted ranges; heights are measured from different bases). The Earth's peaks (orange) are far lower, because strong gravity limits how tall rock can stand.*


## Prompt 2

**Zvi:** How was Olympus Mons formed? Could it be the result of an asteroid striking Mars?

**Claude:**

**Olympus Mons is a shield volcano.** It was built by countless eruptions of fluid basaltic lava over billions of years, like the Hawaiian volcanoes but much larger. It sits on the **Tharsis rise**, a huge volcanic province that has been active for most of Mars' history. Crater counts on its lava flows give a wide range of ages; some flows are only a few million years old (Neukum et al. 2004). So it may not even be extinct.

**Why so big?** Three reasons.
1. **No plate tectonics.** On the Earth, the Pacific plate moves over the Hawaiian hotspot, so the hotspot builds a chain of volcanoes (the Hawaiian–Emperor chain), each growing for only about a million years. On Mars the lithosphere stays in place, so lava piles up on the same spot for billions of years.
2. **Lower gravity.** Mars' surface gravity is 3.71 m/s², 38% of the Earth's. The maximum height a mountain can reach before its base yields scales roughly as $`1/g`$ (more on this in your later questions).
3. **A thick, strong lithosphere** supports the enormous load without sinking too much.

**Could it be the result of an asteroid impact?** **No, not directly.** Impacts make **depressions** (craters and basins) with raised rims and, in large craters, central peaks. Olympus Mons is made of layered lava flows. It has a volcanic caldera at its summit (nested collapse pits, not an impact crater) and lava channels and tubes on its flanks.

There *is* an indirect idea: that very large impacts might focus seismic energy at their antipode and trigger volcanism there. Olympus Mons is not antipodal to any large basin; its antipode lies about 30° from the Hellas basin. But another Tharsis volcano is, which brings us to an interesting case (see Q4).


## Prompt 3

**Zvi:** I think Everest is taller than Olympus Mons. The question is where you start measuring from. If you start measuring from the Japan Trench, Mount Everest is taller.

**Claude:**

You are right about the key point: **it depends on where you start measuring.** But even with a generous starting point, Everest does not beat Olympus Mons.

**The numbers.**
- Everest: **8,849 m** above sea level.
- The **Japan Trench** reaches about **8 km** below sea level. From the bottom of the trench to the top of Everest is about **8.8 + 8 ≈ 17 km**.
- Even from the deepest point on the Earth, the **Challenger Deep** in the Mariana Trench (10.9 km), you get 8.85 + 10.9 ≈ **19.8 km**.
- Olympus Mons rises about **22 km** above the Martian datum, and **22–26 km** above its own surrounding plains.

So Olympus Mons remains taller even under the most favourable choice of base for Everest.

**But your general point is important: "height" has no unique definition.**

| measure | Everest | Olympus Mons |
|---|---|---|
| above the reference level (sea level / datum) | 8.85 km | about 22 km |
| above its own base | about 3.6–4.6 km (from the Tibetan Plateau); about 8 km (from the Indian plains) | about 22–26 km |
| relative to the planet's radius | 0.14% | 0.65% |

Measuring from a trench thousands of kilometres away is also not a fair base, because Everest does not stand on the trench. The fair comparison is base-to-summit. By that measure, the tallest mountain on the Earth is **Mauna Kea** (about 10.2 km from the ocean floor), and Olympus Mons is still more than twice as tall.

There is a nice physical check on these numbers. The maximum height of a mountain scales roughly as $`1/g`$. The ratio of surface gravities is $`g_\oplus/g_{\text{Mars}}=2.64`$, and the ratio Olympus Mons/Everest is $`21.9/8.85=2.47`$. The two tallest mountains are almost exactly in the ratio predicted by the gravity of their planets.

![Two small bar charts comparing Everest and Olympus Mons, in kilometres and as a percentage of planet radius.](fig/solar-highest-mountain-shape-asteroids-p03-1.svg)

*Figure 2. Everest and Olympus Mons compared two ways, with the numbers quoted in the dialogue. In absolute height above the reference level Olympus Mons is 2.5 times taller (about the ratio of Earth's to Mars' gravity); relative to its planet it is almost five times taller. From the floor of the Japan Trench Everest would be about 17 km.*


## Prompt 4

**Zvi:** Are there other examples where a volcano is located at the antipodal point of a crater formed by an asteroid impact?

**Claude:**

There are a few proposed examples, and one striking geometric coincidence on Mars. But none is proven to be cause and effect.

**Mars: Hellas and Alba Mons.**
- The **Hellas basin**, one of the largest impact basins in the Solar System (about 2,300 km across), is centred near 42° S, 70° E. Its antipode is at about **42° N, 110° W**.
- That is almost exactly the location of **Alba Mons** (Alba Patera), a huge, very flat volcano at the northern edge of Tharsis, about 40.5° N, 109.6° W.
- The idea that Hellas' seismic energy, focused at the antipode, fractured the crust there and helped magma reach the surface has been proposed and examined (Williams and Greeley 1994). The coincidence is remarkable. But Alba Mons is much younger than Hellas, which formed about 4 billion years ago. So the impact could at most have prepared the ground.

**Mercury: Caloris.** Exactly antipodal to the 1,550-km Caloris basin lies a region of **"hilly and lineated" (chaotic) terrain**, broken into hills and valleys. It is best explained by seismic waves from the Caloris impact converging at the antipode (Schultz and Gault 1975). This is the clearest antipodal effect known. But it is disrupted terrain, not a volcano.

**The Moon.** The antipodes of the Imbrium, Serenitatis and Crisium basins coincide with some of the strongest **crustal magnetic anomalies** and with bright "swirls" on the far side. These have been attributed to antipodal convergence of ejecta and impact plasma (Hood and Artemieva 2008). Again, not volcanoes.

**The Earth.**
- **Chicxulub and the Deccan Traps:** not antipodal, and the Deccan eruptions started before the impact (we discussed this earlier).
- Hagstrum (2005) argued that several hotspots and flood basalts have antipodal partners that might mark ancient oceanic impacts. The evidence is statistical and contested.
- A proposed buried crater under the Wilkes Land ice of Antarctica, from gravity data, has been linked to the Siberian Traps (von Frese et al. 2009). The crater itself is unconfirmed.

**A caution about coincidences.** With dozens of large volcanoes and dozens of large basins on each planet, some near-antipodal pairs are expected by chance. On the Earth, a random point lies within 6° of one of about 46 hotspots about 12% of the time. A real test needs a statistical comparison with random placements, and a physical mechanism with the right timing.


## Prompt 5

**Zvi:** What is the ratio between the electric force and the gravitational force?

**Claude:**

For two protons, the ratio of their electric repulsion to their gravitational attraction is
```math
\frac{F_e}{F_g}=\frac{e^2/(4\pi\varepsilon_0)}{G\,m_p^2}\approx1.24\times10^{36}.
```
Both forces fall off as $`1/r^2`$, so the ratio does not depend on the distance.

| pair | $`F_e/F_g`$ |
|---|---|
| proton–proton | $`1.24\times10^{36}`$ |
| electron–proton | $`2.27\times10^{39}`$ |
| electron–electron | $`4.17\times10^{42}`$ |

**Why does gravity rule the large-scale universe then?** Because matter is **electrically neutral** on large scales. Positive and negative charges cancel almost perfectly, while gravity is always attractive and adds up. In a small body, the electric forces between neighbouring atoms (chemical bonds) dominate. In a large body, the gravity of an enormous number of atoms (about $`10^{46}`$ in a 300-km asteroid) adds up and wins. The transition between the two regimes sets the size at which bodies become round. That is exactly what your next question is about.

![Three log-scale bars from about 10^36 to 10^42.](fig/solar-highest-mountain-shape-asteroids-p05-1.svg)

*Figure 3. Ratio of the electric to the gravitational attraction between two particles. Both forces fall off as 1/r², so the ratio is a pure number: about 10³⁶ for two protons and larger still for lighter electrons.*


## Prompt 6

**Zvi:** I would like to find this number from the following facts. First, assume that each asteroid has a radius of 300 km. Second, we can count the number of atoms and compute the gravitational force $`F_g`$. Third, we can say that the shape of an asteroid is determined by the dominant force: if $`R<200`$ km, the dominant force is the electric force; if $`R>300`$ km, the force that determines the shape is gravity, and the asteroid is a ball.

**Claude:**

That's a lovely idea: to **infer** the ratio $`F_e/F_g`$ from the size at which asteroids become round. It's in the spirit of Weisskopf's famous paper "Of atoms, mountains, and stars" (1975). Let me make it quantitative, and then we'll see how close it comes.

**1. The physical balance.** A body becomes round when the pressure from its own gravity exceeds the strength of its material, so the rock flows and the body relaxes into a sphere.
- The central pressure of a uniform sphere of density $`\rho`$ and radius $`R`$ is\
$`\displaystyle P_c=\frac{2\pi}{3}\,G\rho^2R^2.`$
- The strength of rock comes from electric forces between atoms (chemical bonds). An ideal estimate is the Coulomb energy per bond divided by the volume per atom:\
$`\displaystyle \sigma_{\text{ideal}}\sim\frac{e^2/(4\pi\varepsilon_0)}{a^4},`$\
where $`a`$ is the spacing between atoms.

**2. Counting atoms.** Write $`\rho=Am_p/a^3`$, where $`A`$ is the average atomic mass number. For silicate rock, SiO₂ has $`A=60/3=20`$. With $`\rho=3000`$ kg/m³, the spacing is $`a=2.23`$ Å, so a ball of $`R=300`$ km contains about $`10^{46}`$ atoms.

**3. Solving for the ratio.** Setting $`P_c=\eta\,\sigma_{\text{ideal}}`$, where $`\eta`$ is the ratio of real to ideal strength, and rearranging:
```math
\boxed{\frac{F_e}{F_g}=\frac{e^2}{4\pi\varepsilon_0Gm_p^2}=\frac{2\pi}{3}\,\frac{A^2}{\eta}\left(\frac{R_{\text{round}}}{a}\right)^2.}
```
The ratio of the forces is fixed by the ratio of the "rounding radius" to the atomic spacing, squared.

**4. Numbers** (with ideal strength, $`\eta=1`$):
```python
import numpy as np
G, mp, e, eps0 = 6.674e-11, 1.6726e-27, 1.602e-19, 8.854e-12
k = e**2 / (4*np.pi*eps0)
A, rho = 20.0, 3000.0
a = (A*mp/rho)**(1/3)                     # 2.23 Angstrom
for R_km in (200, 300, 400):
    R = R_km*1e3
    print(R_km, 2*np.pi/3 * A**2 * R**2 / a**2)
print(k/(G*mp**2))                        # the true value
```
```
true F_e/F_g (two protons) = 1.235e+36
R = 200 km: inferred F_e/F_g (eta=1) = 6.71e+32
R = 300 km: inferred F_e/F_g (eta=1) = 1.51e+33
```

**5. Interpretation.** With the 200–300 km transition you suggested, the method gives $`F_e/F_g\approx10^{33}`$, against the true $`1.24\times10^{36}`$. That is **within a factor of about 1,000**, from nothing but the shapes of asteroids and the size of atoms. That is an impressive result for such a simple argument, spanning 36 orders of magnitude.

**The missing factor of about 1,000 is physical, not an error.** Real rock is about a thousand times weaker than the ideal Coulomb estimate. The ideal strength is about 90 GPa; real rocks yield at about 100 MPa, because of cracks, grain boundaries and defects, and because over geological time rock creeps. Working backwards, the central pressure at $`R=300`$ km is **113 MPa**, which is just about the real strength of rock. Your numbers are therefore consistent with each other: the transition radius is right, and the ratio of real to ideal strength is $`\eta\approx10^{-3}`$.

**6. Check with real bodies.** Your 200–300 km thresholds match the observations well. Lineweaver and Norman (2010) call this the "potato radius": about **200 km for icy bodies** and about **300 km for rocky ones**.
- **Rocky:** Ceres ($`R\approx470`$ km) is round. Vesta (263 km) and Pallas (256 km) are not. Hygiea (about 217 km) is surprisingly round, probably because it reassembled after a giant impact (Vernazza et al. 2020).
- **Icy:** Saturn's moon Mimas, only 198 km in radius, is round because ice is weaker than rock.

![Left: two rising lines on a log scale with the true value as a dashed line crossing the lower-strength line. Right: five bodies by radius marked round or not.](fig/solar-highest-mountain-shape-asteroids-p06-1.svg)

*Figure 4. Left: the force ratio inferred from the size at which bodies become round, (2π/3)(A²/η)(R/a)², with silicate atoms (A = 20, spacing 2.23 Å). With ideal strength a 400 km rounding radius gives 2.7 × 10³³, 460 times too small; real rock is about a thousand times weaker than ideal, which closes the gap. Right: the rounding boundary is fuzzy, and ice rounds at smaller sizes than rock.*


## Prompt 7

**Zvi:** So what is $`F_e/F_g`$ under the assumption that if $`R>400`$ km, the shape of the asteroid is a ball?

**Claude:**

With $`R_{\text{round}}=400`$ km and the same assumptions ($`A=20`$, $`a=2.23`$ Å, ideal strength):
```math
\frac{F_e}{F_g}=\frac{2\pi}{3}\,A^2\left(\frac{R}{a}\right)^2\approx2.7\times10^{33}.
```
```
R = 400 km: central pressure 201 MPa; inferred F_e/F_g (eta=1) = 2.69e+33; true/inferred = 460
```

**How sensitive is the answer to the threshold?** The ratio scales as $`R^2`$, so moving the threshold from 300 to 400 km multiplies the result by $`(4/3)^2\approx1.8`$. That is a small change compared with the remaining gap to the true value, $`1.24\times10^{36}`$, now a factor of **about 460**. The corresponding "real" strength of rock would be about 200 MPa, still a very reasonable value for strong rock.

**What controls the answer, in order of importance:**
1. **The strength efficiency $`\eta`$.** It is about $`10^{-3}`$ and accounts for almost all of the gap. With it included, the true value is reproduced.
2. **The rounding radius $`R`$.** It enters squared. The difference between 300 and 400 km is a factor of 1.8.
3. **The composition** ($`A`$ and $`a`$). Ice instead of rock changes the answer by a factor of a few.

**A striking corollary.** If rock had its ideal strength ($`\eta=1`$), the true ratio $`1.24\times10^{36}`$ would require bodies of about **8,600 km radius** before gravity could round them. That is larger than the Earth! So only because real materials are weak are asteroids of a few hundred kilometres already round, and mountains on the Earth limited to about 9 km.

This connects back to the beginning of the conversation. The same balance, strength against the weight of rock, limits the height of mountains to $`h\sim\sigma/(\rho g)`$. That is why Olympus Mons is about 2.5 times taller than Everest, the ratio of the surface gravities of the Earth and Mars.
