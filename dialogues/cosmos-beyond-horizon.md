# Beyond the Horizon

*Dark Matter and Dark Energy — Beyond the Visible Horizon*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the difference between the age of the universe and the radius of the observable universe? Why is the radius larger than 13.8 billion light-years?

**Claude:**

**The age** of the universe is about **13.8 billion years**: the time since the hot Big Bang, measured along the worldline of a comoving observer like us.

**The radius of the observable universe** is the *present* distance (the "proper distance today") to the most distant matter whose light could have reached us since the beginning. In ΛCDM it is about **46.5 billion light-years** (about 14.3 Gpc).

**Why it's larger than 13.8 billion light-years.** Space expanded while the light was travelling:
1. Light emitted long ago, close to us, travelled through space that kept stretching behind and ahead of it.
2. The source has meanwhile receded much further, because of the expansion.
3. The distance to it **today** is therefore far more than $`c`$ times the travel time.

Mathematically, the comoving distance light travels since $`t=0`$ is
```math
D=c\int_0^{t_0}\frac{dt}{a(t)}=c\int_0^\infty\frac{dz}{H(z)}\approx3.2\,\frac{c}{H_0}\approx46.5\ \text{Gly}.
```
The factor $`\frac{1}{a(t)}`$ is large at early times, when $`a`$ was small, so early light "covers" more of today's distance.

**This doesn't violate relativity.** Nothing moves *through* space faster than light. Distant regions recede faster than $`c`$ because space itself expands, and special relativity's speed limit applies to local relative motion.

![Two rising curves versus redshift on a log axis: comoving distance levelling at about 46 Gly and light-travel distance at about 13.7 Gly, with the Hubble radius as a dotted line.](fig/cosmos-beyond-horizon-p01-1.svg)

*Figure 1. Distance to a source as a function of its redshift in the standard ΛCDM model. The light-travel distance (orange) can never exceed 13.8 billion light-years, but the source has receded while the light travelled: its distance today (blue) approaches about 46 billion light-years. Most of the growth happens at redshifts below the CMB.*


## Prompt 2

**Zvi:** What is the Hubble volume, and how is it different from the observable universe?

**Claude:**

**The Hubble volume** is the sphere around us of radius equal to the **Hubble radius**
```math
R_H=\frac{c}{H_0}\approx14.5\ \text{billion light-years}.
```
At that distance, the recession velocity from Hubble's law, $`v=H_0d`$, equals $`c`$.

**The differences:**
| | Hubble sphere | observable universe | event horizon |
|---|---|---|---|
| radius today | $`\approx14.5`$ Gly | $`\approx46.5`$ Gly | $`\approx16.5`$ Gly |
| meaning | recession speed $`=c`$ | farthest matter whose light has *ever* reached us | farthest events whose light emitted *now* will *ever* reach us |

- **We see beyond the Hubble sphere.** Galaxies now receding faster than light can still be observed, because their light was emitted when they were inside our (smaller) past Hubble sphere, and the Hubble radius has been growing. Most galaxies at $`z>1.5`$ are receding faster than $`c`$ today.
- **The event horizon** is set by dark energy. Light emitted today by galaxies more than about 16.5 Gly away will never reach us. In the far future, the observable universe will be dominated by our Local Group, as everything else crosses the event horizon.

So the Hubble volume is a kinematic boundary, the observable universe is an observational one, and the event horizon is a causal one.


## Prompt 3

**Zvi:** What is the cosmic microwave background, and why is it the oldest light we can see?

**Claude:**

**The cosmic microwave background (CMB)** is thermal radiation filling the universe, with a nearly perfect black-body spectrum at **$`T=2.7255`$ K** (COBE/FIRAS). It is isotropic to one part in $`10^5`$, and its tiny fluctuations are the seeds of all structure.

**Why it's the oldest light we can see.** In the early universe (temperature above about 3000 K), matter was an ionised **plasma**. Photons scattered constantly off free electrons, so the universe was **opaque**, like the inside of the Sun. About **380,000 years** after the Big Bang (redshift $`z\approx1090`$), the plasma cooled enough for electrons and protons to form neutral hydrogen (**recombination**). With no free electrons, photons stopped scattering (**decoupling**), and the universe became transparent.

The CMB photons we detect last scattered at that moment, on the **surface of last scattering**. Any light emitted earlier was scattered and thermalised into the same background, so its information was erased. **We cannot see any earlier with light.** Since then, the expansion has stretched the radiation's wavelength by about a factor of 1100, from about 3000 K (near-infrared and visible light) to 2.7 K (microwaves).

The surface of last scattering is at a comoving distance of about 45.5 Gly, just inside the 46.5-Gly particle horizon. Almost all of the observable universe's radius was already "covered" by light in the first 380,000 years.

![A single smooth black-body hump peaking near 160 GHz.](fig/cosmos-beyond-horizon-p03-1.svg)

*Figure 2. Planck spectrum of the cosmic microwave background at 2.7255 K. It is light released about 380,000 years after the Big Bang, when the universe became transparent, stretched by a factor of about 1,100 into microwaves.*


## Prompt 4

**Zvi:** Can gravitational waves or neutrinos let us see further back in time than light?

**Claude:**

**Yes, in principle.** Both decoupled much earlier than photons, so they carry information from before recombination.

**Neutrinos.**
- They stopped interacting with the hot plasma about **1 second** after the Big Bang (temperature about 1 MeV). That left a **cosmic neutrino background** (CνB) with a predicted temperature of $`T_\nu=(4/11)^{1/3}T_\gamma\approx1.95`$ K.
- **Indirect evidence** is strong: the CMB power spectrum and Big Bang nucleosynthesis both measure its effect (the effective number of neutrino species $`N_{\mathrm{eff}}\approx3`$).
- **Direct detection** is extremely hard (the neutrinos carry about $`10^{-4}`$ eV). Proposals such as PTOLEMY (neutrino capture on tritium) aim at it.
- Supernova neutrinos (SN 1987A) show that neutrino astronomy is possible, but not yet for the cosmic background.

**Gravitational waves.**
- Gravity decoupled from everything essentially at the **Planck time**. Gravitational waves pass through even the primordial plasma.
- **Primordial gravitational waves from inflation** would leave a characteristic **B-mode polarisation** pattern in the CMB. Current bounds: tensor-to-scalar ratio $`r<0.036`$ (BICEP/Keck 2021). Future experiments (Simons Observatory, LiteBIRD, CMB-S4) aim at $`r\sim10^{-3}`$.
- A stochastic background from phase transitions or cosmic strings could be detected by pulsar timing arrays (which in 2023 reported evidence for a nanohertz background, most likely from supermassive black-hole binaries) or by future detectors (LISA, Einstein Telescope).

**A subtle point: "further back in time" is not the same as "further in space".** Even if we could see back to $`t\approx0`$ with gravitational waves, the visible region would grow only from about 45.5 to about 46.5 Gly in comoving radius, a few percent. The new information is about **earlier epochs** (inflation, phase transitions), not about vastly more distant regions. Light, neutrinos and gravitational waves all travel at (or near) $`c`$ and share the same causal horizon.

![Three horizontal bars on a log time axis starting at about 1e-32 s, 1 s and 1e13 s and ending today.](fig/cosmos-beyond-horizon-p04-1.svg)

*Figure 3. Each messenger is released when the universe becomes transparent to it: light at about 380,000 years, neutrinos at about one second, and gravitational waves, in principle, from the earliest moments. Bars run from that epoch to today on a logarithmic time axis (schematic).*


## Prompt 5

**Zvi:** If the universe is homogeneous and isotropic, as the cosmological principle assumes, what can we infer about the regions beyond the horizon?

**Claude:**

**The cosmological principle**: on large scales the universe is **homogeneous** (the same everywhere) and **isotropic** (the same in all directions). Observations strongly support it *within* our horizon: the CMB is isotropic to $`10^{-5}`$, galaxy surveys show homogeneity above about 100 Mpc, and number counts of distant radio sources match.

**What it lets us infer beyond the horizon**, if it holds globally:
- Regions beyond our horizon have the **same laws, the same composition** ($`\approx5\%`$ baryons, $`27\%`$ dark matter, $`68\%`$ dark energy), **the same statistical distribution** of galaxies and structures, and **the same history**: they are at the same cosmic time, with the same temperature of their own CMB.
- Observers there see their own observable universe, statistically identical to ours.
- The global geometry is extrapolated from our local curvature measurement: flat to within $`|\Omega_k|<0.002`$. If exactly flat and homogeneous, the universe is infinite, or a very large flat manifold with non-trivial topology.

**Constraints that do reach beyond the horizon (weakly):**
- **Curvature:** $`|\Omega_k|<0.002`$ implies that if the universe is a closed 3-sphere, its radius of curvature is at least about 20 times the Hubble radius ($`R_H/\sqrt{|\Omega_k|}`$).
- **The Grishchuk–Zel'dovich effect:** large inhomogeneities just beyond the horizon would imprint a CMB quadrupole. The observed small quadrupole limits fluctuations on super-horizon scales.

But inside our horizon, these are inferences from a *principle*, not observations.


## Prompt 6

**Zvi:** Is the claim that the universe looks the same beyond the horizon a scientific claim? Can it be falsified?

**Claude:**

**Partly.** It is a scientific *hypothesis* with some testable consequences, but in its full form (that the universe is the same everywhere, including regions forever causally disconnected) it cannot be directly falsified.

**What can be tested:**
1. **Homogeneity within our horizon:** tested (and confirmed) by galaxy surveys, the CMB, and the kinetic Sunyaev–Zel'dovich effect. The kSZ effect even tests whether *distant* observers would see an isotropic CMB, constraining void models.
2. **Super-horizon effects:** a large inhomogeneity beyond the horizon would produce a CMB dipole/quadrupole anomaly (Grishchuk–Zel'dovich), or a "dark flow" of clusters. Claims of dark flow (Kashlinsky et al.) are disputed and not confirmed by Planck.
3. **Curvature and topology:** a finite topology smaller than the observable universe would produce matched circles in the CMB. None have been found, which bounds the size of the universe from below.
4. **Bubble collisions:** if our region is a bubble in an eternally inflating space, collisions with other bubbles could leave disk-like CMB signatures (searched for by Feeney et al. 2011; none found).

**What can't be tested:** whether regions far beyond any possible causal contact (beyond our future light cone, forever) resemble ours. For those, the cosmological principle is an **extrapolation justified by simplicity and the Copernican principle** ("we are not special"). It is similar to assuming that physical laws were the same a billion years ago, but with less possibility of checking.

**A fair summary** (in the spirit of George Ellis): the claim is *scientific* where it makes predictions for our past light cone, and *methodological or philosophical* beyond it.


## Prompt 7

**Zvi:** Could the universe beyond the horizon be very different from what we see, for example, in the multiverse scenario of eternal inflation?

**Claude:**

**Yes. In eternal inflation, the universe beyond our horizon is expected to be very different.**

**Eternal inflation** (Vilenkin 1983; Linde 1986; Guth): in many inflationary models, the inflating "false vacuum" expands faster than it decays. Inflation ends in some regions (**pocket or bubble universes**, like ours), but continues forever elsewhere. The result is an infinite, fractal-like multiverse of bubbles.

**How bubbles could differ:**
- **Different vacua:** combined with the **string theory landscape** (perhaps $`10^{500}`$ or more vacua), different bubbles could have different low-energy physics: particle masses, coupling constants, even the number of large dimensions and the value of the cosmological constant.
- **Different initial conditions:** different amounts of matter, and different curvature (each bubble's interior is an open, negatively curved universe in Coleman–De Luccia tunnelling).
- **Even within our bubble,** beyond our horizon, the universe would look like ours (inflation homogenised it), but at distances vastly larger than the observable universe it ends at a bubble wall.

**Implications:**
- The cosmological principle would hold *locally* (within our bubble, up to enormous distances) but fail *globally*.
- **Anthropic reasoning** becomes relevant: we necessarily find ourselves in a bubble compatible with observers. Weinberg (1987) used this to *predict* a small positive cosmological constant before it was discovered.
- **The measure problem:** in an infinite multiverse, defining probabilities ("what fraction of bubbles have property X?") is notoriously ambiguous. That makes predictions hard.

**Evidence?** None directly. Possible signatures: bubble collisions in the CMB (not seen so far), and slight negative curvature ($`\Omega_k`$ slightly positive, i.e. an open bubble; current data are consistent with flatness). Eternal inflation remains a theoretically motivated but untested picture.


## Prompt 8

**Zvi:** Is the question “What lies beyond the horizon?” a question of physics or of metaphysics?

**Claude:**

**It sits on the boundary,** and where you draw the line depends on what you count as a scientific question.

**The argument for physics:**
- Physical theories that are tested within our horizon (inflation, quantum field theory, general relativity) make **predictions** about what lies beyond it. If a theory passes enough tests here, its predictions about there are rational to believe, as we trust general relativity's description of black-hole interiors that we can never observe.
- Some beyond-horizon hypotheses have **indirect observational consequences**: curvature, the CMB quadrupole, bubble collisions, the anthropic prediction of $`\Lambda`$. These partially test them.
- Science routinely accepts claims about unobservable things (the cores of stars, the distant past) when they follow from well-tested theories.

**The argument for metaphysics:**
- Regions beyond our future light cone can **never** affect any observation, even in principle. Claims about them cannot be falsified in Popper's sense.
- Different theories can agree on everything inside the horizon and differ only outside. Choosing between them then rests on non-empirical criteria: simplicity, elegance, "naturalness". Ellis and Silk (2014) warned that accepting such criteria risks "the integrity of physics".
- The multiverse's measure problem means it often cannot assign definite probabilities, which undermines even indirect testing.

**A useful middle position:**
- **Physics** covers what our theories predict and how those predictions can be checked, even partially and indirectly.
- **Metaphysics** covers which of several empirically equivalent pictures is "real".
- "What lies beyond the horizon?" starts as physics (extrapolating tested theories) and becomes metaphysics exactly when no observation, even in principle, could distinguish the answers.

**Historically,** questions have moved from metaphysics into physics as new probes appeared: the age of the universe, the composition of stars. Gravitational waves and neutrinos may move parts of this question too.


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** The observable universe and its horizons: the CMB, neutrino and gravitational-wave backgrounds, curvature measurements. Crucially, the dialogue is *about the limits* of $`\mathcal U`$: where observation ends, and what remains accessible beyond, partially or not at all.

**Discourse $`\mathcal D`$.** Cosmology (FLRW horizons, the CMB, inflation, eternal inflation, the string landscape), and philosophy of science (falsifiability, the Copernican principle, Ellis's critique, Weinberg's anthropic prediction).

**Learner $`\mathcal L`$.** You, moving from technical distinctions (age versus radius; Hubble volume versus observable universe) to epistemology (is this physics or metaphysics?).

**Dynamics:**
- **The technical first half built the tools for the philosophical second half.** Distinguishing three horizons (Hubble, particle, event) and three messengers (light, neutrinos, gravitational waves) made it possible to state *precisely* what is unobservable. Without that precision, "beyond the horizon" questions tend to be vague.
- **A key insight** (prompt 4): new messengers let us see *earlier*, but not much *further*. The region we can ever observe grows only by a few percent. This sharpened the boundary between observable and inferred, and it set up prompts 5–8.
- **The learner's questions tracked the logic of scientific justification:** inference by principle (5), testability (6), competing theories (7), demarcation (8). That is a coherent arc from physics to philosophy, and the answers resisted a simplistic verdict.
- **What could be added:** a quantitative exercise, such as computing the particle horizon $`\int dz/H(z)`$ numerically for ΛCDM, or the minimum radius of curvature allowed by $`|\Omega_k|<0.002`$. That would let the learner own the numbers (46.5 Gly, 45.5 Gly, $`20\,R_H`$) that carry the argument, strengthening the $`\mathcal L`$–$`\mathcal U`$ edge.
