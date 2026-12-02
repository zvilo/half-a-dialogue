# Falling Stars

*The Solar System — Where Do All the Falling Stars Go?*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the difference between a meteor, a meteoroid, a meteorite, and an asteroid?

**Claude:**

These four words name the same kind of object at different stages, or at different sizes. The International Astronomical Union (IAU) fixed the definitions in 2017.

- **Meteoroid.** A small solid natural object moving in interplanetary space, roughly **30 micrometres to 1 metre** across. Smaller particles are called *interplanetary dust*.
- **Asteroid.** A larger rocky or metallic body, more than about **1 metre**, orbiting the Sun and showing no cometary activity (no coma or tail). Sizes run from boulders to Ceres (940 km), which is also classified as a dwarf planet.
- **Meteor.** Not an object but an **event**: the light, heat, ionisation and shock produced when a meteoroid (or small asteroid) enters the atmosphere at high speed. This is the "falling star". A meteor brighter than about magnitude −4 (brighter than Venus) is a *fireball*, and an exploding one is a *bolide*.
- **Meteorite.** Whatever **survives** the meteor phase and lands on a surface (Earth, Moon, Mars). On Mars, the rovers have found several iron meteorites.

So a meteoroid becomes a meteor and, if it is large and strong enough, leaves a meteorite. A comet, by contrast, is an icy body that becomes active near the Sun, and its dust supplies most meteoroids.

![Log-scale bar from micrometres to a thousand kilometres, divided into dust, meteoroids and asteroids, with example objects.](fig/solar-falling-stars-p01-1.svg)

*Figure 1. The IAU size scale. Below 30 µm a particle is interplanetary dust; from 30 µm to 1 m a meteoroid; above 1 m an asteroid or comet nucleus. "Meteor" is the light of its entry, and "meteorite" what reaches the ground.*


## Prompt 2

**Zvi:** Where do the “falling stars” that we see at night come from, and what happens to them in the atmosphere?

**Claude:**

**Where they come from.**
- **Most visible meteors are cometary dust.** A comet near the Sun sheds grains that spread along its orbit into a *meteoroid stream*. When the Earth crosses such a stream, we see a **meteor shower** whose meteors seem to come from one point in the sky, the radiant. Examples:
  - the Perseids (August), from comet 109P/Swift–Tuttle;
  - the Leonids (November), from 55P/Tempel–Tuttle;
  - the Geminids (December), whose parent 3200 Phaethon is an asteroid-like object.
- **Sporadic meteors**, a background of a few per hour at a dark site, come from old, dispersed streams and from asteroid collisional debris.

**What happens to them in the atmosphere.** A typical shower meteoroid is the size of a grain of sand to a pea (milligrams to grams). It enters at **11 to 72 km/s**: 11 km/s is the Earth's escape speed, and 72 km/s is the sum of the Earth's orbital speed and the escape speed from the Sun at 1 AU.

1. At about **100–120 km** altitude, collisions with air molecules heat the surface to over 2,000 K.
2. The particle **ablates**: atoms boil off its surface, collide with air and emit light. The glowing trail of ionised gas is the meteor, typically lasting a fraction of a second. The meteoroid itself is tiny; the trail is metres wide and kilometres long.
3. Almost all of it is vaporised by about **80 km**.

**Then where does it go?** The vapour does not disappear.
- It forms layers of metal atoms in the upper atmosphere, such as the famous **sodium layer** near 90 km, which astronomers use to make artificial guide stars for adaptive optics.
- The atoms recondense into nanometre-sized **"meteoric smoke" particles**. These act as nuclei for noctilucent clouds and polar stratospheric clouds.
- Over months to years they settle to the surface, where they mix into ice, sediments and ocean water.

So falling stars end up as a very thin dust that coats the whole planet.

![Altitude diagram from 55 to 135 km showing a meteor track ending near 80 km, the sodium layer and settling smoke.](fig/solar-falling-stars-p02-1.svg)

*Figure 2. A typical shower meteoroid heats and ablates between about 120 and 80 km. Its metal atoms form layers such as the sodium layer near 90 km, then recondense into nanometre "smoke" that drifts down to the surface.*


## Prompt 3

**Zvi:** How much extraterrestrial material falls on the Earth every year, and in what form does most of it arrive?

**Claude:**

**Total influx.** Estimates range over an order of magnitude, from roughly **5,000 to 50,000 tonnes per year**, with a consensus of a few tens of tonnes per day (about 10,000–40,000 t/yr in total).

- The classic measurement is by **Love and Brownlee (1993)**. They counted hypervelocity impact craters on the Long Duration Exposure Facility (LDEF), a satellite exposed in orbit for almost 6 years, and found **40,000 ± 20,000 t/yr** for particles of 10⁻⁹–10⁻⁴ g.
- Radar and lidar measurements of meteor ablation in the upper atmosphere tend to give lower values.
- Collections of micrometeorites in Antarctic snow (Rojas et al. 2021, Dome C) give about **5,200 t/yr reaching the ground** as micrometeorites, the part that survives entry as particles rather than as vapour.

**In what form? Mostly as dust.** The mass distribution peaks at particles about **0.2 mm across** (masses of about 10 micrograms). These are dust grains from comets and asteroid collisions. Many melt into tiny spheres ("cosmic spherules"); some survive unmelted; a large fraction ablates completely and arrives as smoke and metal atoms.

**Meteorites are a tiny fraction.** Recoverable meteorites of 10 g or more add up to only of order **tonnes per year** worldwide (Bland et al. 1996). The occasional large body changes the long-run average, but rarely: a Tunguska-sized object (tens of metres, about 10⁵ t) arrives roughly once every few centuries to a millennium.

A useful perspective: 40,000 t/yr over 4.5 billion years would add about $`2\times10^{14}`$ t, a layer only about 15 cm thick if spread over the whole Earth (at the current rate). The early Solar System, however, delivered far more.

![Log-scale horizontal bars: about 40,000 t/yr of dust, 5,200 t/yr of micrometeorites at the ground, a few tonnes of meteorites.](fig/solar-falling-stars-p03-1.svg)

*Figure 3. Estimates of the extraterrestrial mass reaching the Earth each year (bars show the quoted ranges, roughly for the meteorite figure). The total is dominated by 0.1–0.3 mm dust; recoverable meteorites are a tiny fraction.*


## Prompt 4

**Zvi:** Why do we see so few craters on the Earth compared with the Moon?

**Claude:**

Because the Earth **erases** its craters and the Moon does not, and to a lesser extent because the Earth **filters** small impactors.

**Erasure: the Earth's surface is young and active.**
1. **Plate tectonics.** Ocean floor (71% of the surface) is created at mid-ocean ridges and destroyed at subduction zones. Its average age is about 60–70 million years, and almost none is older than about 180–200 million years. Any crater formed on the ocean floor earlier has been recycled into the mantle.
2. **Erosion.** Rain, rivers, glaciers and wind wear down crater rims. A kilometre-sized crater can be eroded beyond recognition in a few million years in a wet climate.
3. **Burial.** Sediments fill and cover craters. Chicxulub itself is buried under about a kilometre of younger limestone and is invisible at the surface.
4. **Vegetation and ice** hide what is left.

**Filtering: the atmosphere.** Stony objects smaller than a few tens of metres usually fragment and explode in the air before reaching the ground. Examples are Chelyabinsk (2013, about 20 m) and Tunguska (1908, about 50 m), which flattened 2,000 km² of forest but left no crater. Iron meteoroids penetrate more easily, which is why Meteor Crater in Arizona (1.2 km, about 50,000 years old) was made by an iron body of about 50 m.

**The Moon** has no atmosphere, no water and no plate tectonics. Its highlands are about 4.4 billion years old and its maria 3–3.9 billion years. Every crater from four billion years of bombardment is still there, overlapping and saturated, except where later lava flows (the maria) erased older ones. Only micrometeorites, slow "gardening", and new impacts degrade it.

**The Earth is actually hit more, not less.** The Earth is a bigger target, and its gravity focuses incoming bodies. Per unit area the Earth receives slightly *more* impacts than the Moon, and in total about 20 times more. We just don't keep the record.


## Prompt 5

**Zvi:** Craters are not spread uniformly over the map of known impact craters. Which geological processes and which observational biases explain their distribution?

**Claude:**

The Earth Impact Database (Planetary and Space Science Centre, University of New Brunswick) lists about **200 confirmed impact structures**. They are strongly clustered in **North America, Europe (especially Fennoscandia) and Australia**. Two kinds of explanation work together.

**Geological processes (where craters survive):**
- **Old, stable cratons.** Ancient continental shields have been above sea level, tectonically quiet and slowly eroded for hundreds of millions of years. Examples are the Canadian and Baltic shields and the Western Australian craton. Many large old structures are there: Vredefort (South Africa, 2.0 Ga), Sudbury (Canada, 1.85 Ga), Siljan (Sweden), Manicouagan (Canada).
- **Arid regions.** In Australia and the Sahara, erosion by water is weak and structures are not hidden by vegetation.
- **Oceans** hold very few known craters: the ocean floor is young and difficult to survey. Examples are Mjølnir in the Barents Sea, or Chesapeake Bay, which formed in a shallow shelf.
- **Active mountain belts and young volcanic regions** (the Andes, the Himalaya) destroy or cover structures.

**Observational biases (where craters are found):**
- **Survey effort.** Confirmation requires fieldwork and laboratory evidence of **shock metamorphism**: shatter cones, planar deformation features in quartz, high-pressure minerals (coesite, stishovite), or meteoritic traces. Regions with well-funded geological surveys, dense mapping, and university research (Canada, Scandinavia, the USA, Australia) are over-represented.
- **Accessibility.** The Amazon and Congo rainforests, Siberia, and the Antarctic and Greenland ice sheets are under-sampled. In 2018 a 31-km structure was found under the Greenland ice (the Hiawatha crater, Kjær et al.), later dated to about 58 million years.
- **Size and age bias.** Small craters vanish quickly, so the catalogue is complete only for large and recent structures. Old small craters survive only if buried and later exhumed.
- **Remote sensing.** Satellite imaging and gravity and magnetic surveys find buried structures. Chicxulub was first noticed in oil-company geophysical data.

The map of craters is therefore a map of **preservation × search effort**, not of where the impacts fell. Impacts are, to a very good approximation, uniform over the globe; the slight latitude dependence from the distribution of asteroid orbits is weak compared with these biases.


## Prompt 6

**Zvi:** Which mass extinctions have been attributed to asteroid impacts? How strong is the evidence in each case?

**Claude:**

The "Big Five" mass extinctions, and the evidence for impact in each.

| extinction | age | main suspected cause | impact evidence |
|---|---|---|---|
| End-Ordovician | 445 Ma | glaciation, sea-level fall | none credible |
| Late Devonian | 372 Ma | ocean anoxia, plants and weathering | several impact structures of roughly that age (e.g. Siljan, Alamo breccia); no causal link established |
| End-Permian | 252 Ma | Siberian Traps volcanism | claims (fullerenes with trapped helium, the Bedout structure) are contested and largely not accepted |
| End-Triassic | 201 Ma | Central Atlantic Magmatic Province | Manicouagan (214 Ma) and Rochechouart (about 207 Ma) are too early; no impact layer at the boundary |
| End-Cretaceous (K–Pg) | 66 Ma | **Chicxulub impact** (plus Deccan Traps) | **strong** |

**Only the K–Pg extinction is firmly linked to an impact.** The evidence:
- a global boundary layer enriched in iridium and other platinum-group elements in meteoritic proportions;
- shocked quartz and impact spherules;
- tsunami deposits around the Gulf of Mexico;
- a 180-km crater at Chicxulub, dated by ⁴⁰Ar/³⁹Ar to **66.04 Ma**, which coincides with the extinction to within about 30,000 years (Renne et al. 2013).

The Schulte et al. (2010) review, signed by 41 authors, concluded that the impact was the cause. The Deccan Traps volcanism in India was underway at the same time. Its role is still debated: as a contributor, or as an amplifier, perhaps partly triggered by the seismic energy of the impact (Richards et al. 2015).

**Smaller events.** The late Eocene impacts (Popigai, 100 km, and Chesapeake Bay, 40 km, about 35.7 Ma) did *not* cause a mass extinction. The Eocene–Oligocene extinction came about 2 million years later and is attributed to cooling. This is a useful counterexample: large impacts do not automatically produce extinctions. The **Younger Dryas impact hypothesis** (12,900 years ago) is controversial, and most specialists reject it.

So the honest summary is: **one proven case, several suggested ones, and evidence against most of the others.**

![Timeline of five extinctions with dots at heights showing impact evidence: strong only at 66 Ma.](fig/solar-falling-stars-p06-1.svg)

*Figure 4. The five great mass extinctions, placed by age and by the strength of the evidence for an impact cause, with the main suspected cause of each written underneath. Only the end-Cretaceous extinction has strong impact evidence (iridium, shocked quartz, the Chicxulub crater).*


## Prompt 7

**Zvi:** How did the iridium layer at the end of the Cretaceous lead scientists to the Chicxulub crater?

**Claude:**

It is one of the best detective stories in science, and it happened in three steps.

**Step 1: the clay at Gubbio (1977–1980).** The geologist **Walter Alvarez** was studying the limestone sequence near Gubbio, Italy. At the Cretaceous–Paleogene boundary there is a centimetre-thick clay layer, below which Cretaceous plankton fossils are abundant and above which they almost vanish. How long did the clay take to deposit? His father, the physicist **Luis Alvarez**, suggested a clever clock:
- Cosmic dust falls at a roughly constant rate and is rich in iridium, which is very rare in the Earth's crust (it sank to the core).
- So measuring iridium in the clay would tell how many years of dust it contained.
- With the nuclear chemists Frank Asaro and Helen Michel, they found about **30 times** the background iridium at Gubbio, and about 160 times at Stevns Klint in Denmark. Later samples from New Zealand showed the same.

That was far too much for slow deposition. In their 1980 *Science* paper they proposed a single impact by an asteroid about **10 km** across. They estimated the size from the total iridium and an assumed fraction of ejecta spread through the stratosphere (based on the Krakatoa eruption).

**Step 2: what kind of crater, and where? (1980s).** The hypothesis predicted a crater of about 150–200 km of the right age, but none was known. Clues accumulated:
- **Shocked quartz** in the boundary layer (Bohor et al. 1984). This implied a target of continental crust, not oceanic basalt.
- The boundary layer and its spherules were **thicker around the Caribbean**.
- Chaotic **tsunami deposits** were found in Texas, Mexico and Cuba.
- Glassy **tektites** in Haiti (Beloc) pointed to a nearby source.

**Step 3: Chicxulub (1991).** Geophysicists of the Mexican oil company Pemex, Antonio Camargo and Glen Penfield, had seen a huge circular gravity and magnetic anomaly in the Yucatán in 1978, but it was little known. Alan Hildebrand and colleagues connected it with the boundary evidence in 1991 and identified it as a buried crater of about 180 km. Old Pemex drill cores contained impact melt rock and breccia, and ⁴⁰Ar/³⁹Ar dating of the melt gave 65 Ma, matching the boundary (Swisher et al. 1992; Sharpton et al. 1992). In 2016 the joint IODP–ICDP Expedition 364 drilled the crater's peak ring and recovered shocked granite lifted from about 10 km depth.

The logical pattern is worth noticing: a chemical anomaly → a quantitative clock → an extraordinary hypothesis → specific predictions (crater size, age, continental target, location) → independent confirmation.


## Prompt 8

**Zvi:** Where does the material of a large impactor end up: in the crater, in the atmosphere, or spread around the globe?

**Claude:**

All three, but in very unequal shares, and different materials go to different places. Take the Chicxulub impactor as the example: about 10 km across, at about 20 km/s, with kinetic energy of order $`10^{23}`$–$`10^{24}`$ J.

**The impactor itself** is almost entirely **melted or vaporised** at contact. At such speeds the shock pressures exceed hundreds of gigapascals.
- **A small fraction stays in the crater**, mixed into the melt sheet and breccia. Goderis et al. (2021) found an iridium-rich layer inside Chicxulub's peak-ring sequence.
- **Most goes into the vapour plume.** The plume of vaporised impactor and target rises above the atmosphere and expands over the globe within hours. It condenses into **spherules** that rain out worldwide. This is why the boundary layer far from the crater, in Italy, Denmark or New Zealand, carries the impactor's chemical signature: iridium, nickel-rich spinel, and **chromium isotopes** that identify a carbonaceous-chondrite impactor (Shukolyukov and Lugmair 1998).

**The target rocks** (much more mass than the impactor):
- **Ejecta blanket.** The excavated rock lands as a continuous blanket out to a few crater radii, plus secondary deposits.
- **Distal ejecta.** Melt droplets (tektites, microtektites) and shocked mineral grains are carried to thousands of kilometres.
- **Gases.** The Yucatán target contained limestone and anhydrite (calcium sulfate). The impact released large amounts of **CO₂** and **sulfur**, which formed sulfate aerosols in the stratosphere. These probably caused years of cooling and darkness (an "impact winter"), along with **soot** from wildfires.

**Rough budget.** Most of the *energy* goes into heating and deforming the target, with a fraction into the vapour plume and thermal radiation. Most of the impactor's *mass* goes into the vapour plume and is spread globally. The ejected and displaced target rock is mostly in the crater and its near surroundings. Oblique impacts (the most common, around 45°) send more material downrange and leave more of the impactor surviving in fragments (Pierazzo and Melosh 2000).

For small impacts (metre- to tens-of-metres-sized) the picture reverses. The body is slowed by the atmosphere, and meteorite fragments survive, scattered in a strewn field.


## Prompt 9

**Zvi:** How does the giant-impact hypothesis explain the formation of the Moon? What evidence supports it?

**Claude:**

**The hypothesis.** About 4.5 billion years ago, within roughly 30–100 million years of the formation of the Solar System, the proto-Earth was struck by a body of roughly Mars size, now called **Theia**. The impact was oblique, at low speed (near the mutual escape velocity).
- Theia's iron core merged with the Earth's core.
- Rock from the mantles of both bodies was ejected into orbit as a hot disk of molten and vaporised material.
- The Moon accreted from this disk, in simulations within months to a few hundred years.

The idea was proposed independently by **Hartmann and Davis (1975)** and **Cameron and Ward (1976)**. Its modern form comes from smoothed-particle hydrodynamics simulations, notably **Canup and Asphaug (2001)**.

**Evidence for it:**
1. **The Moon is iron-poor.** Its core is only about 1–3% of its mass, versus 32% for the Earth, and its mean density is 3.34 g/cm³. A giant impact naturally forms a disk from *mantle* material, because the cores merged.
2. **Angular momentum.** The Earth–Moon system has an unusually large angular momentum, consistent with an oblique impact.
3. **Volatile depletion.** Lunar rocks are depleted in volatile elements (K, Na, Zn). The zinc isotope fractionation suggests evaporation in a hot environment (Paniello et al. 2012).
4. **A magma ocean.** The lunar highlands are made of anorthosite, which floated on a global ocean of molten rock. A rapid, hot formation is required to produce it.
5. **Timing.** Radiometric ages of lunar rocks are consistent with the Moon forming soon after the Earth.

**The main puzzle: the isotopes are too similar.** The oxygen isotopes of the Moon and the Earth are identical within measurement precision (Young et al. 2016), and so are titanium and tungsten. But the original simulations put mostly Theia material into the Moon, and Theia should have had a different isotopic signature, as Mars does. Responses include:
- a higher-energy impact on a fast-spinning Earth (Ćuk and Stewart 2012);
- two bodies of similar size (Canup 2012);
- a **synestia**, a vaporised, doughnut-shaped Earth–Moon structure that mixes the material thoroughly (Lock et al. 2018);
- the idea that Theia formed near the Earth from similar material.

Recent work even suggests that remnants of Theia's mantle survive as the two "large low-shear-velocity provinces" deep in the Earth's mantle (Yuan et al. 2023).

So the giant-impact hypothesis is the consensus, but its details remain an active research area.

![Bar chart: Earth core 32 percent of mass, Moon about 2 percent.](fig/solar-falling-stars-p09-1.svg)

*Figure 5. The Earth's iron core is about 32% of its mass; the Moon's only 1–3%. A giant impact explains this: the cores merged and the Moon formed mostly from mantle rock thrown into orbit.*


## Prompt 10

**Zvi:** Can we model the arrival of large meteorites as a Poisson process? What is the expected waiting time between impacts that create craters larger than one kilometer?

**Claude:**

Yes, as a first approximation, and it's the standard starting point.

**The model.** Let $`N(t)`$ be the number of impacts producing craters of diameter $`\ge D`$ in time $`t`$. If impacts are independent and the rate $`\lambda(D)`$ is constant,
```math
P(N(t)=k)=\frac{(\lambda t)^k}{k!}e^{-\lambda t},
```
and the waiting time between impacts is exponential with mean $`1/\lambda`$.

**Estimating $`\lambda`$ for craters of 1 km or larger.**
- Grieve and Shoemaker (1994) estimated the terrestrial rate for craters $`\ge20`$ km at about $`5.5\times10^{-15}`$ per km² per year (uncertain by a factor of about 2). Over the Earth's $`5.1\times10^8`$ km², that is one such crater every **~360,000 years**.
- The cumulative size distribution scales roughly as $`N(\ge D)\propto D^{-b}`$ with $`b\approx1.8`$–$`2`$. Scaling from 20 km to 1 km multiplies the rate by $`20^{1.8}\approx220`$ to $`20^2=400`$.
- So **craters of 1 km or larger form once every ~900–1,600 years somewhere on the Earth**, and once every **~3,000–5,600 years on land**.
- This is an order-of-magnitude result. A 1-km crater needs a stony impactor of about 50–100 m, or an iron of about 30–50 m. The atmosphere breaks up many of the stony ones, which lowers the 1-km rate somewhat, while the rate of Tunguska-like airbursts is higher (Brown et al. 2002). Meteor Crater, about 50,000 years old, is the youngest well-preserved example of this size.

**Consequences of the Poisson model.** With $`1/\lambda\approx1{,}600`$ years:
- the probability of at least one such impact in 100 years is $`1-e^{-100/1600}\approx6\%`$, and in 1,000 years about 46%;
- the median waiting time is $`\ln2/\lambda\approx1{,}100`$ years, shorter than the mean, as always for an exponential distribution.

**Where the model fails.**
1. **Overdispersion.** Asteroid break-ups create *showers*. The most famous is the break-up of the L-chondrite parent body 466 million years ago, which multiplied the meteorite flux for a few million years; fossil meteorites are found in Ordovician limestone in Sweden (Schmitz et al. 2001). A better model is a **Cox process** (doubly stochastic Poisson process) with a randomly varying rate.
2. **Size dependence.** One should model a *marked* Poisson process, with sizes drawn from a power law.
3. **Record bias.** The observed crater record is filtered by erosion, so testing the model on observed crater ages is difficult.

Here is a quick simulation showing how a shower process differs from a Poisson process with the same mean:
```python
import numpy as np
rng = np.random.default_rng(0)
lam = 1/1600                      # per year
T, window = 10_000_000, 100_000   # 10 Myr record, counted in 100-kyr windows
nwin = T // window
counts_p = rng.poisson(lam * window, nwin)            # homogeneous Poisson
shower = rng.random(nwin) < 0.10                      # showers cover 10% of the time
rate = np.where(shower, 4*lam, lam*(1 - 0.10*4)/0.90) # same long-run mean
counts_c = rng.poisson(rate * window)
for name, c in (("Poisson", counts_p), ("Cox/shower", counts_c)):
    print(f"{name:11s} mean {c.mean():6.1f}  variance {c.var():7.1f}  "
          f"dispersion index {c.var()/c.mean():5.2f}")
```
Output:
```
Poisson     mean   63.9  variance    71.0  dispersion index  1.11
Cox/shower  mean   63.1  variance  4133.3  dispersion index 65.47
```
The **index of dispersion** (variance/mean) is the simplest test. It is about 1 for a Poisson process and much larger for showers. Applied to dated craters, studies find mild clustering, though record biases make firm conclusions hard.

![Left: rising curves of probability versus time window on a log axis. Right: two histograms, narrow Poisson and wide shower model.](fig/solar-falling-stars-p10-1.svg)

*Figure 6. Left: probability of at least one crater of 1 km or more within a time window, for the plausible range of rates. Right: crater counts in 100,000-year windows for a plain Poisson process and for one with occasional "showers" at the same long-run rate; showers create the overdispersion seen in real records.*


## Prompt 11

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** The physical facts:
- the size spectrum from dust to asteroids;
- the influx (mostly dust, tens of thousands of tonnes a year);
- terrestrial erasure processes;
- the K–Pg impact;
- the giant impact.

The firm results include the impact cause of the K–Pg boundary layer and the iron-poverty of the Moon. Real uncertainties remain: the exact influx (a factor of 10), the Deccan contribution, and the Moon's isotopic puzzle.

**Discourse $`\mathcal D`$.** This dialogue sits on famous scientific narratives:
- the Alvarez detective story;
- the "Big Five" extinctions;
- the giant-impact consensus.

These narratives tend to be told as finished. The answers tried to mark where the discourse is overconfident: only one of the five extinctions has strong impact evidence, the influx is known only to a factor of several, and the Moon's isotopic similarity is still a crisis for the simplest version of the theory.

**Learner $`\mathcal L`$.** The questions climbed a ladder:
- definitions (Q1);
- processes (Q2–Q4);
- biases (Q5), the conceptual pivot, where the learner asks why the *data* look the way they do rather than taking the map at face value;
- evaluation of evidence (Q6–Q7);
- material budgets (Q8);
- a theory (Q9);
- a stochastic model (Q10).

**Dynamics.** The best moment is the transition from Q5 to Q10. Once the learner knows that the crater record is a filtered sample, the Poisson model becomes a question of statistics rather than of counting dots on a map, and overdispersion appears naturally.

**What's missing.**
- A quantitative check of the 1-km rate against the lunar crater record, which is unfiltered.
- The learner did not challenge any estimate. For example, asking how the LDEF number was derived would expose its assumptions about particle speeds.
- A simulation of atmospheric entry (ablation and fragmentation).
- Planetary defence: what the Poisson rate implies for detection programmes.
