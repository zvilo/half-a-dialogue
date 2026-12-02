# Understand

*Bloom's Taxonomy — Translating the Taxonomy into Our Learning Model*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** In the simplex model of learning, understanding is the ability to reduce the amount of stored information while maintaining the same potential global knowledge. It converts space to time. For example, if we forget that $`100+100=200`$, we will have to compute $`100+100=?`$ which will take a few seconds.

**Claude:**

That's an elegant definition, and it links understanding to compression and to a space–time trade-off from computer science.

**Restating it.** Let $`K`$ be the learner's potential knowledge, all the facts they could produce on demand. Memorization stores many of them explicitly; understanding stores a generator (rules, structure) from which they can be computed. Understanding reduces stored information while keeping $`K`$ the same, at the cost of computation time.

**The computer-science parallel.** This is the classic space–time trade-off. A lookup table of all sums up to 1000 takes about a million entries and answers instantly; the addition algorithm takes a few lines and answers in a few steps. Precomputed tables, caches and memoization move along this trade-off in either direction.

**The information-theory parallel.** Kolmogorov complexity measures the length of the shortest program that produces a string. Understanding, on your definition, is finding a short program for one's knowledge. Minimum description length in statistics makes the same point: the best model of data is the one that gives the shortest total description, model plus data given the model.

**Refinements worth considering**
1. **Not all compressions are understanding.** A zip file compresses a text without "understanding" it. Human understanding seems to require a compression that is also *usable*: the learner can apply it to new cases, explain it, and see why it works. Perhaps understanding is compression into a form that supports generalization and explanation.
2. **The trade-off is tuned in practice.** Experts store a lot (they remember $`100+100=200`$ instantly) *and* have the generator. The expert's advantage is having both, and knowing when to compute and when to recall.
3. **Understanding enlarges $`K`$.** Often understanding doesn't keep potential knowledge fixed but increases it: once you understand addition, you can compute sums you never saw. So the generator gives more than the table it replaces.

So I'd phrase it as: *understanding is replacing stored instances by a generator that reproduces them and extends to new ones, trading memory for computation.*

![A six-level pyramid with the level "understand" highlighted in orange and a note beside it.](fig/bloom-understand-p01-1.svg)

*Figure 1. Bloom's revised taxonomy (remember, understand, apply, analyze, evaluate, create), with the level discussed in this dialogue highlighted and the reading of it proposed in the user's prompts.*


## Prompt 2

**Zvi:** Consider the following scenario: the learner understands something totally new. For example, consider Einstein discovering general relativity. In this case, not only does the learner change, but the discourse changes too, and perhaps the universe for humans changes as well. We can then say that the learner not only understands but also creates something new. What is the right category in Bloom's taxonomy? Is it understanding or creation?

**Claude:**

I'd place it at the top: **create**, which in the revised taxonomy of Anderson and Krathwohl is the highest level, above evaluate. But Einstein's case also shows a limitation of the taxonomy.

**Why "create".** In the revised taxonomy, creating means putting elements together into a new coherent whole or reorganizing them into a new pattern or structure. General relativity is the paradigm case: Einstein combined the equivalence principle, Riemannian geometry and the demand for general covariance into a new theory.

**Why it's also understanding.** Einstein's creation was itself an act of understanding. He understood gravity in a new way, as curvature of spacetime. In the taxonomy, levels are cumulative: creating requires the lower levels, and in his case a new understanding was the product of the creation. So the categories aren't exclusive: creative understanding is understanding that no one had before.

**What the simplex model adds.** Your observation about which vertices change gives a sharper criterion than Bloom's:
- *Ordinary understanding:* the learner $`\mathcal{L}`$ changes; the discourse and the universe don't. The student who learns general relativity understands.
- *Creation:* the discourse $`\mathcal{D}`$ changes too: a new narrative, a new theory, enters the shared knowledge. Einstein's 1915 papers changed physics.
- *Changing the universe "for humans":* the universe itself doesn't change, but the universe *as accessible to humans* does: new experiments become meaningful (gravitational lensing, gravitational waves), new technologies (GPS corrections) become possible.

So creation, in your model, is a change that propagates from $`\mathcal{L}`$ to $`\mathcal{D}`$, and possibly to humanity's access to $`\mathcal{U}`$. Bloom's taxonomy classifies cognitive operations of an individual; it has no category for changing the shared discourse, which is exactly what discovery does.


## Prompt 3

**Zvi:** What is the relationship between understanding and aesthetics in mathematics, science, and engineering?

**Claude:**

Aesthetics and understanding are closely linked in all three fields, although for somewhat different reasons.

**Mathematics.** Mathematicians often judge proofs by beauty: elegance, surprise, economy and depth. Hardy wrote that "there is no permanent place in the world for ugly mathematics". Part of this is cognitive: an elegant proof is one whose structure is visible, so it can be understood in one view. Euclid's proof of the infinitude of primes is admired because the whole idea fits in a few lines and the reader sees *why* it works. An ugly proof (a long case analysis, or a computer verification) can establish truth without giving understanding. In your compression picture, beauty corresponds to an especially short and transparent generator.

**Physics.** Physicists have long used beauty, symmetry and simplicity as guides to truth. Dirac said it's more important to have beauty in one's equations than to have them fit experiment; Einstein's general relativity was accepted partly because of its elegance before strong experimental support. Symmetry principles, gauge invariance and conservation laws are aesthetic and explanatory at once. But aesthetics can mislead: some beautiful theories have failed, and physicists such as Sabine Hossenfelder have argued that over-reliance on beauty has steered parts of theoretical physics astray.

**Engineering.** Here aesthetics often coincides with function: a design is elegant when it achieves its purpose with minimal complexity, and simple designs are easier to understand, verify, build and maintain. "Elegant code" is code whose structure makes its correctness evident.

**The common thread.** Beauty in these fields tends to signal that a structure has been compressed into a form the mind can grasp: symmetry, economy and unexpected connection. That's why aesthetics and understanding go together: what we find beautiful is often what we understand deeply. It's also a useful tool when learning with an LLM: when an answer is correct but ugly, asking for a more elegant version often produces a more understandable one.


## Prompt 4

**Zvi:** What is the relationship between time and understanding?

**Claude:**

Time enters understanding in several ways.

**1. Understanding takes time to form.** Insight usually follows a period of struggle, then incubation, then a sudden reorganization ("aha"). Wallas described this in 1926 as preparation, incubation, illumination and verification. Skipping the preparation, by receiving the answer immediately, often prevents the illumination.

**2. Understanding converts space into time, and back.** As in your definition: a generator is small but needs time to run. Experts also build shortcuts, cached results and chunks, which convert time back into space for speed. Understanding involves both directions, choosing what to store and what to compute.

**3. Understanding unfolds with time.** One's understanding of a subject deepens with repeated encounters. A student first understands derivatives as slopes, later as linear approximations, later as differentials on manifolds. Each stage is understanding, at a different depth. Bruner's "spiral curriculum" is built on this.

**4. Understanding is tested over time.** Something understood persists and can be regenerated; something merely memorized fades. Delayed tests distinguish them.

**5. Understanding often requires seeing processes in time.** Many concepts are inherently temporal: limits (what happens as $`n\to\infty`$), dynamics, algorithms (sequences of steps), narratives. Understanding them means being able to follow, in imagination, a process unfolding.

**6. Historical time.** Collective understanding develops over centuries. Learning the history of a concept, how and why it arose, often accelerates individual understanding, because it reveals the problems the concept was invented to solve.

So time is both the *cost* of understanding (it must be invested) and one of its *products* (understood knowledge is knowledge that lasts and can unfold).
