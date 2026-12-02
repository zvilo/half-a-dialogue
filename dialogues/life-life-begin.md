# What Is Life, and Where Did It Begin?

*Energy, Climate, and Life — What Is Life, and Where Did It Begin?*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is life? Can you list the main definitions of life and the weaknesses of each one?

**Claude:**

There is no agreed definition. Here are the main families, each with its typical weakness.

| definition | core idea | weaknesses |
|---|---|---|
| **List of properties** (textbook) | metabolism, growth, reproduction, response to stimuli, homeostasis, evolution, cellular organisation | arbitrary list; fire "grows", "metabolises" and "reproduces"; a mule doesn't reproduce; a seed or a tardigrade in dormancy shows none of the properties for years |
| **Metabolic / thermodynamic** | a system that maintains itself far from equilibrium by consuming free energy (Schrödinger's "negative entropy") | hurricanes, flames and convection cells also do this ("dissipative structures") |
| **Genetic / Darwinian** | NASA's working definition: "a self-sustaining chemical system capable of Darwinian evolution" (Joyce 1994) | applies to *populations* and long times, not to an individual; computer viruses or self-replicating molecules in a test tube might qualify; is a single sterile organism alive? |
| **Autopoiesis** (Maturana and Varela) | a system that continuously produces the components that produce and bound it | hard to apply operationally; excludes viruses; borderline for social insects and ecosystems |
| **Cellular** | life = cells | viruses (not cells, yet evolve and depend on life), and possible non-cellular life elsewhere |
| **Information-based** | life stores, copies and uses information to control matter and energy | very broad; risks including technology (and perhaps AI) |

**The deeper problem.** The philosopher Carol Cleland argued that we have only **one example** of life, terrestrial biochemistry with a common ancestor. So any definition risks being a description of *our* life rather than of life in general (Cleland and Chyba 2002). She compares this with defining "water" before chemistry: one could list its properties, but only the molecular theory (H₂O) explained them. We may need a *theory* of life, not a definition.

**For your question, where and when life began,** the choice matters. A thermodynamic definition puts the emphasis on energy flows. A Darwinian one puts it on replication and time. You'll see both come up.


## Prompt 2

**Zvi:** In his book *What Is Life?*, Erwin Schrödinger described life in terms of negative entropy. What did he mean, and how is life consistent with the second law of thermodynamics?

**Claude:**

**What Schrödinger said.** In *What Is Life?* (1944), Schrödinger observed that a living organism maintains a highly ordered, low-entropy state, and does so for a long time, while isolated systems decay toward disorder (maximum entropy). He wrote that an organism "feeds on negative entropy": it takes in order from its environment and gives back disorder.

**How this is consistent with the second law.** The second law says that the entropy of an **isolated** system never decreases. Organisms are **open** systems. They can decrease their own entropy if they export *more* entropy to their surroundings:
```math
\Delta S_{\text{organism}}+\Delta S_{\text{surroundings}}\ge0.
```
- **Animals** eat food that is low in entropy (structured molecules) and excrete high-entropy products (CO₂, water and heat).
- **Plants**, and the whole biosphere, run on sunlight. The Earth absorbs sunlight from the Sun's 5,800 K surface and radiates the same energy into space at about 255 K. Because the entropy of radiation scales as energy/temperature, the outgoing radiation carries about **20 times more entropy** than the incoming. The Earth exports roughly $`6\times10^{14}`$ W/K of entropy to space. This is the "entropy sink" that allows order to be built and maintained on the Earth.

**Schrödinger's own correction.** In a note to later editions, he admitted that physicists would prefer the term **free energy** to "negative entropy". What life uses is free energy, $`F=E-TS`$: energy that can do work because it comes from a disequilibrium (hot and cold, or chemicals out of balance). This point matters for your question about the early universe (Q7).

**A historical bonus.** The same small book argued that heredity must be carried by an "aperiodic crystal", a molecule storing information in a non-repeating structure. It inspired both Watson and Crick, and nine years later the structure of DNA was found.


## Prompt 3

**Zvi:** Why is liquid water considered necessary for life as we know it? Can life exist in other solvents?

**Claude:**

**Why water?** Several properties work together.
1. **An excellent solvent for ions and polar molecules.** Its high dielectric constant (about 80) and its hydrogen bonds dissolve salts, sugars, amino acids and nucleotides, so chemistry can happen in solution.
2. **The hydrophobic effect.** Water drives oily molecules together. This is what makes **cell membranes** (lipid bilayers) self-assemble and **proteins** fold. Much of the architecture of the cell is organised by water.
3. **It participates in chemistry.** Water is a reactant and product in many biochemical reactions (hydrolysis, condensation). Its self-ionisation (H⁺/OH⁻) enables acid–base chemistry and proton gradients.
4. **Thermal stability.** Its high heat capacity and heat of vaporisation buffer temperature changes, and its liquid range (0–100 °C at 1 bar, wider at higher pressure) is broad.
5. **Ice floats.** Lakes and oceans freeze from the top, insulating the liquid below.
6. **Abundance.** Hydrogen and oxygen are the first and third most abundant elements in the universe, so water is very common.

**Can other solvents work?** Possibly, though each has drawbacks (Benner et al. 2004).
- **Ammonia** (liquid from −78 to −33 °C at 1 bar, wider at higher pressure). It is a good solvent with hydrogen bonds, but at low temperatures chemistry is slow.
- **Liquid methane and ethane** (Titan's lakes, about −180 °C). They are non-polar, so the chemistry would have to be very different. "Azotosomes", membrane-like structures made of nitrogen compounds, were proposed for Titan (Stevenson et al. 2015). Later simulations suggested they would not self-assemble (Sandström and Rahm 2020).
- **Concentrated sulfuric acid** (Venus' clouds). It is a powerful solvent, but it destroys most terrestrial biomolecules. Some organic chemistry does survive in it, which keeps the question open.
- **Supercritical CO₂ and formamide** have also been discussed.

The honest answer is that **water is the only solvent we know works**. The others are possible but unproven.


## Prompt 4

**Zvi:** How does the temperature of the cosmic background radiation change as the universe expands? When was it between $`100^\circ`$C and $`0^\circ`$C?

**Claude:**

**The law.** As the universe expands, the wavelength of each photon of the background radiation is stretched in proportion to the scale factor $`a(t)`$. Photons in a black-body spectrum all stretch together, so the spectrum stays a black body, with temperature
```math
T(t)=\frac{T_0}{a(t)}=T_0\,(1+z),
```
where $`T_0=2.7255`$ K today and $`z`$ is the redshift. In other words, **the temperature falls in inverse proportion to the size of the universe.**

**When was it between 100 °C and 0 °C?**
- $`T=373`$ K (100 °C) at $`1+z=373.15/2.7255=136.9`$.
- $`T=273`$ K (0 °C) at $`1+z=100.2`$.

I converted these redshifts to cosmic time with the standard cosmological model (Planck parameters: $`H_0=67.7`$ km/s/Mpc, $`\Omega_m=0.31`$, radiation included), by integrating $`t=\int dz/[(1+z)H(z)]`$:

| temperature | redshift | age of the universe |
|---|---|---|
| 100 °C | 135.9 | **10.3 million years** |
| 0 °C | 99.2 | **16.6 million years** |

So the entire universe was at the temperature of liquid water for about **6 million years**, from about 10 to 17 million years after the Big Bang. This matches the calculation of Loeb (2014), who called it "the habitable epoch of the early universe".

![Falling log-log line of temperature versus age with a shaded band between 273 and 373 K and the matching time window.](fig/life-life-begin-p04-1.svg)

*Figure 1. Temperature of the cosmic background, T = 2.7255 K (1 + z), against cosmic time in the standard model (Planck parameters). Between about 10 and 17 million years after the Big Bang the radiation everywhere was between 0 °C and 100 °C.*


## Prompt 5

**Zvi:** Suppose that once the background radiation reached this range, life could emerge anywhere in space where there was matter. Is this hypothesis consistent with what we know about the early universe?

**Claude:**

**Partly consistent and partly not.** The temperature is right, but the matter was almost certainly not ready.

**What is consistent.** Any rocky body anywhere, regardless of its distance from a star, would have been bathed in radiation at 0–100 °C. So it could have had liquid water on its surface, provided it existed and had water. This is exactly the point Loeb made.

**What is problematic.** In the standard picture, at redshifts 100–137 the universe was in the **"dark ages"**:
1. **There were no stars yet** in typical regions. The first stars are expected to form at redshifts of about **20–30**, roughly 100–200 million years after the Big Bang. That is long after the habitable epoch.
2. **There were no heavy elements.** The Big Bang produced only hydrogen, helium and a trace of lithium. Carbon, oxygen, nitrogen, silicon and iron, everything needed for rocky planets and biochemistry, are made in stars.
3. **Structure was still extremely smooth.** Density fluctuations at $`z\approx100`$ were still small, a percent or less on most scales. Only extraordinarily rare peaks could have collapsed into gas clouds.

So the hypothesis "life could emerge anywhere there was matter" fails for most of the universe at that time, because the matter was **only hydrogen and helium gas**. It could work, at best, in exceptionally rare places where stars had formed unusually early (the next question).


## Prompt 6

**Zvi:** Were there heavy elements, such as carbon and oxygen, and rocky planets at that time? Where would they have come from?

**Claude:**

**In the standard picture, no.** Carbon, oxygen and the elements of rock (Si, Mg, Fe) are made only by **nuclear fusion in stars** and dispersed by **supernovae**. The first generation of stars (Population III) formed from pure hydrogen and helium in small dark-matter halos, mostly at redshifts 20–30. They were probably massive and short-lived, and when they exploded they enriched their surroundings with the first heavy elements. Rocky planets became possible only after this enrichment.

**Loeb's loophole.** Loeb (2014) pointed out that the density fluctuations of the early universe were random (Gaussian). So in a sufficiently large volume there are **extremely rare, high peaks**, many standard deviations above the mean, that collapse much earlier. In the observable universe, a few such regions might have formed stars already at $`z\sim100`$ or beyond. Their supernovae could have produced heavy elements, and rocky planets could have formed within the habitable epoch.

**How plausible is that?**
- It requires the very rarest fluctuations. The number of such sites in the whole observable universe would be small.
- It requires stars to form, live (a few million years for massive stars), explode, mix their products into new gas, and then form planets, all within about 6 million years.
- So the "habitable epoch" might have hosted habitable planets in a handful of places, not "anywhere in space where there was matter".

The answer therefore changes from "everywhere" to "almost nowhere, but possibly somewhere".


## Prompt 7

**Zvi:** A uniform bath of radiation at room temperature is in thermal equilibrium. Can life use it as a source of energy, or does life need a difference in temperature?

**Claude:**

**A uniform bath at equilibrium cannot power anything.** This is the key thermodynamic constraint, and it is a strong point against the simplest version of the hypothesis.

**Why.**
- Work can be extracted only from a **difference**: hot versus cold, high versus low pressure, chemicals out of equilibrium. A heat engine working between a reservoir at $`T_h`$ and one at $`T_c`$ has maximum efficiency $`1-T_c/T_h`$. If everything is at the same temperature, $`T_c=T_h`$ and the efficiency is **zero**.
- In the habitable epoch, the radiation was isotropic and at the same temperature as everything it touched. A planet bathed in it would warm up to that temperature and then be in equilibrium with it, with no net flow of usable energy.
- Life on the Earth uses the difference between the hot Sun (5,800 K) and cold space (3 K). It is that **contrast**, not the warmth itself, that provides free energy.

**So where could free energy have come from then?** Not from the radiation, but possibly from:
1. **Chemical disequilibrium.** On the Earth, chemolithotrophic microbes live on chemical gradients at hydrothermal vents, for example hydrogen and CO₂ reacting to form methane, without sunlight. A young planet might have had such gradients from its formation.
2. **Internal heat.** Radioactive decay (especially of short-lived isotopes such as ²⁶Al from the recent supernovae) and the heat of formation would heat the planet's interior. Heat flowing out, from a hot interior to a surface held at the background temperature, is a usable gradient.
3. **A nearby star.** In Loeb's rare early star-forming regions, the stars themselves would provide light.

So the temperature of the background radiation sets the **conditions** (liquid water), but life still needs a **source of disequilibrium**. The radiation itself provides none.


## Prompt 8

**Zvi:** How long did this window last? Is it long enough for life to emerge? How long did it take life to appear on the Earth?

**Claude:**

**The window lasted about 6 million years** (from 10.3 to 16.6 million years after the Big Bang). A planet with a thick atmosphere or internal heating could have stayed warm somewhat longer as the background cooled below 0 °C.

**Is that long enough for life to emerge?** Nobody knows, because we don't know how life began. The evidence from the Earth:
- **The Earth became habitable** (liquid water at the surface) by about **4.4 billion years ago**, according to oxygen isotopes in the oldest zircons.
- **The earliest widely accepted evidence of life** is about **3.5 billion years old**: stromatolites and microfossils in Western Australia, perhaps 3.7 billion years in Greenland (still debated). Graphite inclusions in a 4.1-billion-year-old zircon may be biological (Bell et al. 2015).
- **The last universal common ancestor (LUCA)** has been estimated from molecular clocks at about **4.2 billion years** ago (Moody et al. 2024). That would mean life was already sophisticated a few hundred million years after the Earth became habitable.

So on the Earth, life appeared within **a few hundred million years** at most, possibly less. Some researchers have argued that the key steps could have taken only millions of years under favourable conditions (Lazcano and Miller 1994), while others think much longer.

**Verdict.** Six million years is short compared with the upper bound from the Earth, but not obviously too short. More serious than time are the conditions: a planet would need heavy elements and a free-energy source. As we saw, these were almost certainly absent nearly everywhere at that epoch.

![Two log-scale bars: about 6 million years and about 900 million years.](fig/life-life-begin-p08-1.svg)

*Figure 2. The cosmic window lasted about 6 million years, while on the Earth the first widely accepted evidence of life comes several hundred million years after the surface became habitable (less if the debated 3.7 Ga Greenland evidence holds). Nobody knows how long life needs to start.*


## Prompt 9

**Zvi:** If life began everywhere, what does this mean for the Fermi paradox?

**Claude:**

**The Fermi paradox** asks: if the universe is old and vast, and life arises easily, why do we see no sign of other civilisations? (Hart 1975 sharpened it: even slow colonisation should fill the Galaxy within tens of millions of years.)

**If life began everywhere, early, the paradox gets worse.**
- Life would have had almost the entire age of the universe, about 13.8 billion years, to evolve intelligence and spread.
- The "life arises easily" part of the paradox would be confirmed, so the explanation would have to lie elsewhere: what is called a **Great Filter**.

**Possible resolutions in this scenario:**
1. **Early life would not have survived.** When the background cooled below 0 °C, planets far from any star would freeze. Unless internal heat kept subsurface oceans liquid, that life would die or go dormant. Its descendants would not become civilisations.
2. **Simple life might be common, but complex life rare.** On the Earth, single-celled life appeared quickly, but complex multicellular life took about 3 billion years, and intelligence even longer. The filter might be in these steps (the "Rare Earth" argument, Ward and Brownlee 2000).
3. **Civilisations might be short-lived**, or uninterested in expansion, or hard to detect.

So the hypothesis doesn't solve the Fermi paradox. If anything it moves the filter **later**: from the origin of life to its development.


## Prompt 10

**Zvi:** How does this hypothesis differ from panspermia, the idea that life spread from one place to another?

**Claude:**

**Panspermia** says that life arose **once** (or a few times) somewhere and was **transported** elsewhere.
- **Lithopanspermia.** Microbes travel inside rocks ejected by impacts. Meteorites from Mars do reach the Earth, so this is physically possible within a planetary system (Melosh 1988).
- **Arrhenius' radiopanspermia** (1908): spores pushed by starlight.
- **Directed panspermia** (Crick and Orgel 1973): deliberate seeding by a civilisation.

**The "everywhere" hypothesis** says that life arose **independently, many times**, wherever and whenever the conditions were met.

**The difference is testable in principle.**

| | panspermia | independent origins ("everywhere") |
|---|---|---|
| number of origins | one (or few) | many |
| biochemistry of life on different worlds | related: same genetic code, same chirality, shared genes | unrelated: different molecules, chirality, coding |
| what it says about the origin of life | moves the question elsewhere | life arises readily under the right conditions |

**They can also combine.** Life could have begun early in a few rare places (Loeb's epoch) and been spread by panspermia. That would make the habitable epoch the "single origin" of panspermia. This is highly speculative: a microbe would have to survive billions of years in space and the radiation of the early universe.


## Prompt 11

**Zvi:** Can this hypothesis be tested? Which observations could support or refute it?

**Claude:**

**Directly, the early-universe part is extremely hard to test.** Planets from 10–17 million years after the Big Bang, if any existed, are not observable individually, and no fossils from that time could reach us. But several parts of the hypothesis can be tested.

**1. Did stars form early enough?** If the first stars and heavy elements appeared only at redshifts 20–30, rocky planets could not exist in the habitable epoch.
- **21-cm cosmology** measures the absorption and emission of neutral hydrogen's 21-cm line during the dark ages and cosmic dawn. It can reveal when the first stars switched on. The EDGES experiment reported an absorption signal at about $`z\approx17`$ (Bowman et al. 2018). The SARAS 3 experiment did not confirm it (Singh et al. 2022).
- **JWST** observes galaxies back to redshifts above 14, about 300 million years after the Big Bang. Some of them are surprisingly bright and mature, which suggests that star formation began early, though still far after $`z\approx100`$.

**2. Is life common? Did it arise independently?**
- Find life in our Solar System (subsurface oceans of Europa and Enceladus, Mars). If its biochemistry is **unrelated** to ours, life arises easily and independently, which supports the "wherever conditions exist" principle. If it is **related**, that points to panspermia within the Solar System.
- Search for **biosignatures** in exoplanet atmospheres. Recent claims, for example for the planet K2-18 b, remain unconfirmed. Robust detection will need more data and better models.

**3. Refutations.**
- If no planets with heavy elements could form before $`z\sim30`$, the early-universe version fails.
- If life is found to require more than temperature and water (specific mineral surfaces, energy gradients, long times), the "conditions" become so specific that "everywhere" becomes "rarely".

So the **conditional principle** is testable through the search for life. The **early-universe scenario** is testable only indirectly, through the history of star formation.


## Prompt 12

**Zvi:** So the answer to the question “where and when?” is: wherever and whenever the conditions exist. Is this a scientific answer, or does it only move the question to “what are the conditions?”

**Claude:**

**Both, and that is fine.** It is a scientific answer **if** the conditions can be specified independently and tested. Otherwise it is a tautology.

**When such an answer is scientific.** Consider "water boils wherever and whenever the conditions exist". That is a perfectly good scientific statement, because the conditions (temperature above the boiling point at the local pressure) are known, measurable and independent of the boiling itself. It makes predictions: water boils at 70 °C on Everest.

**When it is empty.** If the "conditions" are defined as "whatever is needed for life to start", then "life begins wherever the conditions exist" is circular: life begins where life begins.

**For life, we are in between.** We know some **necessary** conditions:
- liquid water (or another solvent);
- certain elements (C, H, N, O, P, S);
- a source of free energy;
- time.

We don't know the **sufficient** conditions. So the answer does move the question, from "where and when?" to "what?", which is the question you started with. That is real progress, because the second question is the more fundamental one, and parts of it are experimentally accessible: laboratory origin-of-life chemistry, planetary exploration and biosignature searches.

**A quantitative version.** Spiegel and Turner (2012) phrased the question as a rate: the probability per unit time that life arises in a habitable environment. They showed that the early appearance of life on the Earth is only weak evidence that this rate is high, because we could exist only on a planet where life *did* arise early enough to evolve into us. A selection effect is hidden in the single example.

So "wherever and whenever the conditions exist" is a **research programme**, not yet an answer: find the conditions, and measure the rate.


## Prompt 13

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** The established facts:
- the background temperature scales as $`T_0(1+z)`$;
- the habitable epoch ran from about 10 to 17 million years after the Big Bang;
- heavy elements come only from stars, and the first stars formed mostly at $`z\approx20`$–30;
- thermodynamics requires free energy, not just warmth;
- on the Earth, life emerged within a few hundred million years.

The speculative layer is life in the early universe, Loeb's rare early star-forming regions, and independent origins elsewhere.

**Discourse $`\mathcal D`$.** The dialogue touched several famous ideas:
- Schrödinger's negative entropy (and his own correction to "free energy");
- NASA's definition of life;
- the Fermi paradox and the Great Filter;
- panspermia;
- Loeb's habitable epoch, a published but speculative idea.

The answers tried to separate the solid physics from the speculation, and to point out where popular formulations ("life feeds on negative entropy", "life is everywhere") hide assumptions.

**Learner $`\mathcal L`$.** The questions built the hypothesis carefully and then **attacked it from several sides**:
- temperature (Q4) → matter (Q5–Q6) → energy (Q7) → time (Q8);
- consequences (Q9–Q10) → testability (Q11) → philosophy of explanation (Q12).

This is good scientific practice: each prompt tested one necessary condition. The learner also returned at the end to the opening question (what is life?), closing the loop.

**Dynamics.** Two moments were decisive.
- **Q7, thermodynamics.** It showed that the hypothesis' central condition, the right temperature, is necessary but cannot supply the energy life needs. A uniform bath at room temperature is as useless to life as darkness.
- **Q12, meta-reflection.** It recognised that the answer "wherever the conditions exist" converts a historical question into a question about the nature of life. This is the deepest insight of the dialogue.

**What's missing.**
- Quantitative estimates of how many early star-forming peaks existed in Loeb's scenario.
- The chemistry of the origin of life: RNA world, metabolism-first, hydrothermal vents. This would make "the conditions" more concrete.
- The learner could also have questioned whether the definition chosen in Q1 should be revised after Q7. If life is defined thermodynamically, the energy source becomes part of the definition, not just a condition.
