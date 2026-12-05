# Random and Deterministic Wiring

*Energy, Climate, and Life — Random and Deterministic Wiring*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What does it mean that the wiring of a nervous system is random or deterministic?

**ChatGPT:**

Suppose I hand you a wiring diagram of one worm and ask you to predict the next worm. You might correctly name the neurons, predict which major bundles their fibres enter, and still get the number of contacts between two particular neurons wrong. Which of those achievements counts as predicting the wiring?

Let's make three separate bets. Will neuron A exist? Will A make any chemical synapse onto B? How many such contacts will there be? The first question concerns the vertices of a graph, the second its edges and the third their weights. The answers can have very different degrees of reproducibility.

Strict determinism concerns what happens when the complete initial state and rules are fixed. In biology we usually observe something more limited, **stereotypy**, meaning how closely a feature recurs across comparable animals. A variable edge could reflect chance, an unobserved difference in development or even an error in tracing. Calling it random is a proposal about how to model our uncertainty.

## Prompt 2

**Zvi:** Which animals have a nervous system with a fixed number of neurons and fixed connections between them?

**ChatGPT:**

The closest familiar answer is the nematode *Caenorhabditis elegans*. In a typical adult hermaphrodite, researchers can identify 302 neurons and match individual cells across animals. If “fixed” means that every pair makes exactly the same number of synapses in every animal, I would leave the answer blank.

Other animals illustrate different kinds of regularity. The swimming larva of the sea squirt *Ciona* has a small, extensively reconstructed nervous system. In crustaceans, researchers can identify particular neurons in the circuit that controls rhythmic movements of the stomach. Different animals can produce similar rhythms with different combinations of cellular properties. In fruit flies, many recognizable cell types and pathways recur across individuals.

A beautifully detailed map of one specimen establishes what was present in that specimen. To establish invariance we need independent maps and a defensible way to say which cell in the second animal corresponds to a given cell in the first.

## Prompt 3

**Zvi:** What is *Caenorhabditis elegans*, and why did Sydney Brenner choose it as a model organism?

**ChatGPT:**

*C. elegans* is a transparent roundworm about a millimetre long as an adult. Sydney Brenner wanted to connect genetics to two ambitious questions. How does a single fertilized egg give rise to a multicellular animal? How does the resulting nervous system produce behaviour?

The worm brought those questions within reach of the same research programme. Its transparency made it possible to follow cells as the animal developed. Its small size made a reconstruction from serial electron micrographs conceivable. Short generations and the combination of self-fertile hermaphrodites and males made inheritance tractable.

Consider a worm that moves unusually. One could ask whether a particular neuron was born, whether its process reached the right place and whether an apparently ordinary circuit operated differently. Each answer narrows the explanation. Brenner's 1974 paper on the genetics of *C. elegans* helped establish a common experimental system in which different researchers could pursue those questions and compare observations about the same named cells.

## Prompt 4

**Zvi:** How many cells and neurons does an adult *C. elegans* have? Is the number the same in every worm?

**ChatGPT:**

The standard count for an adult hermaphrodite is **959 somatic nuclei, including 302 neurons**. The word “somatic” excludes the reproductive germ line. The word “nuclei” matters because several cells can fuse, leaving multiple nuclei in one continuous region of cytoplasm. Counting membrane-enclosed compartments and counting nuclei need not give the same answer.

The corresponding conventional adult male counts are 1,031 somatic nuclei and 385 neurons. So even before considering unusual development, a count requires the animal's sex and stage. A newly hatched larva still has neurons to acquire.

This high regularity of adult somatic counts is called *eutely*. It gives us a remarkable advantage. If the usual roster contains a particular neuron and an individual lacks it, we can ask exactly which developmental event went differently. A census alone would miss another possibility entirely. Two animals could have the same count while differing in which cells survived.

## Prompt 5

**Zvi:** What is an invariant cell lineage? How does the lineage of each cell determine where every neuron ends up?

**ChatGPT:**

A cell lineage is a family tree with cell divisions as branch points. An invariant lineage means that, across comparable individuals, the same sequence of divisions ordinarily gives rise to corresponding descendants with predictable fates. The classic work of Sulston and colleagues made it possible to describe a worm cell by its ancestry.

Imagine two daughters born on opposite sides of a division. They may inherit different regulatory molecules and receive different signals from their neighbours. Those differences influence which genes each daughter expresses. Repeating that process can give a particular descendant a highly reproducible identity.

I would qualify “determine where.” Ancestry is an excellent address in the family tree. Physical position also depends on movement, tissue growth and cues from surrounding cells. A neuron has at least two spatial questions to solve. Where will its cell body settle, and where will its long process go? The second can have a complicated answer even when the first is perfectly predictable.

## Prompt 6

**Zvi:** What is the role of programmed cell death in building the same nervous system in every worm?

**ChatGPT:**

The lineage records a surprisingly large number of branches that end. In the standard hermaphrodite somatic lineage, 1,090 cells are generated over development and 131 undergo programmed cell death. The familiar bookkeeping is $1090-131=959$.

Why should it matter *which* 131 disappear? Imagine two developmental histories in which a pair of sisters is born and one dies. If one sister would have become a sensory neuron and the other an interneuron, exchanging the survivor preserves the count while changing the circuit's possible inputs. Reproducibility depends on the identities of the missing cells as well as the survivors.

The genetic work of Ellis and Horvitz showed that the deaths themselves are regulated developmental events. In worms with disrupted death programmes, cells normally destined to disappear can survive. That observation distinguishes a cell that was never born from one that was born and then removed. A photograph of the normal adult would conceal this distinction.

## Prompt 7

**Zvi:** How do genes guide the axons of neurons to their targets?

**ChatGPT:**

A growing axon ends in a mobile structure called a growth cone. Receptors on it respond to molecules in the surrounding tissue. Those signals influence which protrusions persist and where the tip advances. Different neurons can read the same surroundings differently because they express different receptors.

In *C. elegans*, the guidance molecule UNC-6, a netrin, helps orient growth along the ventral–dorsal axis. Responses involving UNC-40 can guide growth toward a ventral source, while UNC-5 participates in guidance away from it. A shared spatial cue can thus help organize routes in opposite directions.

Reaching a neighbourhood still leaves the question of where to make a synapse. In the worm's egg-laying circuit, work by Shen and colleagues showed how nearby guidepost cells can help specify a region where a neuron forms synapses. The guidepost need not itself be the ultimate postsynaptic partner.

A computer scientist might describe this as distributed construction. Each tip acts on local information. The final graph depends on both the rules and the changing geometry in which the tips encounter one another.

## Prompt 8

**Zvi:** What is a connectome, and which connectomes have been mapped so far?

**ChatGPT:**

A connectome is a map of connections at a stated scale. In a synapse-level reconstruction we might record a directed chemical contact from A to B, its anatomical location and the number of similar contacts. Electrical junctions belong in a separate layer. A human brain map linking large regions by fibre bundles answers a different question.

Here are milestones from the studies cited in your chapter. The boundary of each map is as important as its size.

| Publication | What the researchers mapped |
|---|---|
| White and colleagues, 1986 | The pioneering *C. elegans* wiring reconstruction assembled from multiple specimens |
| Ryan and colleagues, 2016 | The central nervous system of a *Ciona* larva |
| Cook and colleagues, 2019 | Whole-animal maps for both sexes of *C. elegans* |
| Witvliet and colleagues, 2021 | Eight worm brain reconstructions spanning development |
| Winding and colleagues, 2023 | A larval fruit fly brain with 3,016 neurons |
| Dorkenwald and colleagues, 2024 | An adult female fruit fly brain with about 139,000 neurons |
| Shapson-Coe and colleagues, 2024 | A roughly cubic-millimetre sample of human temporal cortex |
| MICrONS collaboration, 2025 | Mouse visual cortical tissue combining circuit anatomy with activity measurements |

The distinction between brain and whole animal is especially easy to lose in a headline. The adult fly brain map leaves much of the nervous system outside its boundary. The human cortical sample is a tiny part of one brain. Neither provides a synapse-by-synapse atlas of an entire human nervous system.

## Prompt 9

**Zvi:** Are the connectomes of different worms really identical? What do comparisons of several individual worms show?

**ChatGPT:**

No. The strong point of the comparison by Witvliet and colleagues is that recognizable neurons and much of their physical arrangement persist while connectivity changes. Their eight reconstructions span different developmental stages. They provide snapshots from different animals, so we must separate changes associated with maturation from differences among individuals.

Many substantial connections recur. Weaker connections are more variable, and even a shared connection can have different contact counts. A one-contact edge is also unusually vulnerable to a missed annotation. I'd want to know whether a disagreement survives a second tracing before attributing it to development.

Here's a small mathematical trap. Suppose that in a hypothetical population 90 of 100 candidate edges are always absent and the remaining ten each appear independently with probability one half. Two animals agree on all 90 absences and on five of the other ten on average. We could announce **95% agreement** even though every edge that ever appears is unpredictable from one animal to the next.

That is why I would report overlap among observed edges, agreement in contact counts and the repeatability of the tracing itself. A single percentage can hide the biology.

## Prompt 10

**Zvi:** How does the genome encode the wiring of a brain? The genome of *C. elegans* has about 100 million base pairs. Is this enough information to encode all the connections of its nervous system? How much information would be needed for the human brain?

**ChatGPT:**

Let's give the genome the most literal job imaginable. It must tell a reader, for each ordered pair of distinct named neurons, whether a chemical connection exists. Assume the reader already knows the names and their order.

For the worm this takes $302\times301=90{,}902$ bits, about 11.4 kilobytes. A hundred million base pairs have a raw capacity of at most 200 million bits, since one of four bases specifies two bits and the complementary strand follows from the first. **The binary table fits easily.** That calculation establishes capacity. It gives us no evidence that the genome actually contains such a table or that the reader comes free.

For humans, use a round estimate of 86 billion neurons. A dense directed table would cost about $7.4\times10^{21}$ bits. We can do much better by exploiting sparsity. Suppose there are $10^{14}$ distinct directed edges and $M=N(N-1)$ possible slots. To distinguish all graphs with exactly $m$ edges, a fixed-length code needs at least

$$
\left\lceil\log_2 {M\choose m}\right\rceil
\approx m\left[\log_2(M/m)+\log_2 e\right]
\approx 2.76\times10^{15}\ \text{bits}.
$$

The approximation uses $m\ll M$. The example treats each edge as a distinct pair. Multiple synapses per pair would require different accounting. A haploid human genome of roughly 3.2 billion base pairs offers about $6.4\times10^9$ raw bits.

![On a logarithmic scale, the worm binary table fits inside its genome capacity. Even a sparse arbitrary human graph requires over five orders of magnitude more bits than the haploid genome.](figures/wiring-bits.svg)

*Each step of one unit along the axis multiplies the bit count by ten. The sparse estimate is for a hypothetical set of distinct pairs.*

Here is the crucial loophole. “Connect each cell to its nearest four neighbours” is a short instruction even for a billion cells, given their positions and a tie rule. The counting bound applies to arbitrary graphs. Development generates a restricted family using shared rules, spatial organization and experience. The size argument alone cannot prove that randomness is necessary.

## Prompt 11

**Zvi:** What are the advantages of random wiring for learning and for robustness? What are the advantages of deterministic wiring for small animals with short lives?

**ChatGPT:**

Imagine a hatchling that must withdraw from a harmful touch on its first encounter. A dependable route from sensory cells to the muscles has an immediate payoff. A short-lived animal has relatively few trials in which to discover such a route, and a single failure may end the experiment.

Now imagine a circuit asked to distinguish many combinations of odours. If different downstream cells sample different subsets of inputs, they can give a learner a varied collection of responses to combine. Some controlled randomness can generate this diversity economically. A reliable output still requires a way to assign meaning to the resulting patterns.

Robustness depends on the kind of damage we expect. Several independent routes can preserve a response when one fails. Random connections might supply alternate routes, or they might leave a single critical bottleneck. A deterministic design can deliberately duplicate that bottleneck. I would compare designs at equal wiring cost and measure how much performance falls after a specified disturbance.

A useful compromise is reliable wiring for actions that cannot wait, together with adjustable connections where local experience carries information the animal could not inherit.

## Prompt 12

**Zvi:** How can a worm with a fixed nervous system still learn?

**ChatGPT:**

Take a worm that reverses when its surroundings are tapped. After repeated harmless taps its response can diminish. This is a classic example of habituation. To interpret a weaker response, we must consider fatigue and sensory adaptation too. Recovery after a pause and the pattern of responses to other stimuli help distinguish those explanations.

Now draw just one edge from a sensory cell to a downstream cell. Give it strength $w$ and let the downstream response occur when $wx>b$. For input $x=1$ and threshold $b=0.5$, changing $w$ from 0.8 to 0.3 switches the response off. Both times the edge exists. This is an illustration of what a fixed graph permits, without claiming that one particular synapse explains the worm's behaviour.

The worm also adjusts its temperature preferences in relation to prior conditions. Synaptic efficacy, cellular excitability and chemical modulation offer ways for history to influence present responses. A binary adjacency matrix discards precisely those variables.

## Prompt 13

**Zvi:** If we know every connection, can we predict the behavior of the worm? What does the OpenWorm project try to do?

**ChatGPT:**

Knowing every road in a city would help you predict where a bus could go. To predict where it will be in ten minutes, you also need its present position, its destination and the traffic. A connectome gives us a comparable constraint on neural activity.

Even the tiny equation $\dot x=-x+wx+u$ illustrates the problem. With no input and positive initial activity, a self-connection of strength 0.5 gives exponential decay. A self-connection of strength 1.5 gives exponential growth in this linear approximation. The binary wiring is identical. Real neurons have limits and nonlinear responses, so the growing solution also tells us when the simplified model will cease to be credible.

OpenWorm aims to build an open computational model of *C. elegans* that connects neuronal dynamics, muscle forces, body mechanics and interaction with the environment. The last link closes the loop. A bend changes what the animal senses next.

I'd assess a model on a movement it was never fitted to, using a new sensory history. Predicting when a reversal begins and how body curvature travels would tell us more than producing one convincing animation.

## Prompt 14

**Zvi:** How are artificial neural networks initialized? Is random initialization similar to random wiring in the brain, and what can the designers of artificial networks learn from a brain whose wiring is fixed?

**ChatGPT:**

In a conventional dense layer the designer fixes which pairs can communicate. Initialization chooses the starting numerical weights. If two hidden units start with exactly the same incoming and outgoing parameters and receive identical updates, they can remain duplicates. Random differences help them learn different functions.

There is a second concern. Let each unit sum $n$ independent, centred inputs of variance $v$ with independent centred weights of variance $\sigma^2$. The sum has variance $n\sigma^2v$. This explains why initialization schemes care about the number of inputs. Glorot initialization balances incoming and outgoing widths, often using variance $2/(n_{\rm in}+n_{\rm out})$. He initialization for rectified units often uses $2/n_{\rm in}$ to compensate for the loss of second moment when negative values are set to zero.

Random wiring would instead sample which links exist. A sparse network can randomize both the mask and its weights. A convolutional network fixes a local pattern and reuses learned weights across positions.

The worm suggests a practical comparison. Give two networks equal parameter budgets, build known symmetries into one and let the other discover them. Measure first-trial performance, examples needed to learn and performance when the symmetry fails. That last test reveals the cost of an inherited assumption.

## Prompt 15

**Zvi:** Can we describe the wiring of a nervous system with random graph models, such as the Erdős–Rényi model?

**ChatGPT:**

Yes. I would begin with a directed Erdős–Rényi model as a deliberately simple comparison. Exclude self-loops and include each ordered pair independently with probability $p=m/[n(n-1)]$, where $m$ is the observed edge count. This matches the edge count in expectation. The out-degree of one cell then follows a binomial distribution with mean $(n-1)p$.

Here's a test with a concrete prediction. For 100 vertices and $p=0.1$, there are 4,950 unordered pairs. Each pair has probability $0.1^2$ of containing both arrows. We expect 49.5 reciprocal pairs. If we observe 150, the model has missed something. Have we discovered a biological preference for reciprocity?

Possibly. But nearby cells may have more opportunities to connect in both directions. If each pair has its own shared probability $p_{ij}$ for each direction, with conditional independence, the average reciprocal probability is

$$
\mathbb E[p_{ij}^2]=(\mathbb E[p_{ij}])^2+\mathrm{Var}(p_{ij}).
$$

Variation alone produces excess reciprocity relative to the uniform model. I'd next preserve in- and out-degrees, account for physical contact and cell types, and test whether reciprocity still exceeds the revised prediction. Comparing the same named pair across animals answers yet another question. It estimates how reproducibly development realizes that edge.

## Prompt 16

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would focus on the distance between your second and ninth questions. The second asks for an animal with fixed wiring. The ninth asks what happened when somebody checked more than one animal. The intervening answers made a convincing case for regular development. That made it especially important to examine the inference from regular development to identical graphs.

**Learner $\mathcal L$.** Your questions expose a progression from naming a familiar example to testing what the example actually establishes. Asking whether a fixed network can learn then separates the existence of an edge from what the edge does.

**Universe $\mathcal U$.** We first described one graph. We needed a family of aligned graphs to discuss variability, a developmental history to explain their construction and a dynamical state to predict behaviour. The counting argument introduced a further distinction between specifying an arbitrary graph and describing a rule that generates one.

**Discourse $\mathcal D$.** The word “same” kept returning. Each return gave us a more precise comparison. The same count, the same cells, the same contacts and the same response are four different claims. The 95% agreement example explains why even a numerical answer can leave the question unresolved.

For a final assessment I would give the reader two animals with identical binary maps and different learned responses. Ask which earlier conclusion must be abandoned. None about the binary maps. What fails is the assumption that the map is a complete state description. A reader who can identify that assumption has learned something a correct answer of “302” would never reveal.

[Dialogue index](README.md)
