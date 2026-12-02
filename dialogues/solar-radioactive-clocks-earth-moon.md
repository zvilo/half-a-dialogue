# Radioactive Clocks on the Earth and the Moon

*The Solar System — Radioactive Clocks on the Earth and the Moon*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I would like to talk about the fact that the material of the Earth and the material of the Moon look very similar.

**Claude:**

Yes, this is one of the most surprising discoveries of modern planetary science, and it has become a puzzle for theories of the Moon's origin.

**What is similar.** In the isotopic "fingerprints" that distinguish material from different parts of the Solar System, the Moon and the Earth's mantle are practically identical:
- **Oxygen.** Bodies in the Solar System differ in the relative abundance of the stable isotopes ¹⁶O, ¹⁷O and ¹⁸O. Mars and the various meteorite groups each have their own signature, measured as Δ¹⁷O. The Moon and the Earth agree to within a few parts per million (Young et al. 2016). Herwartz et al. (2014) reported a tiny difference of about 12 ppm. Later studies found a much smaller difference or none, and noted variations among lunar samples (Cano et al. 2020).
- **Titanium** isotopes (⁵⁰Ti) agree to within a few ppm (Zhang et al. 2012).
- **Chromium, silicon and tungsten** isotopes are also very similar. The small differences in ¹⁸²W are explained by different amounts of material added after the Moon formed (Touboul et al. 2015; Kruijer et al. 2015).

**What is different.**
- **Iron.** The Moon has a tiny core, about 1–3% of its mass, against 32% for the Earth.
- **Volatiles.** The Moon is strongly depleted in volatile elements (K, Na, Zn, Rb). The isotopes of zinc and potassium in lunar rocks are *heavier*, which points to evaporation in a very hot event (Wang and Jacobsen 2016).

**Why it is a puzzle.** In the classic giant-impact simulation, most of the Moon comes from the impactor, Theia, not from the Earth. Theia formed elsewhere in the Solar System and should have had a different isotopic signature, as Mars does. The near-identity therefore requires one of the following:
- very thorough mixing, for example in a vaporised **synestia**;
- an impactor of the same composition as the Earth;
- a more violent impact on a fast-spinning Earth;
- **several smaller impacts**, each forming a small moonlet from mostly Earth material. The moonlets later merged (Rufu, Aharonson and Perets 2017).

Which direction interests you more: the origin models, or the isotopes themselves?


## Prompt 2

**Zvi:** I believe that there were several collisions. That is one thing. The second thing we need to notice is that, according to general relativity, time passed differently on the Earth and on the Moon: gravity at the surface of the Earth is much stronger, so time passes more slowly. This means that if we check radioactive isotopes, the elapsed time is not exactly the same.

**Claude:**

Two good points. The first one is a serious scientific hypothesis. The second is correct physics, though with a small refinement and a surprise in the size of the effect.

**1. Several collisions.** Your idea has been developed in detail. Rufu, Aharonson and Perets (2017), at the Weizmann Institute and the Technion, simulated a sequence of about 20 smaller impacts, rather than one giant one. Each impact forms a small moonlet from a debris disk made largely of *Earth* material. The moonlets migrate outward and merge into one Moon. Because each disk is mostly Earth material, this naturally explains the isotopic similarity. It is one of the main alternatives to the single giant impact. What remains open is whether the moonlets merge efficiently rather than being lost or colliding with the Earth.

**2. General relativity: yes, clocks on the Earth's surface run slower.**
- **A refinement.** What matters is not the strength of gravity (the acceleration $`g`$) but the **gravitational potential** $`\Phi`$, how deep the clock sits in the gravity well. The rate of a clock relative to a distant observer is
  ```math
  \frac{d\tau}{dt}\approx1+\frac{\Phi}{c^2}-\frac{v^2}{2c^2},
  ```
  where $`\Phi<0`$ is the potential and $`v`$ the clock's speed.
- **The Earth's surface.** $`\Phi/c^2\approx-GM_E/(R_Ec^2)\approx-7.0\times10^{-10}`$.
- **The Moon's surface.** The Moon's own well is much shallower, $`-GM_M/(R_Mc^2)\approx-3.1\times10^{-11}`$. The Moon also sits in the Earth's well, which at the Moon's distance contributes only $`-1.2\times10^{-11}`$.

So clocks on the Moon run **faster** than clocks on the Earth by roughly $`6.5\times10^{-10}`$, about **56 microseconds per day**. Over 4.5 billion years, a radioactive clock on the Moon would therefore show about **3 years more** elapsed time than an identical one on the Earth.

That is correct in principle, but notice the size: 3 years out of 4.5 billion. Whether anyone could measure this is the real question.


## Prompt 3

**Zvi:** The main question is: has anyone seen a difference between the radioactive clocks of the Moon and the Earth?

**Claude:**

**No. And with current techniques, no one could.** Let me explain why on two levels: precision, and a subtle point about what radioactive clocks can measure.

**1. Precision.** The best radiometric ages for the oldest rocks have uncertainties of millions of years:
- the oldest terrestrial mineral, a Jack Hills zircon from Western Australia: **4.404 ± 0.008 billion years** (Wilde et al. 2001);
- a lunar ferroan anorthosite, sample 60025: **4.360 ± 0.003 billion years** (Borg et al. 2011);
- lunar zircons have been used to argue for a Moon as old as about **4.51 billion years** (Barboni et al. 2017).

So the relative precision is about $`10^{-3}`$ to $`10^{-4}`$. The relativistic effect is $`6.5\times10^{-10}`$, a **million times smaller** than the uncertainties. In addition, the decay constants themselves (for example of ²³⁸U, ⁸⁷Rb, ⁴⁰K) are known only to about 0.1% or worse.

**2. A deeper problem: we don't know the true formation times independently.** A radioactive clock in a rock measures that rock's own elapsed proper time. To see a relativistic difference between the Earth and the Moon, you would have to know that two samples started their clocks at the **same moment**, and then compare their readings today. But the formation times of the Earth's and the Moon's rocks are exactly what we are trying to measure. The difference of 40–150 million years between, say, the oldest Earth zircons and lunar anorthosites reflects geology (when the rocks crystallised), not relativity.

**3. Comparing clocks within one sample doesn't help.** Different radioactive systems in the same rock (U–Pb, Rb–Sr, Sm–Nd) are all slowed by **exactly the same factor**. This is a consequence of the equivalence principle: all physical processes in a given place run on the local proper time. So ratios between them show nothing. Only a comparison with a clock *elsewhere* reveals the dilation.

**4. Gravitational time dilation itself is extremely well tested** with atomic clocks:
- a hydrogen maser on a rocket (Gravity Probe A, 1976), to $`7\times10^{-5}`$ of the predicted effect (Vessot et al. 1980);
- two Galileo satellites in eccentric orbits, to about $`2\times10^{-5}`$ (Delva et al. 2018; Herrmann et al. 2018);
- optical clocks separated in height by **33 cm** (Chou et al. 2010) and even by **a millimetre** (Bothwell et al. 2022).

And the kinematic time dilation of **radioactive decay** has been seen directly. Muons circulating at 99.94% of the speed of light in a storage ring live 29 times longer (Bailey et al. 1977).

So the effect is real, but in rocks it is buried far below the measurement noise.

![Log-scale bars: three uncertainties near one in a thousand and one tiny orange bar near one in a billion.](fig/solar-radioactive-clocks-earth-moon-p03-1.svg)

*Figure 1. Why no radiometric date can show relativistic time dilation between the Earth and the Moon: the best relative age uncertainties (blue) are about 10⁻³–10⁻⁴, while the predicted rate difference (orange) is 6.5 × 10⁻¹⁰.*


## Prompt 4

**Zvi:** When you say that oxygen is stable, what do you mean?

**Claude:**

**A "stable" isotope is one whose nucleus does not decay**, or more precisely, has never been observed to decay.

**Oxygen's isotopes.** Oxygen has three stable isotopes:

| isotope | protons + neutrons | natural abundance |
|---|---|---|
| ¹⁶O | 8 + 8 | 99.76% |
| ¹⁷O | 8 + 9 | 0.04% |
| ¹⁸O | 8 + 10 | 0.20% |

Their numbers stay constant forever (barring nuclear reactions), unlike radioactive isotopes such as ¹⁴C or ⁴⁰K.

**So oxygen is a fingerprint, not a clock.** Oxygen isotopes are used to tell *where* material comes from, not *when* it formed. Two processes change the ratios:
- **Mass-dependent fractionation.** Evaporation, condensation and chemical reactions slightly favour lighter or heavier isotopes. The change in ¹⁷O/¹⁶O is about half the change in ¹⁸O/¹⁶O, because the mass difference is half as large.
- **Mass-independent differences.** Different regions of the early solar nebula inherited different proportions of ¹⁶O, through photochemistry and the mixing of presolar material. This deviation from the mass-dependent line, called **Δ¹⁷O**, is a planetary "birthmark": it cannot be changed by ordinary geological processes. That is why the Earth–Moon match in Δ¹⁷O is so significant.

**How stable is "stable"?** For oxygen, the decay of ¹⁶O is energetically forbidden. Strictly speaking, if the proton itself decays, nothing is absolutely stable. But experiments show that the proton lifetime is longer than about $`10^{34}`$ years, $`10^{24}`$ times the age of the universe.

![Three parallel sloping lines; blue dots for Earth and Moon on the lowest line; an arrow marks the vertical offset.](fig/solar-radioactive-clocks-earth-moon-p04-1.svg)

*Figure 2. The oxygen three-isotope plot (schematic). Ordinary processes shift ¹⁷O about half as much as ¹⁸O, so samples from one body fall on one line; bodies that formed from different material sit on parallel lines, offset by Δ¹⁷O. Earth and Moon share the same line, which is what makes their similarity so striking.*


## Prompt 5

**Zvi:** What about carbon-14?

**Claude:**

**Carbon-14 is a radioactive clock, but a very short one.** It is the wrong clock for this question, and the reason is instructive.

- **Production.** ¹⁴C is made continuously in the upper atmosphere, when neutrons from cosmic rays hit nitrogen: $`n+{}^{14}\text{N}\to{}^{14}\text{C}+p`$.
- **Decay.** It decays back to nitrogen with a **half-life of 5,730 years**.
- **Use.** Living organisms exchange carbon with the atmosphere. When they die the exchange stops, and the ¹⁴C decays. This makes it a superb clock for archaeology, but only back to about **50,000 years**, roughly ten half-lives. After that too little is left to measure.

**For the Earth–Moon question:**
1. **Any ¹⁴C present 4.5 billion years ago is gone.** That is almost 800,000 half-lives.
2. **On the Moon, ¹⁴C is produced today** in the top metre or so of the surface, by cosmic rays splitting oxygen nuclei in the rock. It is used to measure how long lunar samples and meteorites have been exposed at the surface, or how long a meteorite has lain on the Earth. These are "exposure ages" of thousands to millions of years.
3. **Relativity makes no difference here.** For a ¹⁴C clock running for 50,000 years, the relativistic difference between the Earth and the Moon would be about $`6.5\times10^{-10}\times50{,}000\ \text{yr}\approx1`$ second.

For the age of the Earth and the Moon you need **long-lived** clocks, with half-lives comparable to billions of years:

| system | half-life |
|---|---|
| ²³⁸U → ²⁰⁶Pb | 4.47 Gyr |
| ²³⁵U → ²⁰⁷Pb | 0.70 Gyr |
| ⁴⁰K → ⁴⁰Ar | 1.25 Gyr |
| ⁸⁷Rb → ⁸⁷Sr | 49.6 Gyr |
| ¹⁴⁷Sm → ¹⁴³Nd | 106 Gyr |

There are also short-lived "extinct" clocks, such as ¹⁸²Hf → ¹⁸²W (half-life 8.9 Myr). These record events in the first tens of millions of years, including the formation of the Moon.

![Three S-shaped decay curves on a log time axis, from carbon-14 at left to potassium-40 at right.](fig/solar-radioactive-clocks-earth-moon-p05-1.svg)

*Figure 3. Fraction of the parent isotope remaining against time. Carbon-14 is gone after about 50,000 years, so it says nothing about the Moon; hafnium-182 records the first tens of millions of years (such as the Moon's formation); potassium-40 and similar long-lived clocks span the whole age of the Solar System.*


## Prompt 6

**Zvi:** And what is the answer in the case of the Moon versus the Earth?

**Claude:**

**Using the right clocks, what do we find for the Moon and the Earth?**

**Ages.**
- **The Moon.**
  - Estimates of its formation range from about **4.51 billion years** (from zircons, Barboni et al. 2017) to about **4.35–4.45 billion years** (from the crystallisation of the lunar crust, e.g. 4.360 ± 0.003 Ga for sample 60025, Borg et al. 2011).
  - The Hf–W system says the Moon formed **more than about 50 million years** after the start of the Solar System (4.567 Ga).
  - Whether the Moon is "old" (4.51) or "young" (4.35–4.45) is an active debate.
- **The Earth.**
  - The oldest surviving minerals are Jack Hills zircons, **4.40 billion years** old.
  - The oldest rocks are about 4.0 billion years old (the Acasta gneiss in Canada).
  - The Earth's overall age, from lead isotopes and meteorites, is about **4.54 billion years**.

**Is there a difference between Earth and Moon clocks?** The dating results differ by tens of millions of years. But those differences come from **geological history**: when each rock crystallised, and how the Earth's surface was recycled. They do not come from relativity. The relativistic effect, about **3 years** over the whole history, is about $`10^{-6}`$ of the uncertainties.

**What the clocks do show** is consistent with the Moon forming in a giant impact (or impacts) involving an already largely formed Earth. The Earth then lost almost all of its earliest crust by recycling, while the Moon preserved its early crust.

So the honest answer is that **no difference attributable to time dilation has been observed, and none could be observed** with existing methods. The clocks agree with general relativity, trivially, because the effect is too small to show.


## Prompt 7

**Zvi:** *At this point, the conversation moved from choosing the right clock to looking for the experiment.*

**Claude:**

Sure. Let's turn to the experiment: what has actually been measured, and what could be.


## Prompt 8

**Zvi:** Two remarks. First, what about molecules, and the half-life of molecules? Second, can you look for potassium? Did someone do the experiment?

**Claude:**

**1. Molecules and half-lives.**
- **Molecules don't have radioactive half-lives** of their own. A molecule falls apart (dissociates) because of chemistry: heat, light, collisions or radiation. Its lifetime depends on the environment, not on an intrinsic clock.
- If a molecule contains a radioactive nucleus, the **nucleus** decays with its own half-life. The molecule is then destroyed, because one atom becomes a different element.
- **Can chemistry change a nuclear half-life?** Almost never, because the nucleus is tiny and shielded. The exceptions are decays involving the atom's own electrons:
  - **Electron capture.** Beryllium-7 decays by capturing one of its own electrons. Its decay rate changes by about 0.1–1% depending on the chemical environment. When encapsulated in a C₆₀ fullerene cage, it decays about 0.8% faster (Ohtsuki et al. 2004).
  - **Fully ionised atoms.** Neutral ¹⁸⁷Re has a half-life of 42 billion years. Stripped of all its electrons, it decays in **33 years**, because the electron can be emitted into an empty bound orbit (Bosch et al. 1996). This matters inside stars, not in rocks.

**2. Potassium.** Potassium-40 is a beautiful choice, because it decays in two ways:
- **89.3%** by β⁻ decay to ⁴⁰Ca;
- **10.7%** by electron capture (and a little β⁺) to ⁴⁰Ar.

The half-life is **1.25 billion years**. Because the argon branch involves electron capture, chemistry could in principle affect it very slightly. In silicate minerals the effect is negligible.

**Has anyone done the experiment?**
- **⁴⁰Ar/³⁹Ar dating of lunar samples** has been done extensively since Apollo, giving ages from about 3.1 to 4.4 billion years for different rocks and impact melts. It is one of the main tools for dating lunar basins.
- **But nobody has done a relativistic comparison** of potassium clocks on the Earth and the Moon. The reasons are those of Q3: the effect is about $`6.5\times10^{-10}`$, the precision of Ar–Ar ages is about $`10^{-3}`$, and the ⁴⁰K decay constant itself is uncertain at the 0.1–1% level.
- **Related experiments** tested whether decay rates vary with the environment. Jenkins et al. (2009) claimed that decay rates vary by about 0.1% with the Earth–Sun distance. Careful follow-up measurements did not confirm it (Norman et al. 2009; Pommé et al. 2016). Decay rates are constant to better than about $`10^{-5}`$ over the year.


## Prompt 9

**Zvi:** Can you try to compute the time dilation from the data measured on the lunar samples and compare it to the data measured on the Earth?

**Claude:**

Yes. I computed the clock rates on the Earth's geoid and on the Moon's surface relative to the coordinate time of the solar-system barycentre. The model uses circular orbits for the Earth–Moon barycentre around the Sun and for the Earth and the Moon around their barycentre, averaged over 19 years.

```python
import numpy as np
c = 2.99792458e8
GM_S, GM_E, GM_M = 1.32712440018e20, 3.986004418e14, 4.9048695e12
AU, D_EM = 1.495978707e11, 3.844e8
R_M = 1.7374e6
W0 = 6.26368534e7                   # Earth geoid potential (gravity + rotation), m^2/s^2
YEAR, MONTH = 365.25636 * 86400, 27.321661 * 86400

t = np.linspace(0, 19 * YEAR, 4_000_001)    # 19 years: averages the monthly terms
w_y, w_m = 2*np.pi/YEAR, 2*np.pi/MONTH
B = AU * np.stack([np.cos(w_y*t), np.sin(w_y*t)])           # barycentre
Bv = AU * w_y * np.stack([-np.sin(w_y*t), np.cos(w_y*t)])
f = GM_M / (GM_E + GM_M)
u = np.stack([np.cos(w_m*t), np.sin(w_m*t)]); uv = w_m * np.stack([-np.sin(w_m*t), np.cos(w_m*t)])
E, Ev = B - f*D_EM*u, Bv - f*D_EM*uv                          # Earth centre
M, Mv = B + (1-f)*D_EM*u, Bv + (1-f)*D_EM*uv                  # Moon centre
rE, rM = np.linalg.norm(E, axis=0), np.linalg.norm(M, axis=0)
vE2, vM2 = (Ev**2).sum(0), (Mv**2).sum(0)

LE = (GM_S/rE + GM_M/D_EM + W0 + vE2/2) / c**2     # Earth-surface clock slowing
LM = (GM_S/rM + GM_E/D_EM + GM_M/R_M + vM2/2) / c**2   # Moon-surface clock slowing
diff = LE - LM
print(diff.mean(), diff.mean()*86400*1e6, "us/day;", diff.mean()*4.5e9, "years in 4.5 Gyr")
```

**Results.** Each entry is the fractional slowing of the clock, divided by $`c^2`$:

| term | Earth surface | Moon surface |
|---|---|---|
| Sun's potential | 9.8706 × 10⁻⁹ | 9.8706 × 10⁻⁹ |
| potential of the other body | 1.4 × 10⁻¹³ (Moon) | 1.15 × 10⁻¹¹ (Earth) |
| own potential (Earth: geoid incl. rotation) | 6.969 × 10⁻¹⁰ | 3.14 × 10⁻¹¹ |
| orbital speed $`v^2/2`$ | 4.9353 × 10⁻⁹ | 4.9410 × 10⁻⁹ |
| **total** | **1.5503 × 10⁻⁸** | **1.4855 × 10⁻⁸** |

```
Moon clock gains on Earth clock: mean rate 6.4842e-10 = 56.02 microseconds per day
monthly oscillation of the rate difference: +/- 3.14e-10
accumulated over 4.5 Gyr: 2.92 years
```

**The result: a clock on the Moon gains 56.02 µs per day on a clock on the Earth.** This agrees exactly with the detailed relativistic analysis by Ashby and Patla (2024) for NASA, who obtained 56.02 µs/day. That calculation is the basis for the planned "Coordinated Lunar Time" for future lunar navigation.

**Comparison with the rock data.** Over 4.5 billion years, a lunar radioactive clock would read about **2.9 years more** than an identical terrestrial clock started at the same moment. The uncertainties of the oldest ages are 3–10 million years, a million times larger. Two corrections, both too small to matter:
- The Moon was closer in the past, which deepens the Earth's potential at the Moon. At 30 Earth radii it would be $`2.3\times10^{-11}`$ instead of $`1.2\times10^{-11}`$, changing the 2.9 years by a few percent.
- Terrestrial minerals formed at depth, where the potential is slightly lower. At 100 km depth that adds about $`1\times10^{-11}`$.


## Prompt 10

**Zvi:** What about the influence of the Sun?

**Claude:**

**The Sun's influence is large on both clocks but almost identical for the two.** In the table above, the Sun contributes the biggest terms: its potential at 1 AU ($`9.87\times10^{-9}`$) and the orbital speed around it ($`4.94\times10^{-9}`$). Together they are about **20 times** larger than the Earth's own effect. Both the Earth and the Moon orbit the Sun at the same mean distance, so these terms **cancel in the comparison**.

What remains are **periodic** effects:
- **Monthly.** At new moon the Moon is about 384,000 km closer to the Sun than the Earth, and at full moon farther away. Its orbital velocity around the Earth (about 1 km/s) adds to, then subtracts from, the 29.8 km/s orbital velocity around the Sun. This makes the Moon's clock run alternately faster and slower by up to **±3 × 10⁻¹⁰**. The potential part contributes only ±2.5 × 10⁻¹¹; most of it comes from the velocity cross term. Integrated over half a month, this makes the Moon clock run ahead and behind by about **±130 µs**, but it **averages out** over each month.
- **Annual.** The Earth's orbit is eccentric (0.0167). Both clocks speed up and slow down together by about ±1.6 × 10⁻¹⁰ over the year, so this cancels in the comparison too.
- **The long-term average difference** due to the Sun is below $`10^{-13}`$, negligible compared with $`6.5\times10^{-10}`$.

On a possible influence of the Sun on decay rates themselves (the Jenkins claim mentioned before): careful measurements have not confirmed it.

So, apart from monthly wiggles, the Sun does not change the answer.


## Prompt 11

**Zvi:** Yes, let's do that. I suspect that time dilation on the Moon is in fact larger than on the Earth, because of the rotation and because the Moon is closer to the Sun.

**Claude:**

That's a natural guess, but the computation shows the opposite. Both of the effects you mention are small, and one of them averages out.

1. **Rotation.**
   - The Moon rotates very slowly, once in 27.3 days, so its surface moves at only about **4.6 m/s** at the equator. That gives a time dilation of $`v^2/2c^2\approx10^{-16}`$, negligible.
   - The **Earth** rotates fast: 465 m/s at the equator, $`v^2/2c^2\approx1.2\times10^{-12}`$. So rotation slows Earth clocks *more* than Moon clocks. (On the geoid, the rotation and the gravitational potential combine so that all clocks at sea level tick at the same rate. That is why the geoid potential $`W_0`$ in my calculation includes rotation.)
   - The Moon's **orbital** motion around the Earth, at 1 km/s, does slow lunar clocks by $`5.7\times10^{-12}`$. That is a hundred times smaller than the main effect.
2. **Closer to the Sun.** The Moon is closer to the Sun than the Earth for half of each month and farther away for the other half. On average the distances are equal, and the difference averages to below $`10^{-13}`$ (see the previous answer).
3. **What dominates** is the depth of the Earth's own gravity well. A clock on the Earth's surface sits at $`\Phi/c^2=-7.0\times10^{-10}`$. A clock on the Moon sits at about $`-4.3\times10^{-11}`$, combining the Moon's own well and the Earth's well at the Moon's distance. Moon clocks are therefore *less* dilated.

**So time dilation is larger on the Earth**, by about $`6.5\times10^{-10}`$, which is 56 µs per day. I'm happy to do the full breakdown term by term so we can see each contribution separately.


## Prompt 12

**Zvi:** Yes, let's do that. I would really like to know where the time dilation is larger.

**Claude:**

Here is the full breakdown, from the calculation in Q9. It gives the fractional rate of each clock relative to the barycentric coordinate time of the Solar System, and their difference. A positive difference means the Earth clock runs slower.

| source of time dilation | Earth clock | Moon clock | Earth − Moon |
|---|---|---|---|
| Sun's gravitational potential | 9.8706 × 10⁻⁹ | 9.8706 × 10⁻⁹ | ≈ 0 (< 10⁻¹³) |
| speed around the Sun (incl. monthly motion) | 4.9353 × 10⁻⁹ | 4.9410 × 10⁻⁹ | −5.7 × 10⁻¹² |
| potential of the companion body | 1.4 × 10⁻¹³ | 1.15 × 10⁻¹¹ | −1.1 × 10⁻¹¹ |
| own gravity (and rotation) | 6.969 × 10⁻¹⁰ | 3.14 × 10⁻¹¹ | **+6.65 × 10⁻¹⁰** |
| **total** | **1.5503 × 10⁻⁸** | **1.4855 × 10⁻⁸** | **+6.48 × 10⁻¹⁰** |

**Answer: time dilation is larger on the Earth.** A clock on the Moon runs faster by $`6.48\times10^{-10}`$:
- **56 microseconds per day**;
- about **20 milliseconds per year**;
- about **2.9 years over 4.5 billion years**.

The single dominant term is the depth of the Earth's gravity well at its surface. The Sun's effects are 20 times larger in absolute terms but cancel between the two bodies. The Moon's orbital motion and the Earth's potential at the Moon's distance reduce the difference by only about 3%.

**Why this matters today.** Navigation on and around the Moon (the Artemis programme, lunar GPS-like systems) needs exactly this correction. 56 µs per day corresponds to a ranging error of about **17 km per day** if ignored. This is why NASA and other agencies are defining a "Coordinated Lunar Time".

**For the original question**, the radioactive clocks of the Moon have indeed run slightly faster than those of the Earth, by 2.9 years out of 4.5 billion. Your intuition that time runs differently on the two bodies was right. Only the direction was reversed in Q11, and the size is far below what rocks can record.

![Horizontal bars: three near zero, one long blue bar for own gravity, and an orange total bar nearly as long.](fig/solar-radioactive-clocks-earth-moon-p12-1.svg)

*Figure 4. Term-by-term difference in clock rate between the Earth's geoid and the Moon's surface, from the dialogue's barycentric calculation. The Sun's effects are larger in absolute size but nearly cancel; the depth of the Earth's well makes Earth clocks run slower by 6.48 × 10⁻¹⁰, 56 µs per day or about 2.9 years over 4.5 billion years.*
