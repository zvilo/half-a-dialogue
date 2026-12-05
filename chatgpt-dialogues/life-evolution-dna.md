# Evolution and DNA

*Energy, Climate, and Life — Evolution and DNA*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What did Darwin mean by natural selection, and how does his view differ from Lamarck's?

**ChatGPT:**

Imagine a drought on an island where birds eat seeds. The softer seeds disappear first. Some birds already have deeper beaks and can crack the hard seeds that remain. If they leave more offspring, and if offspring tend to inherit their parents' beak depth, the distribution of beak depths can shift in a generation. **No individual bird has to grow a deeper beak during the drought.**

Darwin called this differential preservation of favourable heritable variation natural selection. Survival matters here because it can affect reproduction. A bird that survives longest but leaves no offspring contributes no genes directly to the next generation.

In a characteristically Lamarckian account, repeated use would strengthen an organ during an individual's lifetime and descendants would inherit some of that acquired change. The two explanations direct our attention to different evidence. Did the successful birds differ before the drought? How closely did offspring resemble their parents when raised under comparable conditions?

This contrast simplifies the history. Darwin himself allowed a role for use and disuse. His decisive contribution was showing how selection among existing differences could produce adaptation even without inheritance of acquired improvements.

## Prompt 2

**Zvi:** What is a mutation, and how does a new mutation spread through a population?

**ChatGPT:**

A mutation is a change in genetic sequence. It can affect one letter, remove or duplicate a segment, or rearrange a chromosome. Once a new version of a genetic region exists, we call that version an *allele*. The mutation is the event. The allele is what we can count afterwards.

Suppose a change occurs in one skin cell of a bird. It might become common among descendants of that cell and never reach a single chick. A change transmitted through an egg or sperm has a different future. Even then, a chick carrying it may leave no descendants.

Three things can now change our count. Natural selection favours variants associated with greater reproductive success in that environment. Genetic drift changes the count through chance differences in who reproduces and which copies are transmitted. Migration can bring the allele into a second population without a second mutation.

That last possibility matters for your riddle. Imagine finding the same unusual spelling in a thousand copies of a book. One typographical error followed by a thousand printings could explain the observation. Counting the copies tells us very little about how many times the error occurred.

## Prompt 3

**Zvi:** How long does it take for a beneficial mutation to spread through a population? Can you model this process with the Wright–Fisher model?

**ChatGPT:**

Let's distinguish **reaching half the population**, **reaching every copy** and **being lost before either happens**. A beneficial allele can suffer the third fate. Any average time to success should say which histories it includes.

Take a Wright–Fisher population with $N$ gene copies, discrete generations, and no further mutation or migration. In this simple haploid example each copy of the new type has relative reproductive weight $1+s$, compared with 1 for the old type. If $k$ copies are new, their combined weight is $k(1+s)$. The probability that a sampled descendant is new is therefore

$$
q_k=\frac{k(1+s)}{N+sk},\qquad
K_{t+1}\mid K_t=k\sim\mathrm{Binomial}(N,q_k).
$$

The expected count is $Nq_k$. Start with one copy among 1,000 and give it a 5% advantage. The expected next count is about 1.05, yet the probability of immediate loss is $(1-q_1)^{1000}\simeq0.350$. An increasing expectation can coexist with a substantial chance of extinction.

For a time estimate, replace each random draw by its expected frequency. In this deterministic approximation, the odds $p/(1-p)$ multiply by $1+s$ each generation. Starting at 1%, reaching 50% requires the odds to grow by a factor of 99. Thus

$$
t=\frac{\ln 99}{\ln 1.05}\simeq94.18.
$$

The first whole generation above half is 95. This is a benchmark for a population starting with ten copies out of a thousand. The stochastic process can cross earlier, later or never. We'll see how to count those outcomes separately.

## Prompt 4

**Zvi:** Can the DNA of one organism change the DNA of another organism? Can you explain horizontal gene transfer?

**ChatGPT:**

Yes. Genetic material can cross between lineages outside ordinary parent-to-offspring inheritance. Biologists call that **horizontal gene transfer**. Once acquired, the new material can pass from parent to offspring in the usual vertical direction. One horizontal event can therefore leave a large family tree behind it.

The classic bacterial examples distinguish three routes. Transformation involves uptake of DNA from the surroundings. In transduction a virus carries genetic material between cells. Conjugation involves transfer through direct contact between cells. In each case, transient arrival and lasting inheritance are different outcomes.

There is a lovely example in the produce aisle. The cultivated sweet potato contains inherited DNA derived from *Agrobacterium*, as Kyndt and colleagues reported in 2015. The plant's ancestry and the ancestry of those particular stretches of DNA tell different stories.

For a historian, this resembles a manuscript copied from one parent text with a paragraph borrowed from a different tradition. A single branching tree may faithfully describe much of the book and still misrepresent the history of that paragraph.

## Prompt 5

**Zvi:** What fraction of the human genome comes from ancient viruses, and how did viral DNA become part of our genome?

**ChatGPT:**

Roughly **8% of the human reference genome** is commonly classified as human endogenous retroviral sequences and their remnants. Think of this as a fraction of DNA letters. It would be a mistake to infer that eight in every hundred human genes are working viruses.

A retrovirus makes a DNA copy of its RNA and can integrate that DNA into a host chromosome. For the insertion to enter a human family history, it must reach a lineage that contributes to offspring. A child inheriting that chromosome can then pass the insertion on like another inherited variant. Over many generations, deletions and substitutions often leave only fragments.

How do we know an insertion is ancient? If humans and another primate carry the same insertion at corresponding positions, with matching DNA on both sides, inheritance from a common ancestor is a strong explanation. The surrounding sequence gives the fragment a historical address.

Occasionally a host retains a useful function. The human syncytin-1 protein descends from a retroviral envelope protein. Its ability to help membranes fuse now contributes to forming a layer of the placenta. The ancestral origin of a sequence and its present job are separate questions.

## Prompt 6

**Zvi:** What is a gene drive, and how could it change an entire population of mosquitoes?

**ChatGPT:**

A gene drive is a genetic system that biases inheritance in its own favour. Imagine a mosquito with two versions of a chromosome region. Under ordinary Mendelian segregation, a randomly chosen offspring receives either version from that parent with probability close to one half. A drive can give one version more than half the transmissions.

That changes the reasoning in our earlier example. There we gave some individuals more descendants. Here two parents could leave equal numbers of offspring while one genetic variant is disproportionately represented among them. Repeated over generations, that bias could change the genetic composition of a mosquito population. Depending on the associated trait, it could also affect population size.

“Entire” deserves caution. Inheritance bias competes with reproductive costs, genetic variation and the separation of populations. An island population and a distant mainland population need not share the same outcome. A change that crosses political borders also raises a question genetics alone cannot settle. Who has the authority to accept consequences for neighbouring communities and ecosystems?

The distinction for your riddle is that the descendants inherit the change. Adult mosquitoes already alive do not all acquire new DNA when the frequency starts to rise.

## Prompt 7

**Zvi:** What did the variants of the virus that caused the COVID-19 pandemic teach us about evolution in real time?

**ChatGPT:**

SARS-CoV-2 gave us an unusually detailed record of how the branches of an evolutionary tree change in abundance. Its genome is RNA. By comparing dated samples, researchers could identify related lineages and watch Alpha, Delta and later Omicron lineages rise in different places.

Imagine that a lineage rises from 10% to 50% of sampled infections in four weeks. Its odds relative to all other lineages have gone from $1/9$ to 1, a ninefold increase. Yet the total number of infections might have fallen from 10,000 to 1,000. In that example the lineage itself went from 1,000 infections to 500. **A rising share can accompany a falling count.**

That is why a frequency plot alone cannot identify the cause of a lineage's rise. Chance introductions, uneven sampling, prior immunity and differences in transmission can all affect it. Repeated growth across independent regions is more informative than one local cluster.

The pandemic also illustrated how the environment changes during evolution. The immune histories of people encountering later variants differed from those at the beginning. And evolutionary success did not impose a simple rule that each successive variant must cause milder disease.

## Prompt 8

**Zvi:** The riddle asks about an animal. Is a virus an animal? Is it alive?

**ChatGPT:**

A virus is **not an animal**. Animals are multicellular organisms in the eukaryotic lineage Animalia. Even a giant virus falls outside that classification. Whether viruses count as alive depends on what we require of life.

A free virus particle has no independent metabolism or ribosomes. It cannot make another particle on its own. Viral lineages nevertheless exhibit heredity, variation and Darwinian evolution. Looking at the particle emphasizes dependence. Looking at the infected cell as a stage in the viral life cycle brings active production into view. Neither perspective changes the classification of animals.

So let me answer the riddle literally. If you want an animal whose descendants can carry a genetic change throughout a population, an ordinary animal with a heritable mutation will do. A mosquito with biased inheritance illustrates an especially striking route. If you want one species to leave DNA in another species' descendants, ancient retroviruses provide an example once we broaden the word “animal.”

There is even a third reading. One species can change which variants thrive in another through predation or competition, without donating any DNA. The verb “change” is doing as much work in the riddle as the noun “animal.”

## Prompt 9

**Zvi:** Write a Python program that simulates the spread of a mutation in a population.

**ChatGPT:**

Here is a simulation of the abstract population in question 3. Each run begins with ten marked copies among a thousand. We record the first crossing of 50% and keep following the population. This lets us ask whether crossing halfway and eventually becoming the only type are really the same event.

~~~python
import numpy as np
import matplotlib.pyplot as plt

def simulate(s, seed=107, N=1000, runs=2000, steps=300):
    rng = np.random.default_rng(seed)
    k = np.full(runs, 10, dtype=int)
    first = np.full(runs, -1, dtype=int)
    history = [k[:6].copy()]
    for t in range(1, steps + 1):
        q = k * (1 + s) / (N + s*k)
        k = rng.binomial(N, np.clip(q, 0, 1))
        first[(first < 0) & (2*k >= N)] = t
        history.append(k[:6].copy())
    hit = first[first >= 0]
    print("Reached half:", len(hit),
          "Median crossing:", np.median(hit) if len(hit) else None)
    print("Lost, fixed, still mixed:",
          sum(k == 0), sum(k == N), sum((k > 0) & (k < N)))
    return np.array(history)/N

plt.rcParams.update({"svg.fonttype": "none", "font.size": 11})
fig, axes = plt.subplots(2, 1, figsize=(8, 5.6), sharex=True,
                         layout="constrained")
for ax, s in zip(axes, [0.0, 0.05]):
    paths = simulate(s)
    t = np.arange(len(paths))
    ax.plot(t, paths, lw=1.7)
    ax.plot(t, 1/(1 + 99/(1+s)**t), "k--", lw=2,
            label="Deterministic prediction")
    ax.set(ylim=(-0.04, 1.05), ylabel="Marked fraction",
           title=f"Relative advantage {s:.0%}")
    ax.legend(loc="upper left", frameon=False)
axes[-1].set_xlabel("Generation")
fig.savefig("inheritance-paths.svg")
plt.show()
~~~

![Six random histories per panel start at one percent. The dashed line tracks the deterministic prediction under neutrality and a five percent advantage.](figures/inheritance-paths.svg)

*The first six runs appear in each panel. The printed counts use all 2,000 runs. Curves that reach zero can lie on top of one another.*

In this run, 4 of 2,000 neutral populations reached halfway and none reached fixation by generation 300. With a 5% advantage, 1,236 reached halfway, with a median crossing at generation 90. At the deadline 1,217 had fixed, 764 had lost the variant and 19 were still mixed. The crossing count records history. The last three counts describe the final snapshot.

The median excludes every path that has yet to cross halfway by generation 300. Extending the deadline can therefore change the reported median. To explore the original single-copy problem, change the initial count from ten to one and the initial odds denominator in the dashed curve from 99 to 999. The first-generation loss frequency should approach 35% in the selected case over many trials.

## Prompt 10

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would follow the word **spread** through the dialogue. At first it means that descendants inherit a variant. Later it can mean that DNA crosses a lineage boundary, that inheritance is biased, or that a larger share of sampled infections belongs to a lineage. A final answer of “mosquito” would conceal almost all of that work.

**Learner $\mathcal L$.** Your eighth question returns to a word in the original riddle and challenges an attractive answer. Someone can understand viral evolution perfectly well and still fail to check whether a virus is an animal. The return to the question is evidence of a check on the reasoning process.

**Universe $\mathcal U$.** In our first population model, a count $k$ and a reproductive weight determine the next sampling distribution. Horizontal transfer requires us to represent possible sources outside the parent lineage. Biased transmission requires us to distinguish the number of offspring from the fraction inheriting a particular copy. The variables we need depend on the claim we want to explain.

**Discourse $\mathcal D$.** The riddle invites a name. The equation asks for a probability. The simulated histories make a failed prediction visible when a favoured variant vanishes. Each form exposes a question the previous one left hidden.

For assessment I would give a student two identical frequency curves. In one history carriers leave more offspring. In the other, carriers have ordinary family sizes but transmit a variant unusually often. What evidence would separate them? Counting offspring per parent and recording inheritance within families address different mechanisms. A student who asks for both has learned something a correct guess at the riddle could never show.

[Dialogue index](README.md)
