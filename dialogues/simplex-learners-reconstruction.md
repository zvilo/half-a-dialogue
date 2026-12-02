# The Learner's Reconstruction

*The Simplex Model of Learning — The Universe*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can two non-isomorphic reconstructions make the same predictions for all observations currently available to the learner?

**Claude:**

Yes. This is the phenomenon of underdetermination, and it's both common and important.

**Formally.** Let $`\mathcal{O}`$ be the set of observations available to the learner, and let two reconstructions $`M_1`$ and $`M_2`$ each give predictions $`\mathrm{pred}_i:\mathcal{O}\to\text{outcomes}`$. If $`\mathrm{pred}_1=\mathrm{pred}_2`$ on all of $`\mathcal{O}`$ but $`M_1\not\cong M_2`$, the observations can't distinguish them.

**Examples**
1. **Ptolemy and Copernicus** (before telescopic observations of the phases of Venus): both fitted the available positions of planets.
2. **Euclidean and non-Euclidean geometry at human scales:** on small regions of a sphere of large radius, the predictions of spherical geometry and plane geometry differ by less than any measurement error.
3. **Newton and Einstein at low speeds:** identical predictions within measurement precision for everyday phenomena.
4. **Black-box functions:** two algorithms that agree on all tested inputs but differ on an untested one. Any finite test set leaves this possibility open.
5. **$`\mathbb{Z}/4`$ versus the Klein group,** if the only observation is the number of elements.

**What decides between them**
- *New observations* where they differ: the phases of Venus, Mercury's perihelion, a new test input.
- *Simplicity and economy:* prefer the reconstruction with fewer arbitrary parameters (Ockham's razor, minimum description length).
- *Fruitfulness:* prefer the one that unifies more phenomena or suggests new experiments (Lakatos's progressive research programmes).

**Why it matters for learning.** A student whose reconstruction matches all the exercises may still hold a wrong structure. The best test questions are designed to separate plausible wrong reconstructions from the correct one, which is what teachers do intuitively when they choose "tricky" problems.

![Diagram: the universe leads to two different reconstructions, both mapping to the same box of observations.](fig/simplex-learners-reconstruction-p01-1.svg)

*Figure 1. Two non-isomorphic reconstructions of the universe can make identical predictions for every available observation (underdetermination). Distinguishing them needs new experiments, simplicity or the discourse, which is why understanding structure differs from memorising outputs.*


## Prompt 2

**Zvi:** How can we distinguish memorization from reconstruction of structure?

**Claude:**

The difference shows up when you move away from the material that was memorized. Some tests:

1. **Novel instances.** Ask a question that the structure answers but that the memorized list doesn't contain. A student who memorized derivatives of standard functions fails on $`x^x`$; one who reconstructed the structure (the chain rule plus $`x^x=e^{x\ln x}`$) succeeds.
2. **Perturbations.** Change a hypothesis slightly: "What if the series starts at $`n=0`$ instead of $`n=1`$?" Memorized answers don't adapt; reconstructed structure does.
3. **Explanation of why.** Ask why a fact holds, or how it follows from others. Memorization gives *that*, structure gives *why*.
4. **Error detection.** Present a wrong statement that looks familiar. A student with structure can check it against other facts and find the inconsistency.
5. **Multiple representations.** Ask for the same idea as a formula, a picture, an example and code. Memorization is usually tied to one representation.
6. **Reconstruction after forgetting.** Ask the student to rederive a formula they've forgotten. Structure allows regeneration; memorization doesn't.
7. **Transfer to another domain.** Can the student recognize the same structure elsewhere, for example exponential growth in biology and in finance?
8. **Compression.** Ask for the shortest description that generates the facts. Structure is short; a memorized list is long.

**A useful asymmetry:** memorization gives fast and confident answers on familiar questions and silence or nonsense on unfamiliar ones. Structural knowledge gives slower answers on familiar questions, sometimes, but degrades gracefully on unfamiliar ones.

**An analogy from machine learning:** memorization is overfitting: perfect on the training set, poor on the test set. Reconstruction is generalization. The tests above are the human analogue of a held-out test set.

Memorization isn't the enemy, though. Memorized facts are the raw material for structure, and some memorized knowledge (multiplication tables, key definitions) makes structural reasoning faster. The problem arises when memorization *replaces* reconstruction.


## Prompt 3

**Zvi:** What is the purpose of forgetting during the learning process?

**Claude:**

Forgetting is not only a failure of memory; it has useful functions in learning.

1. **Abstraction.** To see a general pattern, you need to forget the particular details of examples. A child who learns the concept "dog" must forget the specific features of the individual dogs encountered. In the simplicial model, this is like applying face maps that discard information, or passing to equivalence classes.
2. **Reducing interference.** Old, outdated knowledge competes with new knowledge. Forgetting the old phone number helps you remember the new one. A student who replaces a naive model ("heavier objects fall faster") must weaken the old one.
3. **Strengthening through retrieval.** Bjork and Bjork's "new theory of disuse" distinguishes storage strength from retrieval strength. When retrieval strength drops (partial forgetting), the effort of retrieving the item later increases its storage strength more than if it had been easy. That's why spaced practice works: forgetting a bit between sessions makes the next retrieval more effective.
4. **Generalization and noise reduction.** In machine learning, regularization and the information bottleneck (Tishby) describe learning as keeping relevant information and discarding the rest. Neuroscientists Richards and Frankland have argued that the purpose of memory isn't to transmit the most accurate information over time, but to support decision-making, and that forgetting irrelevant details helps generalization.
5. **Flexibility.** Forgetting allows the learner to adapt to a changing environment. A perfect memory of an outdated world is a liability.
6. **Emotional regulation.** Forgetting reduces the weight of failures and painful experiences that would otherwise inhibit further learning.

**The danger** is forgetting the wrong things: forgetting definitions while remembering vague impressions, which is the pattern you described with students and LLMs. Useful forgetting removes detail while keeping structure; harmful forgetting removes structure while keeping impressions.


## Prompt 4

**Zvi:** One way to measure the meaning of a question is to ask whether apparently different answers are actually different. For example, do humans have free will, or is the universe deterministic? Constructing a mathematical model for each of these theories, we find that in each of them there is a model that accounts for unknown information. In the free will model, we call the unknown free will, while in the deterministic model of the universe the unknown parameters of the universe appear since the universe is too big for our model and some information from the universe just arrives at a specific time and we can't know it before. Since both models contain elements that prevent us from predicting the future, we can construct a morphism that translates the unknown from one model to another. So in fact both models are equivalent. This suggests that the free will question is in fact an axiom without any ability to distinguish between those two options.

**Claude:**

This is a clean argument, and I think it shows something important about what makes a question meaningful. Let me restate it and then add some nuances.

**The argument**
1. Build a mathematical model of a universe with free will, and one of a deterministic universe.
2. In both, the learner (or any agent inside the system) can't predict the future fully. In the free-will model, the unpredictable part is called "free will"; in the deterministic model, it's the information that hasn't reached us yet, because the universe is too large for any model inside it.
3. One can construct a morphism that translates the unknown of one model into the unknown of the other.
4. So, relative to all possible observations, the two models are equivalent, and the choice between them is an axiom, not an empirical question.

**What's strong about it.** It applies a criterion we discussed: two reconstructions that make the same predictions for all observations are, from the learner's point of view, equivalent. If free will and determinism make no observable difference, the question "which is true?" has no empirical content. This is close to the verificationist idea that a statement is meaningful only if some observation could bear on it, and to Laplace's demon in reverse: determinism doesn't imply predictability for any agent inside the universe. Wolfram's notion of computational irreducibility makes a similar point: even in a fully deterministic system, the only way to know the future may be to run it.

**Nuances**
1. **Equivalence for *all* observations.** The argument needs the translation to preserve all possible observations, not just current ones. That's plausible, but it requires a precise definition of the observations available to agents inside the system.
2. **Not all versions of free will are just "unpredictability".** Philosophers distinguish libertarian free will (choices not determined by prior causes) from compatibilist free will (acting according to one's own reasons and desires, even if determined). Compatibilists such as Dennett would agree with your conclusion in one sense: free will in the sense that matters is compatible with determinism. Libertarians would say the models aren't equivalent, because the *source* of the unknown differs (the agent versus the external universe), even if observations can't tell them apart.
3. **Randomness is a third model.** Quantum indeterminism adds unpredictability that's neither agency nor ignorance. Your argument would make it equivalent too, observationally.

**The conclusion I'd draw:** with respect to prediction, free will and determinism are observationally equivalent models; the choice between them is a choice of axiom, or of interpretation. Whatever difference remains is metaphysical or ethical (responsibility, meaning), not empirical. That's an excellent example for the book of how the learning model can test whether a question has empirical content.


## Prompt 5

**Zvi:** Can a learner know all relevant objects and morphisms but still fail because the compositions are wrong?

**Claude:**

Yes. Knowing the pieces is not knowing how they fit, and composition errors are among the most common errors in mathematics and science.

**Examples**
1. **Non-commuting operations.** A student knows rotations about the $`x`$-axis and about the $`z`$-axis perfectly, but assumes that the order doesn't matter. In three dimensions, it does: rotating a book 90° about $`x`$ then 90° about $`z`$ leaves it in a different orientation than the reverse order. Same objects, same morphisms, wrong composition.
2. **Matrix multiplication.** Knowing all the matrices and that they represent linear maps, but computing $`AB`$ as $`BA`$, or composing in the wrong order: $`(AB)^{-1}=B^{-1}A^{-1}`$, not $`A^{-1}B^{-1}`$.
3. **Function composition in calculus.** Knowing derivatives of $`\sin`$ and $`x^2`$ but computing $`\frac{d}{dx}\sin(x^2)`$ as $`\cos(x^2)\cdot x^2`$ or $`\cos(2x)`$: the chain rule is a composition law.
4. **Probability.** Knowing $`P(A)`$ and $`P(B)`$ but computing $`P(A\cap B)=P(A)P(B)`$ when the events aren't independent.
5. **Physics.** Adding velocities as $`u+v`$ at relativistic speeds, when the correct composition is
   ```math
   \frac{u+v}{1+uv/c^2}.
   ```
   Here the objects (reference frames) and morphisms (boosts) are known, but the composition law is the thing Newtonian intuition gets wrong.
6. **Programs.** Knowing every function in a codebase but calling them in an order that violates their assumptions, for example using a resource after it was released.

**In the model,** these are errors in $`X_2`$ (wrongly filled horns) with $`X_0`$ and $`X_1`$ correct. They're particularly dangerous because each piece checks out individually. Only testing composites, doing $`f`$ then $`g`$ and comparing with the predicted $`h`$, reveals them. That's a strong argument for exercises and experiments that test combinations, not just individual facts.


## Prompt 6

**Zvi:** Should the learner itself be treated as an object inside $`\mathcal{U}`$, or separated from $`\mathcal{U}`$ for the purpose of analysis?

**Claude:**

Both choices are useful, for different purposes, and the tension between them is itself instructive.

**Separating the learner from $`\mathcal{U}`$ (the default in the simplex model).** This makes the analysis clean: the learner is an observer reconstructing an external structure. It matches the situation in most learning: a student learning algebra isn't part of the algebra. It also matches the classical scientific ideal of an observer who doesn't affect what's observed.

**Including the learner in $`\mathcal{U}`$.** This is necessary when:
1. **The learner affects the universe.** In quantum mechanics, observation changes the system. In social science, people who learn a theory about themselves may change their behavior (Merton's self-fulfilling prophecy, or economic predictions that change markets).
2. **The learner studies themselves.** Psychology, neuroscience and introspection make the learner an object of study.
3. **Self-reference.** In logic, a theory that can describe itself runs into Gödel's incompleteness theorems: no consistent, sufficiently strong theory can prove its own consistency. A learner inside the universe trying to reconstruct the whole universe, including themselves, faces analogous limits: a model of the whole system, including the model, can't be complete.
4. **Cosmology and physics.** Observers are physical systems inside the universe, and some arguments (anthropic reasoning) depend on that.

**A combined view.** One can treat the learner as both: a *physical subsystem* of $`\mathcal{U}`$, and an *epistemic agent* separated from $`\mathcal{U}`$ for the purposes of modeling. Formally, there's an embedding $`\iota:\mathcal{L}_{\text{phys}}\hookrightarrow\mathcal{U}`$, and the reconstruction $`\widehat{\mathcal{U}}_L`$ is held by the learner. The interesting question is how $`\widehat{\mathcal{U}}_L`$ represents $`\iota`$ itself, that is, how the learner models their own place in the universe. A perfect self-model is impossible, by diagonal arguments; an approximate one is what self-knowledge is.

So I'd keep the separation for most of the book, and introduce the embedding explicitly when discussing self-reference, observation in physics, and the learner's knowledge of themselves.


## Prompt 7

**Zvi:** What would it mean mathematically for $`\widehat{\mathcal{U}}_L`$ to become “closer” to $`\mathcal{U}`$?

**Claude:**

We need a notion of distance or approximation between structures. A few candidates, from the simplest to the most refined.

**1. Agreement on observations.** Fix a set of observations $`\mathcal{O}`$ and measure the fraction (or a weighted measure) on which $`\widehat{\mathcal{U}}_L`$ predicts correctly:
```math
d_{\mathcal{O}}(\widehat{\mathcal{U}}_L,\mathcal{U})=\Pr_{o\in\mathcal{O}}\big[\mathrm{pred}_L(o)\ne\mathrm{outcome}_{\mathcal{U}}(o)\big].
```
"Closer" means fewer wrong predictions. This is the machine-learning view: test error.

**2. Agreement on a growing fragment.** Let $`\mathcal{U}^{(k)}`$ be the fragment involving objects and morphisms up to some complexity $`k`$, and say $`\widehat{\mathcal{U}}_L`$ is $`k`$-correct if it agrees with $`\mathcal{U}`$ on that fragment. Closer means larger $`k`$. This captures learning as mastering progressively more of the structure.

**3. Agreement up to dimension $`n`$ (skeleta).** As discussed earlier, compare $`n`$-skeleta: the learner's reconstruction is good to depth $`n`$ if it agrees with $`\mathcal{U}`$ on all simplices up to dimension $`n`$. Closer means agreement in higher dimensions.

**4. A map that is "almost" an equivalence.** Suppose there's a structure-preserving map $`\phi:\widehat{\mathcal{U}}_L\to\mathcal{U}`$ (or the reverse) on the relevant fragment. Measure how far it is from an equivalence: how many objects are missing (not essentially surjective), how many morphisms are wrong or missing (not fully faithful). Closer means $`\phi`$ is nearer to an equivalence.

**5. Metric geometry.** If the structures can be represented as metric spaces (for example, objects with a distance measuring how hard it is to transform one into another), the Gromov–Hausdorff distance measures how far apart two metric spaces are, up to isometry. A learning process is then a sequence $`\widehat{\mathcal{U}}_L^{(t)}`$ converging to $`\mathcal{U}`$ in this distance.

**6. Information-theoretic.** If both are described probabilistically, the Kullback–Leibler divergence between the learner's predictive distribution and the true distribution measures how surprised the learner is, on average, by reality.

**Which to choose?** For the book, I'd suggest a combination: (1) for what can be tested, (3) for depth of understanding, and (4) as the conceptual definition. Closeness then has three components: predictive accuracy, structural depth and structural faithfulness, and a learner can improve on one while not on the others.


## Prompt 8

**Zvi:** Suppose the learner performs an experiment. During the experiment some signal is generated by the universe. How does the learner receive the signal, and how is the signal represented in the model of the universe?

**Claude:**

Here's how the signal travels, and how each stage can be represented.

**1. Generation in the universe.** The experiment creates conditions in which the universe produces a signal: photons hitting a screen, a voltage across a probe, a sound wave. In the model, this is a morphism in $`\mathcal{U}`$ from the prepared state to the outcome state:
```math
e:\ S_{\text{prep}}\longrightarrow S_{\text{out}}.
```

**2. Transduction by a sensor.** A sensor converts the physical outcome into a signal the learner can process: the retina, a camera or a voltmeter. This is the first crossing of the edge $`(\mathcal{L},\mathcal{U})`$. It's a morphism from a physical state to a signal space, and it's lossy: it captures only some aspects of $`S_{\text{out}}`$, within some range and resolution:
```math
\mathrm{sen}:\ S_{\text{out}}\longrightarrow \mathrm{Sig}.
```

**3. Recording.** The signal becomes a record: a number in a lab notebook, a data file, a memory trace. Now it's in the learner's domain.

**4. Interpretation.** The learner maps the record into their reconstruction $`\widehat{\mathcal{U}}_L`$: "this pattern means the light interfered", "this voltage means the current is 2 A". This step uses the learner's model and the discourse's concepts:
```math
\mathrm{int}:\ \mathrm{Sig}\longrightarrow \widehat{\mathcal{U}}_L .
```

**5. Update.** The learner compares the interpreted outcome with the prediction and revises $`\widehat{\mathcal{U}}_L`$ if they disagree.

**Representation in the model of the universe.** In $`\mathcal{U}`$ itself, only the first step lives: the outcome state $`S_{\text{out}}`$ and the morphism $`e`$. The sensor is a physical object in $`\mathcal{U}`$ as well, so the composite $`\mathrm{sen}\circ e`$ is a physical process. What's *not* in $`\mathcal{U}`$ is the meaning of the signal: that belongs to the learner's interpretation.

**A useful diagram.** The ideal is that the following square commutes:
```math
\begin{array}{ccc}
S_{\text{prep}} & \xrightarrow{\ e\ } & S_{\text{out}}\\
\downarrow & & \downarrow{\scriptstyle \mathrm{int}\circ\mathrm{sen}}\\
\widehat{S}_{\text{prep}} & \xrightarrow{\ \widehat{e}\ } & \widehat{S}_{\text{out}}
\end{array}
```
The bottom row is the learner's model of the experiment. If the square commutes (the learner's prediction agrees with the interpreted signal), the experiment confirms the model on this case. If not, there's an error, either in the model $`\widehat{e}`$, the sensor, or the interpretation, and the learner must find which.
