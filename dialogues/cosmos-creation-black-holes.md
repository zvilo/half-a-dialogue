# The Creation of Black Holes

*Dark Matter and Dark Energy — On the Creation of Black Holes*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What did John Michell compute in 1783? How did he use Newtonian mechanics to predict “dark stars”?

**Claude:**

In a paper read to the Royal Society in 1783 (published 1784), the English clergyman and natural philosopher **John Michell** asked: could a star be so massive that its own light could not escape?

**His reasoning (Newtonian, with corpuscular light).** Light was thought of as particles subject to gravity. A particle launched from the surface of a star of mass $`M`$ and radius $`R`$ escapes only if its speed exceeds the escape velocity
```math
v_{\mathrm{esc}}=\sqrt{\frac{2GM}{R}} .
```
Setting $`v_{\mathrm{esc}}=c`$ gives the critical radius
```math
R=\frac{2GM}{c^2},
```
which, by coincidence, is the same formula as the Schwarzschild radius in general relativity.

**His numbers.** Michell considered a star with the **same density as the Sun**. Escape velocity scales with radius at fixed density ($`v_{\mathrm{esc}}\propto R`$). He concluded that a star about **500 times the Sun's radius** would hold back its light: light "would be made to return towards it by its own proper gravity".

**His remarkable insights:**
- Such "dark stars" would be **invisible**, but could be detected **through their gravitational effect on companions in binary systems**. That is exactly how stellar black holes were first found (Cygnus X-1, 1970s).
- He also proposed measuring the slowing of light from massive stars, a forerunner of gravitational redshift.

Laplace independently proposed the same idea in 1796, in his *Exposition du système du monde*, but dropped it from later editions once the wave theory of light took over.

**Caveat:** the Newtonian picture is conceptually wrong in an instructive way. Michell's light would rise and fall back, so an observer close enough could still see it. A general-relativistic black hole has an **event horizon** from which nothing reaches *any* outside observer.


## Prompt 2

**Zvi:** What did Oppenheimer and Snyder show in 1939 about the gravitational collapse of a massive star?

**Claude:**

**J. Robert Oppenheimer and Hartland Snyder (1939), "On Continued Gravitational Contraction."** They solved Einstein's equations exactly for the collapse of a **homogeneous, pressureless ball of dust**, the first dynamical model of black-hole formation.

**What they showed:**
1. **Collapse is unavoidable.** Once nuclear fuel is exhausted and if no pressure can support the star (they had just shown with Volkoff that neutron stars have a maximum mass), gravity wins. The star contracts indefinitely.
2. **For a comoving observer** (riding with the collapsing matter), the star collapses to zero radius in a **finite proper time**, of the order of the free-fall time $`\sim\sqrt{R^3/GM}`$: about a day for a star, much less for a dense core.
3. **For a distant observer**, the collapse **appears to freeze** as the surface approaches $`r_s=2GM/c^2`$. Light from the surface is redshifted more and more, exponentially fast, and the star fades from view. In their words, the star "tends to close itself off from any communication with a distant observer; only its gravitational field persists."
4. Implicitly, the exterior is the Schwarzschild solution, and the surface crosses $`r=r_s`$: what we now call the **event horizon** forms.

**Reception.** The paper was largely ignored for two decades. Einstein himself (1939) argued that such collapse couldn't occur, and World War II intervened. Only in the 1960s, with Wheeler, Penrose (singularity theorem, 1965) and the discovery of quasars and X-ray binaries, was it recognised as the birth of black-hole physics.

**Limitations:** no pressure, no rotation, perfect spherical symmetry. Penrose's 1965 theorem showed that the formation of a singularity, once a trapped surface forms, is **generic**, not an artefact of symmetry.


## Prompt 3

**Zvi:** What is the minimal mass of a star that ends its life as a black hole?

**Claude:**

There are two related numbers, and the honest answer has some uncertainty.

**1. The maximum mass of a neutron star (the black-hole threshold for the remnant).** A collapsed core heavier than the maximum neutron-star mass (the Tolman–Oppenheimer–Volkoff limit) must become a black hole. The exact value depends on the unknown equation of state of dense matter. Current constraints put it at about **2.2–2.4 solar masses**. The heaviest well-measured neutron stars are about $`2.0`$–$`2.35\,M_\odot`$ (for example PSR J0740+6620 at $`\approx2.08\,M_\odot`$). **The lightest known black holes** are about $`3`$–$`5\,M_\odot`$. Between about $`2.5`$ and $`5\,M_\odot`$ lies the so-called **mass gap**, which gravitational-wave detections (for example GW190814's $`2.6\,M_\odot`$ object) are now beginning to probe.

**2. The minimum initial mass of a star that ends as a black hole.** This is much less sharp.
- Very roughly: stars born with more than about **20–25 $`M_\odot`$** tend to form black holes, while stars of about 8–20 $`M_\odot`$ usually leave neutron stars after a supernova.
- **But it's not monotonic.** Detailed simulations show "islands of explodability": some 20–40 $`M_\odot`$ stars explode and leave neutron stars, while some lower-mass stars may collapse directly to black holes ("failed supernovae").
- **Mass loss** through winds, especially at high metallicity and in binaries, can strip very massive stars enough to leave neutron stars.
- **Observations:** the "red supergiant problem" (a lack of supernova progenitors above about $`17`$–$`18\,M_\odot`$) and candidate disappearing stars (N6946-BH1) suggest that some stars collapse to black holes without a bright explosion.

So: **remnant above about $`2.3\,M_\odot`$ means black hole**, and **progenitor above about $`20\,M_\odot`$ usually**, with important exceptions.

![Horizontal strip of three coloured bands on a log mass axis with a hatched exception region.](fig/cosmos-creation-black-holes-p03-1.svg)

*Figure 1. Rough remnant types by initial stellar mass, as described in the dialogue: below about 8 M☉ a white dwarf, about 8–20 M☉ usually a neutron star, above about 20–25 M☉ usually a black hole. Simulations show exceptions (hatched): some 20–40 M☉ stars explode and leave neutron stars, and some lower-mass stars may collapse directly.*


## Prompt 4

**Zvi:** Besides the collapse of a star, which other mechanisms can create black holes?

**Claude:**

Besides the core collapse of massive stars:

1. **Neutron-star mergers.** Two neutron stars merging can exceed the maximum neutron-star mass. The remnant of GW170817 (about $`2.7\,M_\odot`$) most likely collapsed to a black hole within a second.
2. **Accretion-induced collapse.** A neutron star accreting matter from a companion can be pushed over the limit.
3. **Black-hole mergers and runaway growth in dense clusters.** Repeated mergers can build heavier black holes, including possible intermediate-mass black holes ($`10^2`$–$`10^5\,M_\odot`$). GW190521 produced a $`\sim142\,M_\odot`$ remnant.
4. **Direct collapse of gas clouds** in the early universe: pristine gas in atomic-cooling halos could collapse directly into black holes of $`10^4`$–$`10^6\,M_\odot`$ ("heavy seeds") without forming stars first.
5. **Collapse of supermassive stars** or very massive Population III stars. Some very massive stars avoid pair-instability disruption and collapse directly.
6. **Primordial black holes**: formed in the very early universe from large density fluctuations, phase transitions or collapsing cosmic strings (next question).
7. **Hypothetical: high-energy particle collisions.** If extra dimensions lowered the fundamental gravity scale to TeV energies, colliders or cosmic rays could make microscopic black holes. No evidence so far.


## Prompt 5

**Zvi:** What are primordial black holes, and could they be part of the dark matter?

**Claude:**

**Primordial black holes (PBHs)** would have formed in the first fraction of a second after the Big Bang, **not from stars**. Regions with unusually large density fluctuations ($`\delta\rho/\rho\sim0.5`$ at horizon crossing) collapse directly. Proposed by Zel'dovich and Novikov (1967) and by Hawking (1971).

**Key property: any mass.** A PBH forming at time $`t`$ has roughly the mass inside the horizon then:
```math
M\sim\frac{c^3t}{G}\approx10^{15}\,\text{g}\times\frac{t}{10^{-23}\,\text{s}} .
```
So PBHs could range from Planck-scale masses to thousands of solar masses.

**Could they be the dark matter?** They are attractive candidates: non-baryonic in the cosmological sense (formed before nucleosynthesis), cold and collisionless. The current constraints are:
- **$`M\lesssim5\times10^{14}`$ g:** these would have evaporated by now through Hawking radiation. Slightly heavier ones are constrained by their evaporation products (gamma-ray background, CMB distortions).
- **$`10^{17}`$–$`10^{22}`$ g (asteroid mass, roughly $`10^{-16}`$–$`10^{-11}\,M_\odot`$): the "open window".** PBHs here could still make up all of the dark matter. Probing it is hard: microlensing becomes wave-optics limited, and Hawking radiation is too faint.
- **$`10^{-11}`$–$`10\,M_\odot`$:** microlensing surveys (Subaru HSC, OGLE, EROS, MACHO) limit them to a small fraction of the dark matter.
- **$`10`$–$`10^3\,M_\odot`$:** constrained by CMB accretion effects, dynamics of dwarf galaxies, and LIGO–Virgo merger rates. These allow at most a sub-percent to percent fraction.

**Summary:** PBHs could be all of the dark matter only in the asteroid-mass window; elsewhere they could be at most a fraction. They remain interesting as seeds for supermassive black holes and as possible sources of some gravitational-wave events.


## Prompt 6

**Zvi:** Could particle accelerators such as the Large Hadron Collider create microscopic black holes? Why was this considered safe?

**Claude:**

**Could the LHC create them?** Only if gravity is much stronger at short distances than standard physics allows. In ordinary 4D gravity, making a black hole needs collision energies near the Planck scale, $`\sim10^{19}`$ GeV, about $`10^{15}`$ times the LHC's 13.6 TeV. Some theories with **large extra dimensions** (Arkani-Hamed, Dimopoulos & Dvali 1998) lower the effective Planck scale to TeV energies. In that case the LHC could produce microscopic black holes, which would evaporate almost instantly through Hawking radiation.

**Experiments.** ATLAS and CMS searched for their signatures (high-multiplicity events) and found none. This rules out the lowest fundamental scales in those models.

**Why it was considered safe** (LHC Safety Assessment Group 2008; Giddings & Mangano 2008):
1. **Cosmic rays do it already.** Cosmic rays have hit Earth, the Sun and other astronomical bodies for billions of years with centre-of-mass energies far above the LHC's. Nature has run the "experiment" about $`10^{5}`$ times over on Earth alone.
2. **The argument doesn't rely on Hawking radiation.** Suppose microscopic black holes were stable. Some produced by cosmic rays would be slow enough to be captured by very dense objects (**white dwarfs and neutron stars**). If they could grow and swallow such stars, those stars would not survive for billions of years. They do, so dangerous stable black holes are excluded.
3. **Growth would be astronomically slow anyway.** Even a stable micro black hole in Earth would take far longer than the age of the solar system to accrete significant mass, in the models considered.

So safety rested on observational facts (the survival of the Earth, the Sun, white dwarfs and neutron stars), not on unproven theory.


## Prompt 7

**Zvi:** What is the smallest possible black hole, and how quickly would it evaporate through Hawking radiation?

**Claude:**

**The smallest possible black hole.** In ordinary general relativity there is no minimum: any mass has a Schwarzschild radius. But for $`M`$ near the **Planck mass**,
```math
m_P=\sqrt{\frac{\hbar c}{G}}\approx2.18\times10^{-8}\ \text{kg},
```
the Schwarzschild radius becomes comparable to the Planck length ($`1.6\times10^{-35}`$ m), and quantum gravity takes over. Whether a "Planck relic" remains or the hole evaporates completely is unknown. **The minimum is about $`10^{-8}`$ kg, if the concept applies at all.**

**Evaporation time.** Hawking radiation makes a black hole lose mass at a rate proportional to $`M^{-2}`$. Integrating, and counting only photon emission:
```math
t_{\mathrm{evap}}=\frac{5120\pi G^2M^3}{\hbar c^4}\approx8.4\times10^{-17}\ \text{s}\times\Big(\frac{M}{1\ \text{kg}}\Big)^3 .
```
| mass | evaporation time |
|---|---|
| Planck mass, $`2\times10^{-8}`$ kg | $`\sim10^{-39}`$ s (meaningless; quantum gravity) |
| 1 kg | $`\sim10^{-16}`$ s |
| $`2\times10^{5}`$ kg (a large ship) | about 1 second |
| $`\sim2\times10^{11}`$ kg (a mountain) | about the age of the universe (13.8 Gyr) |
| 1 solar mass | $`\sim10^{67}`$ years |

Including emission of other particles (neutrinos, gravitons and, at high temperatures, quarks and gluons) raises the "evaporating today" mass to about $`5\times10^{11}`$ kg ($`5\times10^{14}`$ g). That is why primordial black holes below this mass are constrained by searches for their final bursts.

**The temperature** is $`T=\hbar c^3/(8\pi GMk_B)\approx6\times10^{-8}\,\text{K}\times(M_\odot/M)`$. Small black holes are hot. In its last second, a black hole radiates at energies far above the LHC's.

![Straight rising log-log line of evaporation time versus mass with five labelled points.](fig/cosmos-creation-black-holes-p07-1.svg)

*Figure 2. Evaporation time t ≈ 8.4 × 10⁻¹⁷ s × (M/1 kg)³ (photon emission only, as in the dialogue). A black hole of about 2 × 10¹¹ kg, the mass of a mountain, formed in the Big Bang would be finishing now; stellar black holes outlive everything.*


## Prompt 8

**Zvi:** How did the supermassive black holes at the centers of galaxies grow so large so early in the history of the universe?

**Claude:**

This is one of the major open problems, sharpened recently by the James Webb Space Telescope.

**The observations:**
- Quasars powered by black holes of $`\sim10^9\,M_\odot`$ are seen at redshift $`z\approx7.5`$, less than 700 million years after the Big Bang (for example Bañados et al. 2018).
- JWST has found accreting black holes at $`z\approx10`$–$`11`$ (400–500 Myr after the Big Bang), with masses of $`10^6`$–$`10^7\,M_\odot`$ (GN-z11, Maiolino et al. 2024; UHZ1, detected in X-rays). It also found many "little red dots", apparently over-massive black holes relative to their host galaxies.

**Why it's hard.** Accretion is limited by radiation pressure (the **Eddington limit**). At that limit, with radiative efficiency $`\epsilon\approx0.1`$, a black hole grows exponentially with an e-folding (Salpeter) time
```math
t_{\mathrm{Sal}}\approx0.45\ \text{Gyr}\times\frac{\epsilon}{1-\epsilon}\approx50\ \text{Myr}.
```
Growing from a $`100\,M_\odot`$ stellar seed to $`10^9\,M_\odot`$ takes $`\ln(10^7)\approx16`$ e-folds, about **800 Myr of uninterrupted Eddington accretion**. That is barely possible at $`z\approx7`$, and impossible for the JWST objects at $`z\approx10`$.

**Proposed solutions:**
1. **Heavy seeds:** direct collapse of pristine gas clouds to $`10^4`$–$`10^5\,M_\odot`$ black holes. This saves about 7–10 e-folds. UHZ1's mass relative to its host fits this picture.
2. **Super-Eddington accretion:** in dense, gas-rich environments, radiation can be trapped and advected inward ("slim disks"), allowing growth faster than Eddington for episodes.
3. **Mergers:** runaway collisions in dense star clusters build intermediate-mass seeds.
4. **Primordial black holes as seeds:** born massive, with a head start.
5. **Lower radiative efficiency** (slowly spinning holes) shortens $`t_{\mathrm{Sal}}`$.

The JWST results favour **heavy seeds and/or super-Eddington growth**. How common each channel is, and how the "little red dots" fit in, are among the most active questions in astrophysics today.


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** The objects themselves: collapsing stars, neutron-star mass limits, gravitational-wave detections, microlensing limits, JWST's high-redshift black holes. It also contains a hypothetical Universe (extra dimensions, Planck relics) where the Universe vertex hasn't spoken yet.

**Discourse $`\mathcal D`$.** A historical chain of models: Michell's Newtonian dark star (1783) → Oppenheimer–Snyder collapse (1939) → TOV mass limits → Hawking radiation (1974) → modern seed-formation theory. Each step corrected the previous one. Michell's formula $`R=2GM/c^2`$ survived, while his physics (light falling back) did not.

**Learner $`\mathcal L`$.** You, following that chain chronologically, and then pressing on the boundary questions: the smallest black hole, LHC safety, early supermassive black holes.

**Dynamics:**
- **Historical scaffolding worked well.** Starting from Michell lets the learner see which parts of a theory survive revision (the formula, the binary detection method) and which do not (the mechanism). That is a classic example of how $`\mathcal D`$ evolves under pressure from $`\mathcal U`$.
- **Questions 6–7 brought in a different kind of knowledge:** *risk reasoning*. The LHC safety argument is an argument from observation (white dwarfs and neutron stars survive), not from theory. It is a valuable lesson in how scientists reason when a theory (Hawking radiation) is unverified.
- **Question 8 ended at the live frontier**, where $`\mathcal U`$ (JWST) is currently ahead of $`\mathcal D`$. The learner can see a discourse being revised in real time.
- **What could strengthen the $`\mathcal L`$–$`\mathcal U`$ edge:** computing things directly. For example: Michell's 500-solar-radius figure from $`v_{\mathrm{esc}}\propto R`$ at fixed density; the evaporation-time table from $`t\propto M^3`$; or the Eddington growth time from $`10^2`$ to $`10^9\,M_\odot`$. Each is a few lines of arithmetic, and would turn received facts into reconstructed ones.
