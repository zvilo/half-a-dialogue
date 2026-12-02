# Evaluate

*Bloom's Taxonomy — Translating the Taxonomy into Our Learning Model*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** The main difference between evaluating and analyzing is the scope of the comparison. While in the analysis stage we compare two close phenomena, in the evaluating stage we compare a phenomenon with its background, which is a much more complicated and less well-defined task.

**Claude:**

That's a useful way to distinguish them: analysis is local comparison, evaluation is global comparison against a background.

**Analysis** compares objects at the same level: two proofs, two narratives, a prediction and a measurement. The comparison has a clear frame: what to align and what counts as a difference.

**Evaluation** places an object against a much larger and vaguer background: the state of a field, the standards of a community, the needs of a situation, the space of alternatives. Judging whether a proof is *important*, whether a design is *good*, whether a theory is *promising* requires knowing what else exists and what matters. The background is rarely fully specified.

**Why evaluation is harder**
1. **The background is large.** To evaluate a new algorithm, you need to know the existing algorithms, their trade-offs and the problems people care about.
2. **The criteria are multiple and conflicting.** Correctness, efficiency, simplicity, generality, cost, safety. Evaluation requires weighing them.
3. **The criteria are partly social.** What counts as important in a field depends on its current questions and values.
4. **The background changes.** An evaluation that was right in one decade can be wrong in another.

This fits the revised Bloom's taxonomy, where evaluating means making judgments based on criteria and standards, through checking and critiquing. Your formulation adds the reason it sits above analysis: the comparison is with an implicit, open-ended background rather than an explicit alternative.

It also suggests why evaluation is the hardest stage for an LLM-assisted learner: the LLM can supply analysis of two things you give it, but evaluation requires knowing what the right background is, and an LLM's background is the average of its training data, not necessarily the background that matters for your problem.

![A six-level pyramid with the level "evaluate" highlighted in orange and a note beside it.](fig/bloom-evaluate-p01-1.svg)

*Figure 1. Bloom's revised taxonomy (remember, understand, apply, analyze, evaluate, create), with the level discussed in this dialogue highlighted and the reading of it proposed in the user's prompts.*


## Prompt 2

**Zvi:** Can you give me an example?

**Claude:**

Here's an example from algorithms, followed by one from physics.

**Analyzing: comparing two sorting algorithms.** A student compares merge sort and quicksort. Both sort; merge sort runs in $`O(n\log n)`$ time in the worst case and is stable; quicksort runs in $`O(n\log n)`$ on average but $`O(n^2)`$ in the worst case, is usually faster in practice because of cache behavior, and sorts in place. This is analysis: two close objects, a clear frame (time, space, stability), and a precise comparison.

**Evaluating: judging a new sorting algorithm.** Now suppose a student invents a new sorting algorithm and asks, "Is it good?" To answer, they must place it against the background:
- all known sorting algorithms and their trade-offs;
- lower bounds (comparison sorts need $`\Omega(n\log n)`$ comparisons in the worst case, so a claim of better worst-case performance for a comparison sort is wrong);
- practical considerations (real data is often partly sorted, so adaptive algorithms like Timsort matter; hardware matters);
- the application (sorting huge files on disk, small arrays in memory, data on a GPU).

The answer depends on what the background reveals: perhaps the algorithm is a rediscovery of a known one, or it's better in a niche, or it's worse everywhere. That's evaluation.

**A physics example.** *Analyzing:* comparing the predictions of two models of a pendulum (small-angle versus exact) with measured periods. *Evaluating:* judging whether a proposed new theory of gravity is a serious contribution, which requires knowing the whole background of tests that general relativity has passed, the theoretical constraints, and the open problems the new theory might address.

In both examples, analysis can be done with the two objects in front of you; evaluation requires a map of the field.


## Prompt 3

**Zvi:** Evaluating also has a social aspect that does not exist in analyzing. Society can use evaluating in order to determine the occupation of the learner.

**Claude:**

Yes, and this is an important difference. Analysis can be private; evaluation is often institutional.

**Evaluation as a social function**
- *Of work:* peer review evaluates research; juries evaluate artistic work; markets evaluate products.
- *Of learners:* exams, grades, degrees and certifications evaluate learners, and society uses these evaluations to allocate positions: admission, hiring, licensing. A medical license is a social evaluation that determines who may practice medicine.
- *Of institutions:* rankings and accreditation evaluate universities.

**The two directions.** There's evaluation *by* the learner (judging ideas, sources and work) and evaluation *of* the learner (by society). Bloom's taxonomy mainly concerns the first, as a cognitive skill. Your point is that the second exists and shapes everything: what learners study, how they study, and why.

**Consequences**
1. **Incentives.** Because social evaluation determines occupation, learners optimize for what's evaluated. If evaluation measures memorization, learners memorize. This is Goodhart's law in education: when a measure becomes a target, it ceases to be a good measure.
2. **Power.** Those who design evaluations shape the discourse $`\mathcal{D}`$: they determine what counts as knowledge. Bourdieu analyzed how educational evaluation can reproduce social hierarchies.
3. **LLMs disrupt social evaluation.** Many evaluation instruments (essays, take-home exams, problem sets) can now be completed by machines, so they no longer reliably indicate the learner's abilities. Society will need new forms of evaluation, oral, process-based or supervised, to keep evaluation meaningful.

**In the simplex model,** social evaluation is a relation between the learner and the discourse in which the discourse judges the learner, the reverse of the usual direction where the learner reads the discourse. It's part of the edge $`(\mathcal{L},\mathcal{D})`$, and it's one of the main forces that shape learners.


## Prompt 4

**Zvi:** Evaluating can use all four previous stages in Bloom's taxonomy namely remembering, understanding, applying, and analyzing, as subroutines in the process of evaluating.

**Claude:**

Yes, evaluation is naturally hierarchical: it calls the lower stages as subroutines, which is why it sits high in the taxonomy.

**An evaluation, decomposed.** Suppose a learner evaluates whether an LLM's proof of a theorem is correct and worth including in a paper.
- **Remembering:** recall the definitions, the statement, related known results.
- **Understanding:** understand what each step of the proof claims and why.
- **Applying:** check each step by applying the relevant rules or theorems, test the claim on examples, compute special cases.
- **Analyzing:** decompose the proof into parts, identify the key lemma, compare it with known proofs, find hidden assumptions.
- **Evaluating:** combine all of this with criteria (correctness, novelty, elegance, relevance) and the background of the field to reach a judgment.

**Algorithmic view.** In programming terms:
```
evaluate(x, background, criteria):
    facts    = remember(x.context)
    meaning  = understand(x, facts)
    checks   = [apply(rule, x) for rule in relevant_rules(meaning)]
    parts    = analyze(x, meaning, background)
    return judge(criteria, checks, parts, background)
```
Evaluation is a higher-order procedure: its distinctive work is in `judge`, which weighs evidence from the subroutines against criteria.

**Is the hierarchy strict?** Not entirely. Research on Bloom's taxonomy suggests the levels aren't strictly sequential: evaluation can motivate further understanding, and creating often involves evaluating drafts. The revised taxonomy (Anderson and Krathwohl) acknowledges overlap. But as a *dependency* structure, your point holds: you can't evaluate well without the lower stages, and failures in evaluation can often be traced to failures in one of them.

That gives a practical diagnostic: when a learner evaluates badly, check which subroutine failed. Did they misremember a definition, misunderstand a step, misapply a rule or miss a structural flaw?


## Prompt 5

**Zvi:** Different areas of knowledge use different methods of analysis; however, all of them use a standard scale that allows comparison between learners.

**Claude:**

Yes, standard scales are what make evaluation comparable across learners, even when the methods of analysis differ by field.

**Different methods of analysis**
- *Mathematics:* proof checking, counterexamples, logical analysis.
- *Physics:* comparison with experiment, dimensional analysis, limiting cases.
- *Engineering:* testing, simulation, cost–benefit analysis, safety margins.
- *History:* source criticism, corroboration, context.
- *Literature:* close reading, comparison with interpretive traditions.

**Common scales**
- Grades (numerical or letter), pass/fail, rankings, standardized tests, rubrics with levels.
- In research: publication venues, citation counts, peer review scores.
- In professions: licensing exams with fixed pass marks.

**Why scales exist.** A scale converts a rich, field-specific judgment into a common currency that society can use for decisions: admissions, hiring, comparison across institutions. In measurement theory terms, it maps a complex, partially ordered space of abilities onto a linear order.

**What's lost.** That mapping is lossy:
1. **Multidimensionality collapses.** A learner who's excellent at proofs but weak at computation and another with the opposite profile may get the same grade.
2. **Partial order becomes total.** Many learners are genuinely incomparable, better in different ways, but a scale forces a ranking.
3. **Calibration varies.** An "A" in one course or country doesn't mean the same as in another.
4. **Measured becomes valued.** What the scale measures easily becomes what is taught.

**A connection to the model.** If abilities form a structure (a partially ordered set, or a vector of skills), a scale is a monotone map to the real line. Arrow's impossibility theorem and its relatives show that aggregating several criteria into one ranking always violates some desirable property. So the existence of a standard scale is a practical necessity that always involves trade-offs. Portfolios, competency profiles and qualitative assessments try to preserve more of the structure, at the cost of easy comparison.
