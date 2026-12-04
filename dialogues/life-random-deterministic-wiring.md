# Random and Deterministic Wiring

*Energy, Climate, and Life — Random and Deterministic Wiring: The Case of *C. elegans**

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What does it mean that the wiring of a nervous system is random or deterministic?

**Claude:**

It's a question of **how much of the wiring is specified in advance** and how much is left to chance and experience.

**Deterministic (stereotyped) wiring.** The number of neurons, their identities, and their connections are the same in every individual of the species, as if built from a precise blueprint. You can give each neuron a name ("AVAL", "RIML") and find the same neuron, with the same partners, in every animal.

**Random (or stochastic) wiring.** Development follows general **rules**, not a list of connections:
- "neurons of type A project to region B";
- "connect to nearby cells with probability depending on distance";
- "strengthen connections that are active together".

The **statistics** of the network are reproducible (how many connections, their typical lengths, which layers connect). The **individual connections** are not. In the mammalian cortex, two individuals have the same areas and layers but no neuron-for-neuron correspondence. Experience then refines the connections (synaptic plasticity, pruning).

**In practice it's a spectrum.**
- Even "random" brains contain stereotyped elements: for example, the Mauthner cells of fish, two giant neurons that trigger the escape reflex, are identifiable in every individual.
- Even "deterministic" brains have variable details (see Q9).

The question's sharp contrast is better seen as two ends of a continuum: **genetically specified** versus **statistically specified plus learned**.


## Prompt 2

**Zvi:** Which animals have a nervous system with a fixed number of neurons and fixed connections between them?

**Claude:**

**The clearest examples are animals with *eutely*: a fixed number of cells in the adult body.**
- **Nematodes** (roundworms), above all ***Caenorhabditis elegans***, have exactly 302 neurons in the hermaphrodite and 385 in the male, with nearly identical connections.
- **Rotifers** (tiny aquatic animals) also have a fixed cell number, with a few hundred neurons.
- **Tardigrades** are often described as eutelic, though this is less clear-cut.
- The **sea squirt larva** (*Ciona*, a close relative of vertebrates) has about 177 neurons in its central nervous system, with a largely stereotyped connectome (Ryan et al. 2016).

**What about molluscs, which the question mentions?** Here I think the question's premise needs a correction.
- Molluscs such as the sea slug *Aplysia* or the pond snail *Lymnaea* have **large, individually identifiable neurons** with stereotyped connections in key circuits. That is why Eric Kandel used *Aplysia* to study the cellular basis of learning.
- But their total neuron numbers (about 20,000 in *Aplysia*) are **not fixed**, and many smaller neurons are not individually identifiable. Cephalopods (octopus, about 500 million neurons) are far from deterministic.

**Insects are also more stereotyped than "random".** The recent whole-brain connectomes of the fruit fly show that most cell types, and many of their connections, are reproducible across individuals and between the two sides of the brain (Schlegel et al. 2024). The same holds for the 30 neurons of the crab stomatogastric ganglion (Marder and Bucher 2007).

**So the better formulation:** small nervous systems tend to be highly stereotyped, and large ones increasingly rule-based and plastic. The best example of deterministic wiring is a worm, not a mollusc.


## Prompt 3

**Zvi:** What is *Caenorhabditis elegans*, and why did Sydney Brenner choose it as a model organism?

**Claude:**

***Caenorhabditis elegans*** is a free-living soil nematode, about **1 mm long**, transparent, that feeds on bacteria in rotting fruit and vegetation.
- Most individuals are **self-fertilising hermaphrodites**; about 0.1% are males.
- It develops from egg to adult in about **3 days** at 20 °C, and lives 2–3 weeks.

**Why Brenner chose it.** In 1963, after the genetic code was being cracked, Sydney Brenner wrote to Max Perutz that the next frontier was the **development and nervous system**. He wanted an organism in which one could link **genes to cells to behaviour**. *C. elegans* offered:
1. **Simple genetics.** Hermaphrodites self-fertilise, so mutations can be made homozygous easily. Males allow crosses. It can be frozen and revived.
2. **Speed and size.** A 3-day life cycle, thousands of worms on a single Petri dish, and it is cheap.
3. **Transparency.** Every cell can be seen alive under the microscope, in every developmental stage.
4. **A small, complete nervous system.** It was small enough to reconstruct entirely by electron microscopy, cell by cell.
5. **Behaviour.** It moves, finds food, avoids danger, and mates, with behaviours that can be scored and screened for mutants.

Brenner's founding paper, "The genetics of *Caenorhabditis elegans*" (1974), described about 100 genes affecting movement. The choice paid off spectacularly:
- the complete cell lineage (Sulston, 1970s–1983);
- the first connectome (White et al. 1986);
- the genes of programmed cell death (Horvitz);
- the first animal genome sequenced (1998);
- RNA interference (Fire and Mello);
- GFP as a biological marker (Chalfie).

Brenner, Horvitz and Sulston shared the 2002 Nobel Prize; Fire and Mello in 2006; Chalfie in 2008.


## Prompt 4

**Zvi:** How many cells and neurons does an adult *C. elegans* have? Is the number the same in every worm?

**Claude:**

**The adult hermaphrodite** has **959 somatic (body) cell nuclei**, of which **302 are neurons**, plus a variable number of germ cells (eggs and sperm), which continue to divide. **The adult male** has 1,031 somatic nuclei and **385 neurons**; the extra neurons serve mating.

**Is the number the same in every worm?** Yes, in wild-type worms raised normally, the somatic cell number is invariant. This is **eutely**. Somatic cells do not divide after development is complete; the worm grows by increasing cell size, not number. If a cell is destroyed (for example by laser ablation), it is not replaced.

**How the count is reached.** The embryonic and post-embryonic divisions generate **1,090 somatic cells** in the hermaphrodite. Exactly **131** of them die by programmed cell death (Q6), leaving 959. The same cells die in every worm.

The exceptions are mutants (for example cell-death mutants with extra surviving cells) and occasional developmental errors, which are rare.

![Three horizontal bars: 959, 302 and 131.](fig/life-random-deterministic-wiring-p04-1.svg)

*Figure 1. Cell counts of the adult C. elegans hermaphrodite: 959 somatic cells, 302 of them neurons. The invariant lineage makes 1,090 somatic cells, and the same 131 always die by programmed cell death.*


## Prompt 5

**Zvi:** What is an invariant cell lineage? How does the lineage of each cell determine where every neuron ends up?

**Claude:**

**A cell lineage** is the family tree of cells: which cell divided to give which daughters, all the way from the fertilised egg. **Invariant** means the tree is the **same in every individual**. The same divisions occur in the same order, with the same orientations and timing, and each terminal cell has the same fate.

John Sulston and colleagues traced the entire lineage of *C. elegans* by watching living, transparent embryos and larvae under the microscope, cell by cell (Sulston and Horvitz 1977; Sulston et al. 1983). It took years, and it is still the only complete lineage of an animal.

**How it determines where each neuron ends up.**
1. **Position and identity are linked to ancestry.** Each cell is named by its lineage. For example, "ABplaapppa" means: the AB blastomere, posterior daughter, left, anterior, and so on. Its position in the embryo follows from the geometry of the divisions.
2. **Fate determination.** Each division can be asymmetric, distributing transcription factors and signalling components unequally between the daughters. Neighbouring cells signal to each other through Notch, Wnt and other pathways. The result is a combination of transcription factors in each terminal cell, a "code" specifying its identity: which neurotransmitter, which receptors, which guidance molecules.
3. **Terminal selectors.** Oliver Hobert's work showed that specific transcription factors, called *terminal selectors*, activate the whole battery of genes that defines each neuron type.
4. **Mostly autonomous.** Because the lineage is invariant and signalling is local and reproducible, each neuron is born in roughly the same place with the same molecular identity in every worm. That makes it ready to find the same partners.

So in *C. elegans* the "blueprint" is not a wiring diagram in the genome. It is a **developmental program**. The same sequence of divisions and molecular decisions reproduces the same cells, which then wire themselves by the same rules.


## Prompt 6

**Zvi:** What is the role of programmed cell death in building the same nervous system in every worm?

**Claude:**

Programmed cell death (**apoptosis**) is an essential, precise part of the program. Of the 1,090 somatic cells generated in the hermaphrodite, **131 die**, the same 131 in every worm, at the same stage.

**What it does for the nervous system.**
- Most of the dying cells are **neuronal or neuron-like**. The lineage often produces a set of cells by a standard division pattern, and death removes the ones not needed in that position.
- It sculpts **sex differences**. Some neurons survive only in males (for mating) or only in hermaphrodites (for egg-laying), because they die in the other sex.
- It is part of what makes the final cell set exactly reproducible.

**The genetics.** Robert Horvitz and colleagues found the core machinery in *C. elegans* (Ellis and Horvitz 1986):
- **EGL-1** (a "BH3-only" protein) is turned on in the cells destined to die;
- it inhibits **CED-9** (a protector, like human BCL-2);
- this releases **CED-4** (like human APAF-1);
- CED-4 activates **CED-3**, a protease (a caspase) that dismantles the cell;
- neighbouring cells then engulf the corpse.

Remarkably, the same pathway exists in humans, where it regulates development and the immune system. Its failure contributes to cancer. Studying how a worm removes 131 cells led directly to cancer therapies (BCL-2 inhibitors such as venetoclax).

**What happens without it?** In *ced-3* mutants the 131 cells survive. The worms are mostly viable, with extra neurons, some of which integrate into circuits and cause subtle behavioural defects. That shows how precise the system normally is.


## Prompt 7

**Zvi:** How do genes guide the axons of neurons to their targets?

**Claude:**

A growing axon has a **growth cone** at its tip, a motile structure full of receptors that "sniffs" the environment and steers. Guidance works through a few families of molecular cues (Tessier-Lavigne and Goodman 1996), many discovered first in *C. elegans* or flies.

**1. Attraction and repulsion over distance.**
- **Netrin (UNC-6 in the worm).** Secreted along the ventral midline, it **attracts** axons carrying the receptor UNC-40 (DCC in vertebrates) and **repels** those carrying UNC-5. In *unc-6* mutants, axons that should grow ventrally or dorsally wander (Hedgecock et al. 1990).
- **Slit and Robo** (SLT-1 and SAX-3). They mainly **repel** axons, for example keeping them from crossing the midline.
- **Wnts.** These are gradients along the body axis that guide anterior–posterior growth.

**2. Contact-dependent cues.** Adhesion molecules and ephrins guide axons along the surfaces of other cells. **Pioneer axons** grow first; later ones follow them in bundles (fasciculation). The *C. elegans* nerve ring, the "brain", forms around a scaffold of pioneer neurons.

**3. Choosing synaptic partners.** Once in the right bundle, an axon must make synapses with the right partners. In the worm, contact between specific neurons, mediated by molecules such as SYG-1 and SYG-2, tells an axon *where* along its length to build synapses (Shen and Bargmann 2003). In the compact worm, much specificity comes simply from **which neurons are neighbours** in the bundles. Contact correlates strongly with connection.

**4. Combinatorial codes.** Each neuron expresses a combination of receptors and adhesion molecules, set by its terminal-selector transcription factors (Q5). The same few dozen guidance systems, used in different combinations and at different times, generate a reproducible wiring pattern with relatively few genes.


## Prompt 8

**Zvi:** What is a connectome, and which connectomes have been mapped so far?

**Claude:**

**A connectome** is a complete map of the neurons of a nervous system and the synaptic connections between them: who connects to whom, with what type of synapse (chemical or electrical), and how many synapses. The term was coined in 2005.

**How they are made.** The tissue is cut into thousands of ultra-thin slices (about 30–50 nm) or milled layer by layer. Each slice is imaged by electron microscopy, and every neuron and synapse is traced through the stack. This used to be done by hand; today it is done with machine learning plus human proofreading.

**Connectomes mapped so far:**

| organism | neurons | publication |
|---|---|---|
| ***C. elegans*** hermaphrodite | 302; about 5,000 chemical synapses, 600 gap junctions, 2,000 neuromuscular junctions | White et al. 1986, "The mind of a worm"; revised by Varshney et al. 2011 |
| ***C. elegans*** male (whole animal) | 385 | Cook et al. 2019 |
| *C. elegans* across development | 8 individuals, from L1 larva to adult | Witvliet et al. 2021 |
| *Ciona* larva | 177 CNS neurons | Ryan et al. 2016 |
| *Drosophila* larva | about 3,000 brain neurons | Winding et al. 2023 |
| **adult *Drosophila* brain** | about 140,000 neurons and 50 million synapses | FlyWire; Dorkenwald et al. 2024 |
| **mouse visual cortex** | about 1 cubic mm, roughly 200,000 cells and half a billion synapses | MICrONS Consortium 2025 |
| **human cortex** | a 1-cubic-mm fragment of temporal cortex (from neurosurgery) | Shapson-Coe et al. 2024 |

A whole mouse brain connectome is a major goal for the coming decade. A whole human connectome remains far beyond current technology, at about $`10^{14}`$ synapses.


## Prompt 9

**Zvi:** Are the connectomes of different worms really identical? What do comparisons of several individual worms show?

**Claude:**

**Not exactly. "Identical" is an approximation.** The strong connections are shared; many weak ones vary.

**What comparisons show.**
- **White et al. (1986)** already reconstructed parts of several worms and noted that the major connections were reproducible, but some synapses differed.
- **Witvliet et al. (2021)** reconstructed the brains (nerve rings) of **eight genetically identical worms**, from the first larval stage to adulthood:
  - a **core** of connections was present in all individuals and stable through development; these were mostly **strong** connections with many synapses;
  - a large fraction of connections was **variable** between individuals. These were mostly **weak** connections with one or two synapses, and they accounted for a much smaller fraction of the total synapses;
  - during development the brain grows mainly by **adding synapses to existing connections**, strengthening the core, and the network becomes more feed-forward.
- Brittin et al. (2021) and Cook et al. (2019) also found variation in synaptic details, while the overall architecture was conserved.

**What this means.**
- The *C. elegans* nervous system is a **deterministic skeleton with a variable periphery**.
- The variable part may come from developmental noise, environmental influences (temperature, food), or experience.
- The contrast between "deterministic" and "random" wiring is therefore quantitative even in the most deterministic animal known.

This was one of the two places in this dialogue where the question's premise ("the connections are fixed") turned out to be only approximately true.


## Prompt 10

**Zvi:** How does the genome encode the wiring of a brain? The genome of *C. elegans* has about 100 million base pairs. Is this enough information to encode all the connections of its nervous system? How much information would be needed for the human brain?

**Claude:**

Let's count bits.

**The *C. elegans* genome.** About $`10^8`$ base pairs at 2 bits per base gives about **$`2\times10^8`$ bits** (about 25 MB).

**The *C. elegans* connectome.** 302 neurons have $`302\times301\approx91{,}000`$ ordered pairs. Specifying *which* pairs are connected by about 7,000 directed connections takes
```math
\log_2\binom{91{,}000}{7{,}000}\approx3.6\times10^4\ \text{bits}\ (\approx4.3\ \text{KB}).
```
Adding synapse counts and the types of connection might multiply this by a few: about **$`10^5`$ bits**.

**So the worm's genome has about 1,000–5,000 times more raw capacity than its wiring diagram requires.** In principle there is plenty of room. But the genome is not a lookup table of connections. Most of it encodes proteins (about 20,000 genes) and regulatory sequences for the whole organism. The wiring is encoded **indirectly**: lineage, transcription-factor codes, guidance molecules and adjacency (Q5–Q7). The invariance comes from a reproducible developmental program, not from storing each synapse.

**The human brain.**
- About **86 billion neurons** (Azevedo et al. 2009) and about **$`10^{14}`$–$`10^{15}`$ synapses**.
- Specifying one synapse explicitly (which presynaptic and which postsynaptic neuron) needs $`2\log_2(8.6\times10^{10})\approx73`$ bits.
- For $`1.5\times10^{14}`$ synapses that is about **$`10^{16}`$ bits**, roughly a petabyte.
- The human genome: $`3.1\times10^9`$ base pairs, so about **$`6\times10^9`$ bits** (750 MB).

**The genome is about a million times too small to specify the human connectome explicitly.** This is the **"genomic bottleneck"** (Zador 2019). It forces large brains to be built from compressed rules (developmental programs, statistical wiring) and then refined by **learning** from the environment. The worm can afford a blueprint; we must rely on recipes plus experience.

![Log-scale bars: worm connectome 1e5, worm genome 2e8, human genome 6e9, human synapses 1e16 bits.](fig/life-random-deterministic-wiring-p10-1.svg)

*Figure 2. Information budgets from the dialogue. The worm's genome (about 2 × 10⁸ bits) could in principle spell out its whole connectome (about 10⁵ bits); the human genome (6 × 10⁹ bits) is a million times too small to list 10¹⁴–10¹⁵ synapses, so human wiring must follow rules, activity and chance.*


## Prompt 11

**Zvi:** What are the advantages of random wiring for learning and for robustness? What are the advantages of deterministic wiring for small animals with short lives?

**Claude:**

**Advantages of random (rule-based) wiring plus learning:**
1. **Scalability.** As Q10 showed, a large brain can't be specified explicitly. Rules plus randomness can build arbitrarily large networks from a small genome.
2. **Adaptability and learning.** A network that is not fixed in detail can be shaped by experience to fit the particular environment an individual lives in. That matters for long-lived animals in complex, changing environments.
3. **Robustness.** Random networks with redundancy degrade gracefully. Losing some neurons or connections doesn't break a specific circuit, because the function is distributed. A brain built by rules can also compensate developmentally (for example, by rewiring after injury).
4. **Diversity.** Individual differences provide raw material for different strategies within a population.
5. **A good starting point for learning.** Random connectivity provides a rich set of features (see the reservoir computing idea in Q14).

**Advantages of deterministic wiring for small, short-lived animals:**
1. **Ready from birth.** *C. elegans* must find food, avoid danger, and reproduce within days, with no time for a long learning period. Hatching with working circuits is crucial.
2. **Economy.** With only 302 neurons, each neuron must have a specific job. Random wiring in a tiny network would waste scarce resources and produce many non-functional individuals.
3. **Reliability in a predictable niche.** If the relevant environment (soil, bacteria, temperature, oxygen) is consistent across generations, a hard-wired solution refined by evolution beats individual learning.
4. **Genetic optimisation.** A fixed circuit can be tuned precisely by natural selection over millions of generations. Evolution "learns" for the species instead of the individual learning for itself.

**In short,** the trade-off is between **evolutionary learning** (deterministic wiring, encoded in the genome) and **individual learning** (random wiring plus plasticity). Small, short-lived animals in stable niches favour the first; large, long-lived animals in variable environments favour the second.


## Prompt 12

**Zvi:** How can a worm with a fixed nervous system still learn?

**Claude:**

Because **fixed wiring does not mean fixed strength or fixed chemistry**. *C. elegans* learns in several well-documented ways.

**Forms of learning:**
- **Habituation.** Tap the dish repeatedly and worms reverse less and less. The response recovers after rest. This is non-associative learning, with short- and long-term forms (Rankin et al. 1990).
- **Associative learning.**
  - Worms learn to associate a **temperature** with food, then migrate to that temperature (thermotaxis; Mori and Ohshima 1995).
  - They learn to associate **salt concentrations** or **odours** with food or starvation, reversing their preference.
  - They learn to **avoid pathogenic bacteria** after an infection.
- **Imprinting.** Early exposure to odours changes adult preferences.

**Mechanisms, with the same wiring diagram:**
1. **Synaptic plasticity.** The strength of existing synapses changes. For example, the number of glutamate receptors (GLR-1) at certain synapses decreases during habituation.
2. **Neuromodulation.** Serotonin, dopamine, octopamine and **over 100 neuropeptides** act outside synapses, as a "wireless" network that reconfigures the circuit depending on hunger, experience and state. The neuropeptide connectome is far denser than the synaptic one (Bentley et al. 2016; Ripoll-Sánchez et al. 2023).
3. **Changes in gene expression** inside neurons, altering their excitability and receptor composition.
4. **The variable periphery** of weak, variable connections (Q9) may itself be shaped by experience.

**So the connectome is a fixed *graph*, but the *weights* and the *operating mode* change.** In machine-learning terms, the architecture is fixed and the parameters are learned. This is a useful lesson for Q14.


## Prompt 13

**Zvi:** If we know every connection, can we predict the behavior of the worm? What does the OpenWorm project try to do?

**Claude:**

**No, not from the wiring diagram alone.** The connectome is necessary, but far from sufficient. Bargmann and Marder (2013) explained why in a famous essay. What's missing:
1. **Signs and strengths.** Electron microscopy shows that two neurons are connected, but not whether the synapse is excitatory or inhibitory, or how strong it is. The same neurotransmitter can excite through one receptor and inhibit through another.
2. **Neuronal dynamics.** Most *C. elegans* neurons use graded potentials rather than spikes. Some fire all-or-none action potentials (Liu et al. 2018). Each neuron's response properties must be measured.
3. **Neuromodulation.** The extrasynaptic peptide network (Q12) can switch circuits between different states, such as roaming versus dwelling, or hungry versus fed. The same wiring can produce different behaviours.
4. **Body and environment.** Behaviour emerges from the brain in a loop with muscles, body mechanics, sensory feedback and a physical environment.

**What has worked.** Whole-brain calcium imaging of immobilised worms showed that much of the nervous system's activity lies on a **low-dimensional** trajectory corresponding to motor commands (Kato et al. 2015). Partial models of specific circuits (locomotion, chemotaxis) predict behaviour quite well when supplemented with physiological measurements.

**OpenWorm** is an open-science project, started in 2011, to build a complete computer simulation of *C. elegans* (Szigeti et al. 2014). It includes:
- the neural network, based on the connectome, with neuron models (the "c302" framework);
- the muscles and body mechanics, simulated with fluid–structure interaction ("Sibernetic");
- the environment.

It has produced simulated crawling and swimming, and important open tools and datasets. But a simulation that reproduces the full behavioural repertoire, let alone learning, has not yet been achieved, mainly because the missing parameters (items 1–3) are still being measured.

The lesson is that **structure constrains function but does not determine it**. That is humbling for those who hope to understand the human brain from its connectome.


## Prompt 14

**Zvi:** How are artificial neural networks initialized? Is random initialization similar to random wiring in the brain, and what can the designers of artificial networks learn from a brain whose wiring is fixed?

**Claude:**

**How artificial networks are initialized.** Before training, the weights of an artificial neural network are set **randomly**, typically drawn from a Gaussian or uniform distribution with a carefully chosen scale:
- **Xavier/Glorot initialisation** (Glorot and Bengio 2010): variance $`\approx2/(n_{\text{in}}+n_{\text{out}})`$;
- **He initialisation** (He et al. 2015), for ReLU networks: variance $`\approx2/n_{\text{in}}`$.

These scales keep the signal from exploding or vanishing as it passes through many layers. **Randomness is needed to break symmetry.** If all weights started equal, all neurons in a layer would learn the same thing.

**Is this like random wiring in the brain?** Partly.
- **Similar:** both start from a statistically specified, non-functional state and acquire function through learning. The structure of the statistics matters. Initialization scale in artificial networks plays a role similar to the developmental rules that set the density and distance-dependence of brain connections.
- **Different:**
  - Artificial networks usually have **full connectivity** between layers, and the randomness is in the **weights**. In the brain, the randomness is partly in the **existence** of connections (sparse graphs).
  - The **architecture** of artificial networks (layers, convolutions, attention) is designed and fixed, like an innate blueprint. Only the weights are learned.
  - Brains don't learn by backpropagation from scratch. They start with substantial innate structure.

**What can designers learn from a brain whose wiring is fixed?**
1. **Innate structure is powerful.** *C. elegans* hatches ready to act. In AI, the analogues are **inductive biases** in architecture (convolutional networks "know" about locality and translation invariance) and **pre-trained models** that are fine-tuned rather than trained from scratch. Zador (2019) argued that animals' innate abilities come from a "genomic bottleneck" that compresses circuits into rules, and suggested the same as a principle for AI. Later work showed that networks compressed through such a bottleneck retain much of their performance (Shuvaev et al. 2024).
2. **Architecture can matter more than weights.** "Weight agnostic neural networks" (Gaier and Ha 2019) found architectures that perform tasks even with random shared weights. The "lottery ticket hypothesis" (Frankle and Carbin 2019) showed that large random networks contain small sub-networks that can be trained alone to full accuracy. Both suggest that a good **wiring diagram** carries much of the function.
3. **Learning with fixed wiring.** As in the worm (Q12), one can freeze the architecture and adapt a small number of parameters or neuromodulatory gains. Fine-tuning methods that adjust only a few parameters are a modern example. **Reservoir computing** (echo state networks) is a related idea: the internal connections are random and fixed, and only the readout is trained.
4. **Sparsity and economy.** The worm's 302 neurons achieve a lot with sparse, specific connectivity. This motivates sparse and efficient networks for small devices.

So both brains and machines start from connections that are **partly given and partly random**, then learn. The worm is the extreme case of "given", and modern AI is moving from "random" toward "given" through pre-training and architectural priors.

![Two bell curves of initial weights, the He curve slightly wider than the Xavier curve.](fig/life-random-deterministic-wiring-p14-1.svg)

*Figure 3. Artificial networks start from random weights whose spread is tuned to the number of inputs, so signals neither explode nor vanish through many layers. Like random wiring in large brains, the structure comes later, from learning.*


## Prompt 15

**Zvi:** Can we describe the wiring of a nervous system with random graph models, such as the Erdős–Rényi model?

**Claude:**

**Partly. The Erdős–Rényi model is a useful baseline, but real nervous systems differ from it in measurable ways.**

**The Erdős–Rényi model** $`G(n,p)`$: each pair of nodes is connected independently with probability $`p`$. For the *C. elegans* network ($`n\approx280`$ in the main connected component, average degree about 14, so $`p\approx0.05`$), it would predict:
- a **Poisson** degree distribution, with most neurons having close to 14 connections;
- a **clustering coefficient** $`C\approx p\approx0.05`$ (the probability that two neighbours of a neuron are connected);
- short paths: average path length $`L\approx\ln n/\ln k\approx2.1`$.

**What the real network shows:**

| property | *C. elegans* | Erdős–Rényi with the same $`n`$, $`k`$ |
|---|---|---|
| clustering $`C`$ | 0.28 | 0.05 |
| path length $`L`$ | 2.65 | 2.25 |
| degree distribution | broad, with hubs (command interneurons such as AVA have very many connections) | narrow (Poisson) |
| motifs | over-represented feed-forward loops and reciprocal connections | none special |
| rich club | hubs preferentially connected to each other | none |

1. **Small world.** The *C. elegans* network has short paths like a random graph but much higher clustering. Watts and Strogatz (1998) used it, with the power grid and film actors, as one of the three founding examples of **small-world networks**.
2. **Hubs and rich clubs.** A few highly connected interneurons form a densely interconnected core, a "rich club" (Towlson et al. 2013).
3. **Network motifs.** Certain small subgraphs, such as the feed-forward loop, occur far more often than in random graphs with the same degrees (Milo et al. 2002).
4. **Spatial embedding.** Neurons connect preferentially to physical neighbours. **Random geometric graphs** and distance-dependent models fit better than Erdős–Rényi.

**Better random models:**
- the **configuration model**, which preserves each neuron's degree;
- **stochastic block models**, with neuron types as blocks;
- **spatial (geometric) random graphs**;
- for the mammalian cortex, "**Peters' rule**", which says connections are proportional to the physical overlap of axons and dendrites. It works statistically in some regions but fails in specific circuits.

**The deeper point.** For *C. elegans*, the connectome is **one specific graph**, nearly the same in every worm, so a random-graph model can only describe its statistics, not explain it. For large brains, random-graph models are more natural, because the wiring really is statistically specified. Even there, specific rules (cell types, layers, distance) are essential. So the best description is **structured randomness**: random graphs with the constraints of biology built in.

![Two curves versus rewiring probability on a log axis: path length drops early, clustering drops late; the gap is shaded.](fig/life-random-deterministic-wiring-p15-1.svg)

*Figure 4. Rewiring a regular ring lattice (280 nodes, 14 neighbours each, like the worm's main network) at random. A few random shortcuts collapse the path length while clustering stays high: the "small-world" regime where the C. elegans connectome sits, unlike an Erdős–Rényi graph with its low clustering.*


## Prompt 16

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** The biology:
- eutely and the invariant lineage of *C. elegans* (959 cells, 302 neurons, 131 programmed deaths);
- axon guidance molecules;
- connectomes from the worm (1986) to the fly brain (2024) and mammalian cortex fragments;
- variability between individual worms (a strong core with variable weak connections);
- learning with fixed wiring;
- the genomic bottleneck, a factor of about a million for the human brain;
- the small-world, hub-rich structure of real neural networks.

**Discourse $`\mathcal D`$.** The question came with two claims from popular discourse:
- "molluscs are deterministic, insects and vertebrates random";
- "the worm's connections are fixed".

The dialogue tested both. The best example of deterministic wiring is a nematode, not a mollusc. Insects are also quite stereotyped. And even in the worm, variability exists in the weak connections. The comparison with AI ("neural networks") is another piece of discourse. The answers drew real parallels (initialization, innate structure, fixed architecture with learned weights) and real differences.

**Learner $`\mathcal L`$.** The questions:
- defined the terms (Q1);
- checked the premise (Q2);
- learned the system (Q3–Q8);
- **tested the premise again** with data (Q9);
- explained the phenomenon with information theory (Q10) and evolutionary trade-offs (Q11);
- explored the consequences for learning (Q12), prediction (Q13), AI (Q14) and mathematical modelling (Q15).

This is an excellent structure, especially the two premise checks.

**Dynamics.** The decisive move was **counting bits** (Q10). It turned a descriptive contrast ("some brains are fixed, others random") into an explanation: a small nervous system *can* be specified by its genome, while a large one cannot, by a factor of a million. That forces the large brain to use rules, randomness and learning. The final questions then used this insight to connect neuroscience with machine learning and random-graph theory.

**What's missing.**
- A quantitative analysis of the connectome data itself, for example computing the clustering, degree distribution and motifs from the published *C. elegans* adjacency matrix, rather than citing the values.
- Comparison of variability across species (worm versus fly versus mouse) on the same scale.
- An evolutionary perspective on how deterministic wiring evolved in nematodes, and whether it's ancestral or derived.
