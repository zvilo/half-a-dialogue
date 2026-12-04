# Evolution and DNA

*Energy, Climate, and Life — Evolution and DNA*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What did Darwin mean by natural selection, and how does his view differ from Lamarck's?

**Claude:**

**Darwin's natural selection** (*On the Origin of Species*, 1859) follows from four observations:
1. **Variation.** Individuals in a population differ in their traits.
2. **Heredity.** Many of these differences are inherited.
3. **Overproduction.** More offspring are born than can survive and reproduce.
4. **Differential success.** Individuals whose inherited traits suit them better to their environment leave, on average, more offspring.

The conclusion follows: over generations, favourable inherited variations become more common, and populations become adapted. Over long times, this produces new species. Selection doesn't create variation; it **filters** variation that arises for other reasons. Darwin didn't know the source of variation: genetics came later.

**Lamarck** (*Philosophie zoologique*, 1809) proposed a different mechanism:
- the **inheritance of acquired characteristics**: traits developed during an organism's life, by use or disuse, are passed on. The textbook example is the giraffe stretching its neck to reach leaves, with its offspring born with longer necks;
- an inner tendency of life toward greater complexity.

**The key difference** is the direction of causation.
- In Lamarck's view, the environment *instructs* the organism, which changes and passes the change on.
- In Darwin's view, the variation is *undirected*, and the environment *selects* among it.

**Two nuances.**
- Darwin himself was not purely "Darwinian". He accepted some inheritance of acquired traits through his (wrong) theory of "pangenesis".
- Modern biology has found **epigenetic inheritance**, chemical marks on DNA that can sometimes pass to the next generation, and **CRISPR immunity** in bacteria, which literally writes a record of past infections into the genome. These are limited, Lamarck-like mechanisms. But the main engine of adaptation is still variation plus selection. In animals, the separation of germ cells from body cells (the "Weismann barrier") prevents most acquired changes from being inherited.


## Prompt 2

**Zvi:** What is a mutation, and how does a new mutation spread through a population?

**Claude:**

**A mutation** is a change in the DNA sequence. The main kinds:
- **Point mutations:** one base replaced by another (for example C → T). These can be silent, change an amino acid, or create a stop signal.
- **Insertions and deletions** of one or more bases. In a gene, they can shift the reading frame.
- **Duplications** of genes or whole genomes. These are a major source of new genes.
- **Chromosomal rearrangements:** inversions, translocations, fusions. For example, human chromosome 2 is a fusion of two ape chromosomes.
- **Insertions of mobile elements** (transposons, retroviruses).

**How often?** In humans, about $`1.2\times10^{-8}`$ new mutations per base per generation. That is about **60–70 new mutations per child**, most of them from the father, and more with older fathers (Kong et al. 2012). Most are neutral; some are harmful; very few are beneficial.

**How a new mutation spreads.** It starts as **a single copy** in one individual. Its fate is then governed by two forces:
1. **Random genetic drift.** Which individuals reproduce, and which of their gene copies they pass on, is partly chance. In a population of $`N`$ individuals, a **neutral** mutation reaches fixation (100% frequency) with probability $`1/N`$ (for haploids; $`1/2N`$ for diploids). Almost all are lost.
2. **Natural selection.** If the mutation increases reproductive success by a fraction $`s`$ (the selection coefficient), it tends to increase. But at the beginning, when only a few copies exist, chance dominates. **Even a beneficial mutation is usually lost**: it survives with probability of only about $`2s`$. With $`s=1\%`$, that is 2%. (The next question gives the details.)

Once it is common enough (more than about $`1/(Ns)`$ in frequency), selection takes over and its rise becomes almost deterministic, following a logistic (S-shaped) curve.

![Rising curve of fixation probability versus selection coefficient on log axes, approaching the 2s line.](fig/life-evolution-dna-p02-1.svg)

*Figure 1. Chance that a single new beneficial mutation takes over a population of 1,000 (Kimura's formula). Even a 1% advantage succeeds only about 2% of the time: early on, a rare allele is lost by chance far more often than it is saved by selection.*


## Prompt 3

**Zvi:** How long does it take for a beneficial mutation to spread through a population? Can you model this process with the Wright–Fisher model?

**Claude:**

**The Wright–Fisher model** is the standard model of genetic drift. A population has $`N`$ individuals (I'll use haploids for simplicity), with non-overlapping generations. Each generation, the next one is formed by drawing $`N`$ individuals at random, with replacement, from the parents. Individuals with the mutation are weighted by $`1+s`$.

If the current frequency of the mutation is $`p`$, then
```math
p'=\frac{p(1+s)}{1+ps},\qquad\text{number of copies next generation}\sim\text{Binomial}(N,p').
```

**Results from theory** (diffusion approximation, Kimura 1962):
- **Fixation probability** of a single new copy:\
$`\displaystyle P_{\text{fix}}=\frac{1-e^{-2s}}{1-e^{-2Ns}}\approx2s\quad(Ns\gg1),\qquad P_{\text{fix}}=\frac1N\quad(s=0).`$
- **Time to fixation**, given that it fixes:\
$`\displaystyle T_{\text{fix}}\approx\frac{2}{s}\left(\ln(2Ns)+\gamma\right)\ \text{generations},\qquad\gamma\approx0.577,`$\
compared with about $`2N`$ generations for a neutral mutation.

So **selection makes fixation fast**. The time grows only logarithmically with the population size, instead of linearly.

**I checked this with a simulation** ($`N=1000`$; 40,000 runs per value of $`s`$; the code is in Q9):
```
   s    P_fix(sim)  diffusion  branching   T_fix(sim)  theory
 0.00     0.0013     0.0010     0.0000        2075     2000
 0.01     0.0196     0.0198     0.0197         717      715
 0.02     0.0389     0.0392     0.0390         429      427
 0.05     0.0924     0.0952     0.0937         210      207
 0.10     0.1748     0.1813     0.1761         120      118
```
The agreement is excellent. For larger $`s`$ the diffusion formula slightly overestimates $`P_{\text{fix}}`$. The exact survival probability of the early, branching-process phase (the "branching" column) matches the simulation better.

**Real examples.**
- **Lactase persistence** (digesting milk as an adult) has an estimated selection coefficient of about **0.09–0.19** in Northern Europeans (Bersaglieri et al. 2004). It rose to high frequency within about 5,000–10,000 years, a few hundred generations.
- In bacteria and viruses, with huge populations and short generations, beneficial mutations sweep within weeks or months. That is what we saw with SARS-CoV-2 (Q7).

![Forty trajectories; most grey ones drop to zero quickly, one or two blue ones rise in an S curve to 1.](fig/life-evolution-dna-p03-1.svg)

*Figure 2. Simulated spread of a new mutation with a 2% advantage, as in the dialogue's program. Most runs die out within a few generations (grey); the few that escape early loss sweep to fixation along an S-shaped curve, in about (2/s)(ln 2Ns + 0.58) generations.*


## Prompt 4

**Zvi:** Can the DNA of one organism change the DNA of another organism? Can you explain horizontal gene transfer?

**Claude:**

**Yes. This is horizontal (or lateral) gene transfer**, the movement of genes between organisms other than from parent to offspring. In bacteria it is common and has huge practical consequences. In animals and plants it is rarer, but real.

**The three classic mechanisms in bacteria:**
1. **Transformation.** A bacterium takes up free DNA from its environment. Griffith (1928) saw harmless pneumococci become virulent after exposure to dead virulent ones. Avery, MacLeod and McCarty (1944) showed that the "transforming principle" was DNA, the first proof that genes are made of DNA.
2. **Transduction.** A **virus** (bacteriophage) accidentally packages a piece of its host's DNA and injects it into the next host (Zinder and Lederberg 1952).
3. **Conjugation.** Bacteria connect through a tube (pilus) and transfer **plasmids**, small circles of DNA (Lederberg and Tatum 1946). Plasmids often carry **antibiotic-resistance genes**. This is why resistance spreads so fast between species of bacteria in hospitals and farms.

**In eukaryotes:**
- **Endosymbiosis.** Mitochondria and chloroplasts were once free-living bacteria. Many of their genes moved into the host's nucleus. This is the largest gene transfer in our history.
- **The sweet potato** contains genes from the bacterium *Agrobacterium*, inserted thousands of years ago. It is a "natural GMO" (Kyndt et al. 2015).
- **Insects** carry genes from the bacterium *Wolbachia*. Bdelloid rotifers have acquired thousands of foreign genes.
- **Retroviruses** insert their DNA into ours (next question).

So the question's "DNA of one organism changing the DNA of another" happens in all three domains of life, through infection, ingestion and symbiosis.


## Prompt 5

**Zvi:** What fraction of the human genome comes from ancient viruses, and how did viral DNA become part of our genome?

**Claude:**

**About 8% of the human genome consists of endogenous retroviruses (ERVs)**, remnants of ancient viral infections (Lander et al. 2001). If we count all retrotransposons (LINEs, SINEs, and LTR elements, which have a related copy-and-paste mechanism), about **40–45%** of our genome is made of mobile genetic elements. Only about 1–2% codes for proteins.

**How viral DNA got there.**
1. **Retroviruses** (like HIV today) carry their genome as RNA. In the host cell, the enzyme **reverse transcriptase** copies it into DNA, and **integrase** inserts that DNA into the host's chromosome. This is part of their normal life cycle.
2. If the infected cell is a **germ cell** (egg or sperm, or their precursors), the inserted provirus is passed to the offspring. It is then in every cell of the descendants.
3. Over generations, the viral copy spreads through the population by drift or selection, like any mutation. It usually accumulates mutations that disable it, and it becomes a "fossil".

**Evidence that this happened:** the same ERV insertions sit at **exactly the same positions** in the genomes of humans and chimpanzees, and some in all primates. That is strong evidence of shared ancestry, since the chance of independent insertion at the same site is negligible.

**Viruses that became useful.** Some viral genes were "domesticated":
- **Syncytin**, which forms the fused cell layer of the placenta, comes from the envelope gene of an ancient retrovirus (Mi et al. 2000). Different mammal lineages captured different syncytins independently.
- The neuronal gene **Arc**, important for memory, forms virus-like capsids and transfers RNA between neurons. It is derived from a retrotransposon (Pastuzyn et al. 2018).
- ERV sequences also act as **switches** regulating immune genes.

So, in a real sense, a virus's DNA "changed the DNA of entire populations". It did so for our species, and the change became part of what makes us mammals.

![One stacked horizontal bar: thin blue protein-coding sliver, orange ERV segment, light orange mobile elements, grey remainder.](fig/life-evolution-dna-p05-1.svg)

*Figure 3. Approximate composition of the human genome as quoted in the dialogue: about 8% endogenous retroviruses, 40–45% mobile elements in all, and only 1–2% protein-coding sequence. Segment widths are approximate.*


## Prompt 6

**Zvi:** What is a gene drive, and how could it change an entire population of mosquitoes?

**Claude:**

**A gene drive is a genetic element that is inherited by more than the usual 50% of offspring**, so it spreads through a population even if it doesn't help, or even harms, its carriers (Burt 2003).

**How a CRISPR "homing" drive works** (Esvelt et al. 2014):
1. The drive is inserted into a chromosome. It encodes **Cas9** (molecular scissors) and a **guide RNA** that targets the matching site on the other copy of that chromosome.
2. In the germline of a heterozygous individual, Cas9 **cuts the chromosome that lacks the drive**.
3. The cell repairs the cut by copying the intact chromosome as a template. That copies the **drive** into the break.
4. The individual becomes homozygous for the drive in its germ cells, so almost **all** of its offspring inherit it, instead of half.

Inheritance rates of over 95% have been achieved in mosquitoes (Gantz et al. 2015).

**Spreading through a population.** If almost every carrier passes the drive to almost all of its offspring, the drive's frequency roughly **doubles every generation** while rare. In a population that mixes well it can reach most individuals within **10–20 generations**, about a year for mosquitoes.

**Two strategies against malaria:**
- **Population suppression.** The drive disrupts a gene needed for female fertility. In a famous experiment, a drive targeting the *doublesex* gene **eliminated caged populations** of *Anopheles gambiae* within 7–11 generations (Kyrou et al. 2018).
- **Population modification.** The drive carries genes that block the malaria parasite in the mosquito, without reducing the mosquito population.

**Concerns:**
- **Resistance.** The repair can go wrong and create cut-resistant alleles that block the drive.
- **Ecological effects** of suppressing a species.
- **Spread across borders.** A drive does not respect national boundaries, which raises questions of consent and regulation.

To my knowledge, gene-drive mosquitoes have so far been tested only in laboratories and large indoor cages, while field trials are being prepared under international guidance.

**For the question:** this is the most literal answer. A gene-drive mosquito is an **animal** whose engineered DNA can change the DNA of an **entire population**.

![Orange S-shaped curve rising from 0.01 to nearly 1 over about 12 generations; flat blue line at 0.01.](fig/life-evolution-dna-p06-1.svg)

*Figure 4. Spread of a CRISPR homing drive released at 1%, assuming random mating, no fitness cost and 95% transmission from heterozygotes (simple recursion p' = p + 0.95 p(1 − p)). An ordinary neutral gene stays at 1%; the drive reaches most of the population within about 10–15 generations.*


## Prompt 7

**Zvi:** What did the variants of the virus that caused the COVID-19 pandemic teach us about evolution in real time?

**Claude:**

The pandemic was the first time evolution was watched in real time, globally, with millions of genome sequences shared publicly (through GISAID and Nextstrain; Hadfield et al. 2018). Several lessons:

**1. Natural selection is fast and visible.** Successive variants **replaced** their predecessors within months, as selective sweeps:
- Alpha (B.1.1.7), first detected in the UK in late 2020, was about 50–100% more transmissible (Volz et al. 2021);
- Delta (India, 2021) replaced Alpha;
- Omicron (southern Africa, November 2021) swept the world within weeks (Viana et al. 2022), driven by immune escape as well as transmissibility.

These are exactly the logistic curves of population genetics, measured day by day.

**2. The fitness landscape changed.** Early on, selection favoured **transmissibility**. As immunity from infection and vaccines grew, selection shifted to **immune escape**. The environment, the immune profile of the human population, evolved along with the virus.

**3. Convergent evolution.** The same mutations, such as N501Y and E484K in the spike protein, arose **independently** in different lineages. That is the signature of strong selection on particular positions.

**4. Saltations, not only gradual change.** The virus normally accumulates about two mutations per month. Omicron appeared with more than 30 spike mutations at once. The leading explanation is long-term evolution inside a **chronically infected, immunocompromised patient**, where the virus can explore many mutations before re-emerging (Markov et al. 2023).

**5. Recombination.** When two variants infect the same person, they can recombine. The "XBB" lineages were recombinants, a reminder that evolution is not only a branching tree.

**6. Prediction is possible, but limited.** Deep mutational scanning and fitness models now forecast which mutations will succeed with some skill, but specific variants remain hard to predict.

In the language of the question: SARS-CoV-2's RNA mutated in ways that changed the genetic makeup of the **viral population** worldwide. It did not change *our* DNA, since coronaviruses don't integrate into the host genome.


## Prompt 8

**Zvi:** The question asks about an animal. Is a virus an animal? Is it alive?

**Claude:**

**A virus is certainly not an animal.** Animals are multicellular eukaryotes: organisms made of cells with nuclei, belonging to the kingdom Animalia. Viruses have no cells at all. A virus particle is genetic material (DNA or RNA) in a protein coat, sometimes with a lipid envelope.

**Is a virus alive? It depends on the definition** (we discussed definitions in the previous dialogue).
- **Arguments against:**
  - outside a cell, a virus particle has no metabolism, does not grow, and does not respond;
  - it is completely dependent on a host's machinery to replicate;
  - it can be crystallised like a chemical (tobacco mosaic virus, 1935).
- **Arguments for:**
  - viruses have genes, mutate and **evolve by natural selection**, which satisfies the Darwinian definition;
  - **giant viruses** such as Mimivirus (La Scola et al. 2003) have genomes larger than some bacteria and genes for parts of the protein-synthesis machinery. They are even infected by their own viruses ("virophages").
- **A middle view:** Forterre's **"virocell" concept** (Forterre 2013). The living form of a virus is the *infected cell*, which is reprogrammed to produce viruses. The particle is just its "seed" or "spore".

**So, the question.** "Which animal's DNA can mutate in a way that changes the DNA of entire populations?" has several answers, depending on how literally one reads "animal":
1. **Retroviruses**: not animals, but their DNA did change our DNA permanently (8% of our genome).
2. **Gene-drive mosquitoes**: real animals whose engineered DNA spreads through whole populations.
3. **Humans**: the animal whose technology (CRISPR, gene drives) can rewrite the genomes of other species' populations.

The word "animal" is the trap, and examining it is the point.


## Prompt 9

**Zvi:** Write a Python program that simulates the spread of a mutation in a population.

**Claude:**

Here is a Wright–Fisher simulation of a single new beneficial mutation. It estimates the fixation probability and the fixation time, compares them with theory, and plots some trajectories.

```python
"""Wright-Fisher simulation of a new beneficial mutation (haploid population of size N,
selection coefficient s).  Each generation: p' = p(1+s)/(1+ps); next count ~ Binomial(N, p').
Compares the fixation probability and the mean time to fixation with diffusion theory:
  P_fix = (1 - exp(-2s)) / (1 - exp(-2Ns))   (Kimura; ~2s when Ns >> 1)
  T_fix ~ (2/s) (ln(2Ns) + 0.577)  generations, conditional on fixation (Ns >> 1).
Also the exact survival probability of a Poisson(1+s) branching process, which the
diffusion formula approximates for small s."""
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def run(N, s, rng, record=False):
    k, t, traj = 1, 0, [1 / N]
    while 0 < k < N:
        p = k / N
        k = rng.binomial(N, p * (1 + s) / (1 + p * s))
        t += 1
        if record:
            traj.append(k / N)
    return k == N, t, traj

def experiment(N, s, reps, seed=0):
    rng = np.random.default_rng(seed)
    fixed, times = 0, []
    for _ in range(reps):
        f, t, _ = run(N, s, rng)
        if f:
            fixed += 1; times.append(t)
    return fixed / reps, (np.mean(times) if times else np.nan)

if __name__ == "__main__":
    N = 1000
    print(f"N = {N}")
    print("   s    P_fix(sim)  diffusion  branching   T_fix(sim)  theory")
    for s in (0.0, 0.01, 0.02, 0.05, 0.1):
        reps = 40000 if s > 0 else 20000
        P, T = experiment(N, s, reps)
        Pth = 1 / N if s == 0 else (1 - np.exp(-2*s)) / (1 - np.exp(-2*N*s))
        Tth = 2 * N if s == 0 else 2 / s * (np.log(2 * N * s) + 0.5772)   # neutral: ~2N
        Pbr = 0.0 if s == 0 else brentq(lambda x: 1 - x - np.exp(-(1 + s) * x), 1e-9, 1)
        print(f"{s:5.2f}   {P:8.4f}   {Pth:8.4f}   {Pbr:8.4f}   {T:9.0f}   {Tth:6.0f}")
    # plot a few trajectories that reach fixation
    rng = np.random.default_rng(3)
    plt.figure(figsize=(7, 3.5))
    shown = 0
    while shown < 8:
        f, t, traj = run(N, 0.05, rng, record=True)
        if f:
            plt.plot(traj, lw=1); shown += 1
    plt.xlabel("generation"); plt.ylabel("frequency of the mutation")
    plt.title("Beneficial mutation (s = 0.05, N = 1000): runs that reach fixation")
    plt.tight_layout(); plt.savefig("wf_trajectories.png", dpi=130)
```

**Output** (it runs in a few seconds):
```
N = 1000
   s    P_fix(sim)  diffusion  branching   T_fix(sim)  theory
 0.00     0.0013     0.0010     0.0000        2075     2000
 0.01     0.0196     0.0198     0.0197         717      715
 0.02     0.0389     0.0392     0.0390         429      427
 0.05     0.0924     0.0952     0.0937         210      207
 0.10     0.1748     0.1813     0.1761         120      118
```

**What the simulation shows.**
1. **Most beneficial mutations are lost.** With $`s=0.05`$, about 91% disappear, almost always in the first few generations while they are rare.
2. **The successful ones follow an S-curve.** In the plot, they wander randomly near zero for a while, then rise almost deterministically.
3. **Selection is fast.** A neutral mutation that fixes takes about 2,000 generations; one with $`s=0.05`$ takes about 200.

**Natural extensions:**
- diploid organisms with dominance;
- a gene drive (inheritance probability $`>1/2`$ instead of fitness $`1+s`$);
- a changing environment, where $`s`$ changes sign, as for the virus variants;
- spatial structure, where the spread becomes a travelling wave (Fisher 1937).


## Prompt 10

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** The established science:
- natural selection;
- the molecular nature of mutations;
- the Wright–Fisher model with Kimura's formulas, $`P_{\text{fix}}\approx2s`$ and $`T_{\text{fix}}\approx(2/s)\ln(2Ns)`$;
- horizontal gene transfer;
- endogenous retroviruses (8% of our genome);
- CRISPR gene drives;
- the documented evolution of SARS-CoV-2.

The simulation confirmed the population-genetics formulas to within about 1–3%.

**Discourse $`\mathcal D`$.** Two discourses meet here:
- the historical narrative "Darwin versus Lamarck", which turns out to be more nuanced, since Darwin accepted some Lamarckism and modern biology found limited Lamarck-like mechanisms;
- the public discourse of the pandemic ("variants", "mutations"), which the dialogue connected to the formal theory of selective sweeps.

The question's word "animal" is itself a piece of discourse to be examined. Only by questioning it do the multiple answers (virus, gene-drive mosquito, human) appear.

**Learner $`\mathcal L`$.** The prompts moved:
- from history (Q1) to mechanism (Q2) to a quantitative model (Q3);
- then outward: other organisms' DNA (Q4), our own viral DNA (Q5), engineered DNA (Q6), real-time evolution (Q7);
- then back to the question's wording (Q8) and to simulation (Q9).

This is a well-designed path from concept to model to verification to reinterpretation.

**Dynamics.** The decisive move was Q8. Questioning whether a virus is an animal, and whether it is alive, turned a puzzle with a hidden "right answer" into a question with several defensible answers, each illuminating a different mechanism. The simulation in Q9 added verification: the AI's formulas were checked against an independent computation, which also exposed a small but real limitation of the diffusion formula at larger $`s`$.

**What's missing.**
- A simulation of a gene drive itself, to compare the doubling dynamics with ordinary selection.
- Clonal interference: in large populations, several beneficial mutations compete, as with the virus variants.
- The learner could also have asked how the 8% figure for ERVs is estimated, and how confident we are that a given sequence is viral. That would show how genomic "fossils" are identified.
