# Dark Matter

*Dark Matter and Dark Energy — Dark Matter, Regular Matter, and Dark Energy*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the evidence for dark matter? Can you explain galaxy rotation curves and gravitational lensing?

**Claude:**

Several independent lines of evidence point to far more gravitating mass than we can see.

**1. Galaxy rotation curves.** For a star in a circular orbit of radius $`r`$ around a galaxy, Newtonian gravity gives
```math
\frac{v^2}{r}=\frac{GM(< r)}{r^2}\quad\Longrightarrow\quad v(r)=\sqrt{\frac{GM(< r)}{r}} .
```
If the mass were concentrated where the light is, then outside the visible disk $`M(< r)\approx`$ const, and $`v`$ should fall like $`r^{-1/2}`$ (Keplerian decline, as for the planets). Instead, Vera Rubin, Kent Ford and others (1970s), and radio observations of hydrogen gas far beyond the stars, found **flat rotation curves**: $`v(r)\approx`$ const out to large radii. That requires $`M(< r)\propto r`$, so there must be mass growing linearly with radius, well beyond the visible galaxy. This is a "dark halo".

**2. Galaxy clusters.** Zwicky (1933) found that galaxies in the Coma cluster move too fast to be bound by the visible mass (virial theorem). Hot X-ray gas in clusters, held in place by gravity, confirms that clusters contain about 5–6 times more mass than all their baryons.

**3. Gravitational lensing.** Mass bends light (general relativity), so the distortion of background galaxies maps the *total* mass, luminous or not.
- **Strong lensing:** multiple images and arcs around massive clusters.
- **Weak lensing:** small statistical shape distortions, giving mass maps of clusters and of the large-scale structure.
- **The Bullet Cluster** (Clowe et al. 2006): two colliding clusters. The hot gas, which holds most of the baryons, was slowed and stays in the middle. The lensing mass peaks sit with the galaxies, offset from the gas. The dominant mass passed through without colliding, as collisionless dark matter would.

**4. The cosmic microwave background.** The relative heights of the acoustic peaks measure the baryon density and the total matter density separately. They require about five times more non-baryonic matter than baryons.

**5. Structure formation.** Starting from the tiny fluctuations seen in the CMB ($`\sim10^{-5}`$), the observed galaxies and clusters could not have formed in time from baryons alone. Baryons were coupled to radiation until recombination. Dark matter, which decouples earlier, provides gravitational wells for baryons to fall into.

The strength of the case is that these probes are independent, at very different scales and epochs, and they agree on roughly the same amount of dark matter.

![Three curves of orbital speed versus radius: a flat total, a falling dashed visible-only curve, and a rising dotted halo curve.](fig/cosmos-dark-matter-p01-1.svg)

*Figure 1. An illustrative galaxy model (not fitted to data). The visible disc alone would give speeds falling as 1/√r beyond its edge; observed curves stay flat, which a dark halo with mass growing as r provides.*


## Prompt 2

**Zvi:** According to current measurements, what fractions of the energy of the universe are baryonic matter, dark matter, and dark energy?

**Claude:**

The standard reference values come from the **Planck satellite (2018)** analysis of the CMB, combined with other data, in the ΛCDM model:

| component | fraction of today's energy density |
|---|---|
| dark energy ($`\Omega_\Lambda`$) | $`\approx68.5\%`$ |
| dark matter ($`\Omega_c`$) | $`\approx26.5\%`$ |
| baryonic ("ordinary") matter ($`\Omega_b`$) | $`\approx4.9\%`$ |
| radiation (photons + neutrinos) | $`\approx0.01\%`$ |

So ordinary matter is less than 5% of the total, and only about $`1/6`$ of all matter. Of the ordinary matter, most is in diffuse gas between galaxies, not in stars.

**Two caveats as of today:**
- The **Hubble tension**: local measurements of the expansion rate ($`H_0\approx73`$ km/s/Mpc from Cepheids and supernovae) disagree with the CMB-inferred value ($`\approx67`$–$`68`$) at high significance. The fractions above assume the ΛCDM fit.
- **Is dark energy constant?** Baryon acoustic oscillation results from DESI (2024–25), combined with CMB and supernova data, show a 2.8–4.2σ preference for dark energy that *evolves* with time, rather than being a pure cosmological constant. If confirmed, the percentages above would remain roughly right today, but the physics of the 68% would change.

![One stacked bar: large violet dark-energy segment, blue dark-matter segment, thin orange ordinary-matter segment.](fig/cosmos-dark-matter-p02-1.svg)

*Figure 2. The energy budget of the universe from the Planck 2018 ΛCDM fit: about 68.5% dark energy, 26.5% dark matter and 4.9% ordinary (baryonic) matter; radiation today is about 0.01%. These fractions assume the ΛCDM model (see the Hubble tension).*


## Prompt 3

**Zvi:** If dark matter interacts only through gravity, how is it distributed in a galaxy compared with ordinary matter?

**Claude:**

Very differently, because dark matter can't lose energy by radiating.

**Ordinary matter** collides, heats up, radiates and **cools**. Cooling gas loses energy but keeps its angular momentum, so it settles into a thin rotating **disk** and fragments into stars. That's why galaxies have thin disks, spiral arms and dense centres.

**Dark matter** (if it interacts only gravitationally) is collisionless. It can't radiate or cool, so it stays in an extended, roughly **spherical (or triaxial) halo**:
- **Size:** about 10 times the radius of the visible disk. The Milky Way's halo extends to about 200–300 kpc.
- **Profile:** simulations give the Navarro–Frenk–White profile, $`\rho(r)\propto\big[(r/r_s)(1+r/r_s)^2\big]^{-1}`$. It falls like $`r^{-1}`$ near the centre and like $`r^{-3}`$ far out. In between, it behaves like $`r^{-2}`$ (an isothermal sphere), which is what produces flat rotation curves.
- **Mass:** about 85–95% of a galaxy's total mass, but spread so thinly that its *local* density is tiny. Near the Sun, $`\rho_{\mathrm{DM}}\approx0.3`$–$`0.4`$ GeV/cm³, about one proton mass per three cubic centimetres. That is roughly $`10^{-2}\,M_\odot/\text{pc}^3`$, compared with about $`0.1\,M_\odot/\text{pc}^3`$ for stars and gas in the disk.
- **Substructure:** smaller subhalos orbit inside, some hosting dwarf galaxies.

**Consequences:**
- In the **inner** parts of large galaxies (and in the solar system), baryons dominate. In the **outer** parts and in dwarf galaxies, dark matter dominates.
- Around the solar system, the dark matter inside the orbit of Neptune adds up to a negligible mass (an asteroid's worth). It has no measurable effect on planetary orbits.

**Open issues at small scales:** the core–cusp problem (dwarfs often show flat cores rather than the predicted cusps), the "too big to fail" problem, and the diversity of rotation curves. These may reflect baryonic feedback, or dark matter that is not perfectly collisionless (self-interacting or "fuzzy" dark matter).


## Prompt 4

**Zvi:** Suppose that, like Newton, we do not know that dark matter exists. Assume that the ratio of dark matter to dark energy is $`\alpha`$ in general and $`\alpha_l`$ in our solar system. Which law of gravity would we infer from observations, and how would it depend on $`\alpha`$ and $`\alpha_l`$?

**Claude:**

An interesting thought experiment. Let me make it precise, because the answer comes out cleanly: we would infer **Newton's law plus a Hooke-type term**, whose sign and strength depend on $`\alpha`$.

**Assumptions.** On the scale of interest, model dark matter and dark energy as uniform backgrounds with densities $`\rho_{\mathrm{DM}}`$ and $`\rho_\Lambda`$, and ratio $`\alpha=\rho_{\mathrm{DM}}/\rho_\Lambda`$. Dark energy has pressure $`p=-\rho_\Lambda c^2`$. In general relativity, the "active gravitational mass density" is $`\rho+3p/c^2`$. For dark energy it is $`-2\rho_\Lambda`$, which is *repulsive*.

**Newtonian limit.** Around a body of (visible) mass $`M`$, the acceleration at distance $`r`$ is
```math
g(r)=-\frac{GM}{r^2}-\frac{4\pi G}{3}\rho_{\mathrm{DM}}\,r+\frac{8\pi G}{3}\rho_\Lambda\,r
=-\frac{GM}{r^2}\ +\ \frac{4\pi G}{3}\rho_\Lambda\,(2-\alpha)\,r .
```
So someone who knew only about $`M`$ would infer the law
```math
\boxed{\;F(r)=-\frac{GMm}{r^2}+k\,m\,r,\qquad k=\frac{4\pi G}{3}\rho_\Lambda(2-\alpha)\;}
```
- If $`\alpha>2`$, the extra term is **attractive**: gravity seems to get "stronger" at large distances. That is the dark-matter signature.
- If $`\alpha<2`$, it is **repulsive**: an accelerating expansion. That is the dark-energy signature.
- At $`\alpha=2`$, the two exactly cancel.

**Cosmic value.** $`\alpha\approx\Omega_c/\Omega_\Lambda\approx0.39<2`$, so on the largest scales the net effect is repulsive. That is the accelerating expansion we observe.

**Local value.** $`\rho_{\mathrm{DM}}\approx7\times10^{-22}`$ kg/m³, while $`\rho_\Lambda\approx6\times10^{-27}`$ kg/m³, so $`\alpha_l\approx10^{5}\gg2`$. The extra term is attractive, with $`k\approx2\times10^{-31}`$ s⁻². Compare the Sun's pull at 1 AU, $`GM_\odot/r^3\approx4\times10^{-14}`$ s⁻²: the correction is about $`10^{-17}`$ of Newtonian gravity. A Newton in our solar system would infer an exact inverse-square law, as Newton did.

**At galactic scales**, the dark matter is not uniform but concentrated in halos with $`\rho\propto r^{-2}`$. That gives $`M_{\mathrm{DM}}(< r)\propto r`$, and an inferred law $`g\approx-\frac{GM}{r^2}-\frac{v_\infty^2}{r}`$: an extra $`1/r`$ force. That is precisely the flat-rotation-curve law that MOND tries to explain by modifying gravity itself.

**The lesson.** The law we infer depends on the *ratio* of the hidden components *on the scale we observe*: inverse-square in the solar system, an extra $`1/r`$ in galaxies, an extra repulsive $`+r`$ term cosmologically. Without knowing about dark components, we would conclude that "gravity is scale-dependent".

![Three force curves: all strongly attractive at small r, then differing at large r: rising above zero, flat, or more negative.](fig/cosmos-dark-matter-p04-1.svg)

*Figure 3. The force law a Newton who knew nothing of dark components would infer, F = −GMm/r² + kmr with k ∝ (2 − α), α the ratio of dark matter to dark energy densities on that scale. For α > 2 the extra term is attractive (dark-matter signature); for α < 2 it is repulsive, as on the largest scales today (α ≈ 0.39).*


## Prompt 5

**Zvi:** How does modified Newtonian dynamics (MOND) try to explain the same observations without dark matter?

**Claude:**

**MOND** (Modified Newtonian Dynamics; Milgrom 1983) proposes that Newton's law breaks down at very **small accelerations**, below a new constant
```math
a_0\approx1.2\times10^{-10}\ \text{m/s}^2 .
```
- **For $`a\gg a_0`$** (solar system, Earth): ordinary Newtonian dynamics, $`a=a_N=GM/r^2`$.
- **For $`a\ll a_0`$** (outskirts of galaxies): "deep MOND", $`a=\sqrt{a_N\,a_0}`$.

**Flat rotation curves follow at once.** In the deep-MOND regime,
```math
\frac{v^2}{r}=\sqrt{\frac{GM}{r^2}a_0}\quad\Longrightarrow\quad v^4=GMa_0 ,
```
independent of $`r`$. So rotation curves are flat, and the asymptotic speed is set by the **baryonic** mass alone. This is the **baryonic Tully–Fisher relation** ($`M_b\propto v^4`$), which is observed to be remarkably tight (McGaugh et al. 2000). More generally, the **radial acceleration relation**, observed acceleration against Newtonian-baryonic acceleration (McGaugh, Lelli & Schombert 2016), follows a single curve across many galaxies, as MOND predicts.

**Strengths:** MOND *predicts* individual galaxy rotation curves from the visible mass distribution, with essentially one parameter. Dark-matter models have to reproduce this regularity through feedback and halo physics.

**Weaknesses:**
- **Galaxy clusters:** MOND still needs extra unseen mass, perhaps a factor of 2.
- **The CMB acoustic peaks and large-scale structure:** these need something that behaves like collisionless matter in the early universe. The relativistic theory AeST (Skordis & Złośnik 2021) can fit the CMB by adding new fields, which effectively reintroduce a dark-matter-like component.
- **Relativistic versions.** TeVeS (Bekenstein 2004) was strongly constrained when GW170817 showed that gravitational waves travel at the speed of light.
- **The Bullet Cluster:** a lensing mass offset from the baryons is hard to explain without collisionless matter.

So MOND is phenomenologically successful in galaxies, and has trouble on larger scales, where dark matter is most successful.


## Prompt 6

**Zvi:** Is there an observation that can distinguish between dark matter and a modification of the law of gravity?

**Claude:**

Yes. Several observations discriminate, because dark matter is a *substance* (it can be separated from baryons), while modified gravity is a *law* (it follows the baryons).

1. **Colliding clusters (Bullet Cluster and others).** The lensing mass follows the collisionless galaxies, not the dominant baryonic gas. In a modified-gravity theory with no dark matter, the gravitational field should centre on the baryons. This is widely seen as strong evidence for dark matter, though MOND advocates point to cluster-scale residual mass that MOND needs anyway.

2. **Galaxies without dark matter.** Some ultra-diffuse galaxies (for example NGC 1052-DF2, van Dokkum et al. 2018) appear to have little or no dark matter. In dark-matter theory that's possible (a galaxy stripped of its halo). In pure MOND, every galaxy with the same baryons should show the same "extra" gravity, though MOND's external-field effect complicates this.

3. **The CMB third peak and the matter power spectrum.** These need non-baryonic matter at $`z\sim1100`$, before galaxies existed. Baryons alone, with any MOND-like law, struggle to reproduce them without extra fields.

4. **Wide binary stars.** Pairs of stars separated by thousands of AU have internal accelerations below $`a_0`$, so MOND predicts about 20–40% faster orbital velocities. Analyses of Gaia data have reached conflicting conclusions: some claim a MOND signal (Chae 2023), while a careful analysis (Banik et al. 2024) found Newtonian behaviour and strongly disfavoured MOND. This is an active and important test.

5. **Gravitational waves.** GW170817 showed that gravitational waves and light travel at the same speed to within $`10^{-15}`$. That ruled out many relativistic MOND theories (those in which gravitons and photons follow different metrics).

6. **Direct detection.** A detected dark-matter particle (in underground detectors, at colliders, or through annihilation signals) would settle the question. No convincing detection yet.

**Balance today:** dark matter (ΛCDM) explains the large scales, while MOND-like regularities in galaxies remain a puzzle that dark-matter models must explain. Wide binaries and cluster lensing are where decisive tests are happening.


## Prompt 7

**Zvi:** How does the balance between matter and dark energy determine the geometry and the fate of the universe?

**Claude:**

Through the **Friedmann equation**. For a homogeneous, isotropic universe with scale factor $`a(t)`$:
```math
H^2=\Big(\frac{\dot a}{a}\Big)^2=\frac{8\pi G}{3}\rho-\frac{kc^2}{a^2}+\frac{\Lambda c^2}{3}.
```
Define $`\Omega_i=\rho_i/\rho_c`$, with critical density $`\rho_c=3H^2/8\pi G`$. Then
```math
\Omega_m+\Omega_\Lambda+\Omega_r+\Omega_k=1,\qquad\Omega_k=-\frac{kc^2}{a^2H^2}.
```

**Geometry** is set by the total density:
- $`\Omega_{\mathrm{total}}>1`$: closed, positively curved (a 3-sphere);
- $`\Omega_{\mathrm{total}}=1`$: flat;
- $`\Omega_{\mathrm{total}}<1`$: open, negatively curved (hyperbolic).

Observationally, $`\Omega_k=0.001\pm0.002`$ (Planck plus BAO): **flat** to within 0.2%. Inflation predicts exactly this.

**Fate** is set by the competition between matter (whose density dilutes like $`a^{-3}`$ and decelerates the expansion) and dark energy (constant density, which accelerates it):
- **Matter only:** a closed universe recollapses (Big Crunch); flat or open universes expand forever, ever more slowly.
- **With a cosmological constant:** matter dominated early (deceleration); dark energy took over about 6 billion years ago (acceleration began when $`\rho_\Lambda=\rho_m/2`$, since the active density of dark energy is $`-2\rho_\Lambda`$). The future is **exponential expansion** forever, approaching de Sitter space. Galaxies outside our local group will eventually disappear beyond our cosmic event horizon.
- **If dark energy evolves** (as DESI hints):
  - $`w<-1`$ ("phantom"): density grows, ending in a **Big Rip** in finite time;
  - $`w`$ rising above $`-1/3`$ in the future: expansion could stop accelerating, and in some models even reverse.

The key point is that with a cosmological constant, **geometry and fate decouple**. In a matter-only universe, "closed" meant "recollapses". With Λ, even a closed universe can expand forever. So measuring the curvature no longer determines the fate; the nature of dark energy does.

![Diagram with a falling solid line, a rising dashed line and a star near (0.3, 0.7).](fig/cosmos-dark-matter-p07-1.svg)

*Figure 4. The matter–dark-energy plane. The solid line separates open from closed geometry; above the dashed line (q₀ < 0) the expansion accelerates. The measured universe sits on the flat line, in the accelerating region.*


## Prompt 8

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** The physical cosmos as measured: rotation curves, lensing maps, the Bullet Cluster, CMB peaks, wide binaries, the expansion history. In this dialogue $`\mathcal U`$ is unusually *data-rich and contested*. Several measurements (the Hubble tension, DESI's evolving dark energy, wide-binary tests) are live, so the Universe vertex keeps pushing back.

**Discourse $`\mathcal D`$.** Two competing canons: ΛCDM (dark matter plus a cosmological constant), and modified gravity (MOND, TeVeS, AeST). Plus the shared framework of Newtonian dynamics and the Friedmann equations. The answers did both theories' bookkeeping: what each explains, where each struggles.

**Learner $`\mathcal L`$.** You, moving from "what is the evidence?" to a genuinely constructive question (prompt 4): *if we didn't know about the dark components, what law would we infer?*

**Dynamics.**
- **The most productive move was prompt 4,** where the learner reversed the direction of inference. Instead of "matter explains motion", it asked "which law would an observer infer". This turned a factual topic into a model-building exercise. The result (Newton plus a Hooke term with coefficient proportional to $`2-\alpha`$, inverse-square locally, an extra $`1/r`$ in galaxies) is something the learner could check and extend. It also reframed the dark-matter/MOND debate as a question of *which scale* you calibrate the law on.
- **Prompts 5–6 closed a triangle.** The learner's inferred "scale-dependent gravity" is exactly MOND's starting point, and the discriminating observations (Bullet Cluster, wide binaries) are where $`\mathcal U`$ adjudicates between the two discourses.
- **What's missing.** The learner didn't engage directly with data: fitting a rotation curve with an NFW halo versus MOND, or computing the wide-binary velocity boost. That would strengthen the $`\mathcal L`$–$`\mathcal U`$ edge. The discourse also passed lightly over *why* the cosmological constant's active density is $`-2\rho_\Lambda`$, a fact the learner's model depends on and could derive from the Friedmann acceleration equation.

**Overall.** A strong example of turning a "facts" dialogue into a "models" dialogue, with the Universe vertex unusually active, because this is a field where the data are still arguing.
