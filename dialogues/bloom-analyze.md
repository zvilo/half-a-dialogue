# Analyze

*Bloom's Taxonomy — Translating the Taxonomy into Our Learning Model*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Analyzing can be separated into two kinds:

-  Comparing the sensing  $`\mathit{Sen}_{L}`$ with the narrative $`\mathit{Nar}_{L}`$.

-  Comparing two narratives $`\mathit{Nar}_{L},\mathit{Nar}'_{L}`$.

**Claude:**

That's a clean division, and it corresponds to two classic activities: testing a story against evidence, and comparing stories with each other.

**1. Comparing $`\mathit{Sen}_L`$ with $`\mathit{Nar}_L`$: narrative versus evidence.** The learner checks whether their narrative is consistent with what they sense. This is what a scientist does when comparing a theory's predictions with data, what a detective does with a suspect's account and the physical evidence, and what a historian does with a chronicle and archaeological findings. Analysis here means locating where the narrative and the signals agree and where they don't.

**2. Comparing $`\mathit{Nar}_L`$ with $`\mathit{Nar}'_L`$: narrative versus narrative.** The learner compares two accounts: two theories, two proofs, two historical interpretations, or their own narrative and someone else's (including an LLM's). Analysis here means finding shared structure, points of conflict and differences in assumptions.

**What each requires**
- The first requires a *translation* between modalities: from distributed sensory signals to the sequential language of the narrative. Errors often arise in this translation itself.
- The second requires a *common frame* in which both narratives can be placed, so that their elements can be aligned.

**Bloom's own description** of analysis (breaking material into parts and determining how the parts relate to one another and to an overall structure) fits both, but your division adds something Bloom doesn't emphasize: the difference between checking against *reality* and checking against *another account*. That's an epistemologically important difference: the first can falsify, the second can only expose inconsistency or alternatives.

![A six-level pyramid with the level "analyze" highlighted in orange and a note beside it.](fig/bloom-analyze-p01-1.svg)

*Figure 1. Bloom's revised taxonomy (remember, understand, apply, analyze, evaluate, create), with the level discussed in this dialogue highlighted and the reading of it proposed in the user's prompts.*


## Prompt 2

**Zvi:** When we compare the sensing  $`\mathit{Sen}_{L}`$ with the narrative $`\mathit{Nar}_{L}`$, the major problem is to reconstruct the order of events since sensing is a distributed phenomenon, while narrative is sequential.

**Claude:**

Yes. Sensing is parallel and distributed: many sensors produce signals at different rates, with different delays, and there's no single clock. Narrative is sequential: one sentence after another. To compare them, the learner must impose an order on what was sensed, and that's where errors and ambiguities enter.

**Why order is hard to reconstruct**
1. **Different latencies.** Signals from different senses (and different sensors) arrive with different delays. Thunder and lightning are the classic example: the order of arrival isn't the order of events. Correcting it requires a model (sound travels slower than light).
2. **Simultaneity is relative to resolution.** Two events closer in time than the sensor's resolution can't be ordered. The brain's binding window of tens of milliseconds treats them as simultaneous.
3. **Partial orders.** Many events are causally independent and have no natural order. Lamport's insight in distributed systems is relevant: in a system without a global clock, events form only a *partial order* defined by causality, and any linear order consistent with it is an arbitrary choice. A narrative, being sequential, forces a total order onto what is really a partial order.
4. **Memory reconstruction.** Order in memory is reconstructed, not recorded, and is vulnerable to errors: people misremember the order of events, especially under stress.

**Consequences**
- Two narratives that order independent events differently can both be consistent with the same sensing, since they're different linearizations of the same partial order.
- A narrative can also impose false causal links just by ordering: "after this, therefore because of this".
- The learner should ask, when building a narrative from evidence: which orderings are forced by causality or timing, and which are my choice?

In mathematical terms: sensing gives a partially ordered set of events, a narrative is a linear extension of it, and analyzing means checking that the narrative's order is a valid linear extension, and noticing where it adds order that the evidence doesn't support.


## Prompt 3

**Zvi:** When comparing two narratives $`\mathit{Nar}_{L},\mathit{Nar}'_{L}`$, the main issue is finding the common thread between the narratives, the conflict between them, and judging which narrative is simpler and more aesthetic.

**Claude:**

Yes, those three tasks capture comparative analysis well: alignment, conflict and selection.

**1. Finding the common thread.** Identify what both narratives agree on: shared events, shared causal links, shared structure. Formally, this is like finding a common sub-structure, or a maximal correspondence between the two. Historians call it corroboration: when two independent sources agree, the agreement is evidence.

**2. Finding the conflict.** Locate where they disagree, and classify the disagreement:
- *factual:* different events ("A met B" versus "A never met B");
- *ordering:* the same events in different order;
- *causal:* the same events with different explanations;
- *interpretive:* the same facts with different meanings.
Conflicts are the most informative points, because they show where further evidence would decide between the narratives.

**3. Judging simplicity and aesthetics.** When both narratives fit the evidence, choose by simplicity and elegance:
- *Ockham's razor:* prefer the narrative with fewer assumptions.
- *Minimum description length:* prefer the one that compresses the evidence better.
- *Explanatory scope:* prefer the one that explains more with the same resources.
- *Coherence:* prefer the one whose parts fit together without ad hoc additions.

**A caution.** Simplicity is a guide, not a guarantee. The simpler narrative is more often right, but not always, and judgments of "aesthetic" can reflect the reader's training. The history of science has cases where the less elegant theory won because the evidence demanded it: Kepler abandoned the beautiful circles for ellipses because Tycho Brahe's data required it.

**With LLMs.** A practical exercise: ask two different models, or the same model twice, for a narrative of the same event or derivation, then do these three steps. The conflicts often reveal hallucinations, and the common thread is usually more reliable than either narrative alone.


## Prompt 4

**Zvi:** What is the analog of the analyzing stage of Bloom's taxonomy in the philosophy of machine learning?

**Claude:**

The closest analogue is **model evaluation and comparison**, together with **error analysis** and **interpretability**. These are the activities in machine learning where one breaks down a model's behavior and relates it to data and to other models.

**Comparing model and data (your first kind of analysis)**
- *Validation and test evaluation:* comparing the model's predictions with held-out observations.
- *Error analysis:* examining *where* the model fails: which classes, which inputs, which subgroups. This is analysis in Bloom's sense: decomposing performance into parts.
- *Residual analysis* in regression: checking whether the errors have structure, which would mean the model misses something.
- *Calibration:* checking whether predicted probabilities match observed frequencies.

**Comparing models (your second kind)**
- *Model selection:* comparing models on the same data with criteria such as cross-validated error, AIC, BIC or minimum description length. These criteria balance fit against complexity, exactly the trade-off between explanatory power and simplicity we discussed.
- *Ablation studies:* removing components of a model to see which parts matter, which is analysis by decomposition.
- *Bias–variance decomposition:* splitting error into parts with different causes.

**Analyzing the model itself**
- *Interpretability and explainability:* feature attributions, probing internal representations, mechanistic interpretability (identifying circuits inside neural networks that implement specific functions). This is analysis of the learner's internal structure, which has no direct analogue in Bloom, where the learner analyzes material, not themselves.

**Philosophically,** the analysis stage corresponds to the gap between fitting and understanding a model: a model that fits well but hasn't been analyzed is like a student who can recite but can't explain where their answers come from.
