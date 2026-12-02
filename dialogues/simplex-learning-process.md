# The Learning Process

*The Simplex Model of Learning — The Learning Process*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you describe the process of learning by heart using the simplex model of learning? In your answer, use the following definition:
the learning simplex at step $`i`$ is

```math
\Delta_i=(\mathcal{L}_i,\mathcal{U}_i,\mathcal{D}_i).
```

To obtain the next simplex, we apply a transformation

```math
F_i:\mathcal{S}\longrightarrow \mathcal{S},
\qquad i=1,\ldots,n,
```


**Claude:**

Here's a description of learning by heart in that framework. Let $`\mathcal{S}`$ be the space of learning simplices, so each step applies a transformation $`F_i:\mathcal{S}\to\mathcal{S}`$ with $`\Delta_{i+1}=F_i(\Delta_i)`$.

**What learning by heart is.** Repeated exposure to a fixed narrative (a poem, a multiplication table, a list of formulas) until the learner can reproduce it without the source.

**The steps**
1. **Exposure.** The discourse $`\mathcal{D}_i`$ contains the text $`\gamma`$. The learner reads or hears it: $`F_i`$ acts mainly on the edge $`(\mathcal{L},\mathcal{D})`$, transferring a partial copy of $`\gamma`$ into $`\mathcal{L}`$. So $`\mathcal{L}_{i+1}`$ contains a fragment of $`\gamma`$.
2. **Repetition.** Each further application of $`F`$ strengthens and extends the copy. The universe plays almost no role: $`\mathcal{U}_{i+1}\approx\mathcal{U}_i`$, and the learner's reconstruction $`\widehat{\mathcal{U}}_L`$ needn't change at all.
3. **Retrieval practice.** The learner reproduces the text without the source and checks it against $`\mathcal{D}`$. Errors cause correction. Here $`F_i`$ uses the edge in both directions: learner → discourse (recitation) and discourse → learner (correction).
4. **Consolidation.** Over spaced repetitions and sleep, the copy becomes stable. In the model, the learner's state converges to a fixed point:
   ```math
   F(\Delta^*)\approx\Delta^*,
   ```
   where $`\mathcal{L}^*`$ contains $`\gamma`$ verbatim.

**Characteristic features in this model**
- Learning by heart lives almost entirely on the edge $`(\mathcal{L},\mathcal{D})`$. It doesn't require the edge $`(\mathcal{L},\mathcal{U})`$: you can memorize a poem in a language you don't understand.
- The sequence $`F_1,F_2,\dots`$ is nearly the same transformation repeated, $`F_i\approx F`$, and progress is measured by the fidelity of the copy.
- The learner's interpretation $`I`$ may remain trivial: the narrative is stored without being mapped into $`\widehat{\mathcal{U}}_L`$.

**Its value.** It provides material for later interpretation: a memorized poem can be understood years later, and memorized definitions are available for reasoning. Contrast it with reconstruction, where $`F_i`$ changes the learner's model of the universe and varies from step to step as the learner tests and revises.

![A grey triangle with coloured circles L, U and D at its corners, their components written beside them, and the transformation rule in the middle.](fig/simplex-learning-process-p01-1.svg)

*Figure 1. The learning simplex of the book: a learner L = (Sen$`_L`$, Nar$`_L`$, Π$`_L`$), a universe U = (X, Σ, 𝒦) and a discourse D = (Π$`_L`$, γ$`_C`$, I). A learning process is a sequence of non-trivial transformations Δᵢ₊₁ = Fᵢ(Δᵢ), each changing at least one of the three components.*


## Prompt 2

**Zvi:** How would you use the simplex model of learning to describe the process of forgetting? Is forgetting part of the learning process?

**Claude:**

Forgetting can be described as a transformation $`G:\mathcal{S}\to\mathcal{S}`$ that acts mainly on the learner: $`\mathcal{L}_{i+1}=G(\mathcal{L}_i)`$ loses some content, while $`\mathcal{U}`$ and $`\mathcal{D}`$ are unchanged. A few kinds:

1. **Decay.** Without use, the learner's copy of a narrative or a structure weakens over time: Ebbinghaus's forgetting curve, with rapid early loss and slower later loss. In the model: $`G`$ acts at each time step, and the learning transformations $`F`$ must be reapplied to maintain content.
2. **Interference.** New learning displaces old: $`F_{\text{new}}`$ overwrites parts of $`\mathcal{L}`$. In neural networks this is "catastrophic forgetting"; in humans it's milder but real.
3. **Abstraction.** Details are forgotten while structure is kept: the learner forgets the specific examples but retains the concept. In the model, this is a map from a detailed reconstruction to a coarser one, a quotient that identifies examples which were distinct.
4. **Retrieval failure.** The content is stored but not accessible at the moment: the edge from $`\mathcal{L}`$ to its own memory fails, temporarily.

**Is forgetting part of learning?** Yes, in three senses:
- **Functionally:** abstraction requires forgetting details. Without it, the learner would store examples but not concepts.
- **Mechanistically:** spaced repetition works partly because of forgetting. Retrieving a partly forgotten item strengthens it more than retrieving an easy one (Bjork's desirable difficulties).
- **Developmentally:** replacing a naive model with a better one requires weakening the naive one, a form of forgetting.

So a full learning process alternates learning transformations $`F_i`$ and forgetting transformations $`G_i`$:
```math
\Delta_{i+1}=G_i\circ F_i(\Delta_i).
```
The art of learning is arranging them so that what's forgotten is noise and detail, and what remains is structure.

![Grid of steps (columns) by components L, U, D (rows), with filled circles where the component changes.](fig/simplex-learning-process-p02-2.svg)

*Figure 2. An illustrative learning process as a sequence of transformations Fᵢ. Learning by heart and forgetting change only the learner; an experiment also changes the universe; during an exam the learner's knowledge stays the same, but the universe and the discourse change, as the chapter notes.*


## Prompt 3

**Zvi:** In the AI era, learning by heart is less popular than it used to be since all knowledge is accessible immediately. Therefore, the ability of learners to forget is much smaller than it used to be. How does it influence the learning process?

**Claude:**

That's a thoughtful observation, and I think it inverts a common worry in a productive way. The usual worry is that people *remember* less because they can look things up. Your point is that they also *forget* less, in the useful sense, because they never stored things in the first place.

**The mechanism**
- When knowledge must be memorized, the learner stores many details and then, over time, forgets most of them. What survives is usually the structure: the concepts that were used repeatedly. Forgetting acts as a filter that extracts structure from detail.
- When knowledge is always available externally, the details are never stored. With no storage, there's nothing to forget and so nothing to filter. The learner may then lack both the details and the structure that forgetting would have distilled.

**Evidence that points this way.** Studies of the "Google effect" (Sparrow, Liu and Wegner, 2011) found that people who expect information to remain available are less likely to remember the information itself, and more likely to remember where to find it. Memory adapts to the availability of external storage. More recent studies of LLM-assisted work suggest weaker recall of one's own produced content, consistent with the same pattern.

**Consequences for learning**
1. **Less consolidation.** The cycle of storing, partly forgetting and retrieving (which strengthens memory) doesn't happen.
2. **Weaker abstraction.** Abstraction forms by comparing many stored examples and forgetting their differences. Without stored examples, the learner relies on abstractions supplied by others, such as the LLM's summary, which they haven't constructed.
3. **Fragility.** Knowledge that lives only in the external store is unavailable when the store is, and, more importantly, can't be used to judge the store's output.
4. **But also benefits.** Freed from memorizing details, learners can spend more effort on structure, connections and exploration, if they choose to.

**What to do.** Keep a deliberate core of memorized knowledge (definitions, key results, fundamental examples) because it's the raw material for structure and judgment, and use spaced retrieval to maintain it. Use the external store for the long tail of details. The goal is to restore the productive cycle of learning and forgetting for the core, while relying on tools for the periphery.


## Prompt 4

**Zvi:** Can you explain how machine learning fits the learning process as defined above?

**Claude:**

Machine learning fits the framework closely, which is part of why the model works for both humans and machines. Here's the mapping.

**The vertices**
- **Learner $`\mathcal{L}`$:** the model: architecture plus parameters $`\theta`$. Its state is $`\theta_i`$ at training step $`i`$.
- **Universe $`\mathcal{U}`$:** the data-generating process: the true distribution $`P`$ from which examples come, or the environment in reinforcement learning.
- **Discourse $`\mathcal{D}`$:** the training data as a recorded corpus, labels, and also the accumulated knowledge encoded in architecture choices, loss functions and prior models. For an LLM, the discourse is literally the text it's trained on.

**The transformations.** A step of gradient descent is a transformation $`F_i`$:
```math
\theta_{i+1}=\theta_i-\eta\,\nabla_\theta\,\mathcal{L}oss(\theta_i;\ \text{batch}_i),
```
which changes the learner using information from the discourse (the batch). In reinforcement learning, $`F_i`$ also uses the edge $`(\mathcal{L},\mathcal{U})`$: the agent acts, the environment responds with rewards and new states.

**Learning by heart and reconstruction**
- *Memorization* corresponds to overfitting: the model reproduces training examples without capturing the structure of $`P`$. Its training loss is low, its test loss high.
- *Reconstruction* corresponds to generalization: the model captures the structure, so it predicts well on new samples from $`P`$.

**Forgetting**
- *Regularization* (weight decay, dropout) acts like controlled forgetting, which encourages generalization.
- *Catastrophic forgetting:* training on a new task can overwrite old ones, an unwanted $`G`$. Methods like elastic weight consolidation (Kirkpatrick and colleagues, 2017) protect important parameters, a bit like protecting core memorized knowledge.

**Edges**
- Supervised learning on a dataset lives on $`(\mathcal{L},\mathcal{D})`$.
- Reinforcement learning and active learning use $`(\mathcal{L},\mathcal{U})`$: the learner chooses actions or queries and the environment answers.
- Evaluation on fresh data from the world is a check of the reconstruction against $`\mathcal{U}`$.

**Where machine learning differs from human learning** in this model: the transformations $`F_i`$ are fixed by the training algorithm, not chosen by the learner; the learner has no drive of its own beyond the loss; and in standard training the learner doesn't decide which experiments to perform. Active learning and curiosity-driven reinforcement learning are attempts to give machines some of those human features.
