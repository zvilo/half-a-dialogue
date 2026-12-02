# Language

*The Simplex Model of Learning — Discourse*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Could you give a general definition of language? I'd like the definition to include three types of language: natural, mathematical, and physical. By natural language, I mean the language of humans communicating. By mathematical language, I mean the language that uses nonexistent entities such as points and lines to communicate in a consistent way without paradoxes. By physical language, I mean the language with which existing entities, such as atoms, electrons, photons, gravitons, and protons, “talk” to each other.

**Claude:**

Here's a general definition that covers all three, followed by how each type fits it.

**Definition.** A language is a system $`\Pi=(\Sigma,\mathcal{W},\mathcal{C},\mathcal{M})`$ where
- $`\Sigma`$ is a set of basic signs (an alphabet of symbols, sounds, particles, field excitations);
- $`\mathcal{W}`$ is a set of well-formed expressions built from $`\Sigma`$ by rules of combination (a syntax);
- $`\mathcal{C}`$ is a set of *carriers*: entities that produce and receive expressions;
- $`\mathcal{M}`$ is a correspondence between expressions and their effects on the receiving carrier (a semantics, understood broadly as "what difference the expression makes").

A language allows one carrier to change the state of another in a structured way, through expressions whose effects depend systematically on their structure.

**Natural language**
- Signs: phonemes, written characters.
- Syntax: grammar.
- Carriers: humans.
- Semantics: meanings, the change in the listener's beliefs, intentions or actions.
- Feature: ambiguity, context-dependence, metaphor; continuously evolving.

**Mathematical language**
- Signs: symbols for variables, operations, relations.
- Syntax: formation rules of formulas, fully explicit.
- Carriers: mathematicians, and now proof assistants.
- Semantics: models, structures in which formulas are true or false (Tarski's semantics), and proofs, which transform accepted statements into new ones.
- Feature: precision and consistency as goals, and reference to idealized objects (points, lines, infinite sets) that don't exist physically.

**Physical language** (in your sense: how particles "talk")
- Signs: quanta of fields: photons, gluons, $`W`$ and $`Z`$ bosons, gravitons if they exist.
- Syntax: the allowed interaction vertices, constrained by conservation laws and symmetries. In quantum field theory, Feynman diagrams are literally a grammar: they're built from a small set of allowed vertices and propagators.
- Carriers: particles.
- Semantics: the change of state caused by an interaction, such as a photon exchange producing an electromagnetic force.
- Feature: no ambiguity, no intention, no possibility of lying, and fixed by the laws of nature.

**What they share.** Combinatorial structure (finite signs, infinite combinations), effects that depend on structure, and carriers that send and receive. **What differs** is whether the semantics involves intention (natural), truth in models (mathematical) or physical causation (physical). Some would say the physical case stretches "language" metaphorically, and that's fair; the definition above makes the metaphor precise by stating what's preserved.


## Prompt 2

**Zvi:** I'd like to describe a sequence of languages

```math
\Pi_1\subset \Pi_2\subset\cdots
```

such that the first language $`\Pi_1`$ is the simplest, and at each step the language becomes more complicated and allows us to discuss more complicated ideas. This is very similar to Gödel's incompleteness theorems, and so I believe that this process can go on forever.

**Claude:**

That's a natural construction, and there's a precise mathematical version of it that indeed goes on forever, with an interesting twist.

**Tarski's hierarchy.** Tarski showed that a sufficiently rich language can't define its own truth predicate without contradiction (this is the formal version of the liar paradox). But a richer *metalanguage* can define truth for the original language. So we get a hierarchy:
```math
\Pi_1\subset\Pi_2\subset\Pi_3\subset\cdots,
```
where $`\Pi_{k+1}`$ contains a truth predicate for $`\Pi_k`$. Each step can express more, in particular, statements about the truth of all statements of the previous language. The hierarchy never closes: no $`\Pi_k`$ contains its own truth predicate.

**Gödel's connection.** As you say, the incompleteness theorems give a similar progression for *theories*: if $`T`$ is consistent, recursively axiomatized and contains basic arithmetic, then $`T`$ doesn't prove $`\mathrm{Con}(T)`$. Adding it gives $`T_1=T+\mathrm{Con}(T)`$, which is stronger, but has its own unprovable consistency statement, and so on:
```math
T\subset T+\mathrm{Con}(T)\subset T+\mathrm{Con}(T)+\mathrm{Con}(T+\mathrm{Con}(T))\subset\cdots
```

**Beyond $`\omega`$.** The process continues past every natural number: at limit stages, take unions, then continue. Turing studied these "ordinal logics" in his thesis (1939), and Feferman (1962) showed that such progressions, indexed by notations for ordinals, can in a precise sense eventually prove every true arithmetical statement, at a cost: the choice of ordinal notations itself requires knowledge that can't be captured mechanically. So the hierarchy can go on transfinitely, and the difficulty moves into choosing how to go on.

**Another hierarchy: Chomsky's.** For formal languages, there's the hierarchy regular ⊂ context-free ⊂ context-sensitive ⊂ recursively enumerable, each class recognized by a more powerful machine. It's finite (it tops out at Turing machines), but in between there are infinite refinements.

So yes, the increasing sequence can go on forever: Tarski and Gödel both guarantee it, and it can be continued transfinitely.

![Four nested ellipses labelled Pi0 in the centre to Pi3 outside.](fig/simplex-language-2-p02-1.svg)

*Figure 1. A tower of languages, as in the dialogue: each Πᵢ₊₁ extends Πᵢ with new symbols and rules, as a child's language grows or as mathematics adds definitions. Prompt 4 asks whether there is a smallest language Π₀ from which the tower can start.*


## Prompt 3

**Zvi:** What about the other direction?

```math
\Pi_1\supset \Pi_0\supset\cdots
```

Is this possible? I'm especially interested in whether we can imagine the language of physics near the Big Bang, where the language becomes less and less expressive and disappears at the Big Bang.

**Claude:**

Yes, a decreasing sequence makes sense mathematically, and the cosmological interpretation you suggest is evocative. Let me take them in turn.

**Mathematically.** Languages can be made weaker by removing expressive resources:
- remove quantifiers: from first-order logic to propositional logic;
- remove negation or disjunction: Horn logic, positive logic;
- restrict to finitely many propositional variables;
- in the end: a language with one sentence, or none.

In the Chomsky hierarchy, going down: regular languages, then finite languages, then the language with one word, then the empty language. In the categorical "negative thinking" pattern, going down from sets: truth values (a $`(-1)`$-category), then triviality (a $`(-2)`$-category). So a decreasing sequence $`\Pi_1\supset\Pi_0\supset\Pi_{-1}\supset\cdots`$ exists and terminates, rather than continuing forever: there's a bottom, the trivial language.

**Physically: the early universe as a loss of expressiveness.** As we go back toward the Big Bang, the universe becomes hotter and more symmetric:
- Before about 380,000 years, atoms didn't exist: no chemistry, no atomic spectra.
- Before about 3 minutes, no nuclei heavier than hydrogen had formed.
- Before about $`10^{-6}`$ s, quarks were not confined into protons and neutrons.
- Before about $`10^{-12}`$ s, the electroweak symmetry was unbroken: electromagnetism and the weak force were one interaction, and particles had no mass from the Higgs mechanism.
- Before that, perhaps grand unification and, at the Planck time ($`\sim10^{-43}`$ s), a regime where our physics stops being reliable.

In your terms, the "physical language" loses words and grammatical distinctions as we go back: fewer kinds of particles are distinguishable, fewer interactions are distinct, fewer structures can form. Symmetry breaking, going forward, adds vocabulary. So the universe's physical language becomes *less expressive* toward the Big Bang, in a fairly precise sense.

**Does it disappear at the Big Bang?** We don't know: the Big Bang singularity is where current theories break down. It might be that the language reaches a minimal nonzero level (a quantum-gravitational regime with its own rules), or that the description in terms of "before" fails altogether. That's an open question in physics, not something we can settle here.


## Prompt 4

**Zvi:** Is there some reason to assume that there is a minimal simplicity for a language similar to the absolute minimal temperature? Perhaps this is related to the universal Turing machine.

**Claude:**

There are good reasons to think so, and the universal Turing machine is a good place to look, with one subtlety.

**Minimal expressiveness for universality.** Among computing systems, there's a sharp threshold: below it, a system can only compute a limited class of functions; above it, it's universal and can simulate any other computer. Remarkably, the threshold is low:
- Small universal Turing machines exist with very few states and symbols. Rogozhin (1996) and later work found universal machines with, for example, 4 states and 6 symbols.
- Wolfram conjectured, and Matthew Cook proved, that the elementary cellular automaton Rule 110 is universal.
- Simple systems such as tag systems, the lambda calculus with two combinators ($`S`$ and $`K`$), and Conway's Game of Life are universal.

So universality, the ability to express any computation, requires surprisingly little. That's the analogue of a "minimal temperature" in one direction: there's a minimal complexity at which full expressiveness appears.

**Minimal language below universality.** In the other direction, the trivial language is the absolute minimum. Between triviality and universality there's a rich hierarchy (finite automata, pushdown automata and so on).

**The analogy with absolute zero.** Absolute zero is a lower bound that can be approached but not reached (by the third law of thermodynamics). For languages, the "bottom" (the trivial language) can actually be reached; it's not an asymptote. But there's a more interesting analogue: the *universality threshold* behaves like a phase transition. Below it, behavior is predictable; above it, behavior is computationally irreducible and some questions become undecidable (the halting problem). Wolfram's "principle of computational equivalence" suggests that most systems that aren't obviously simple are universal, as if the transition is crossed very early.

**For the physical language near the Big Bang,** this suggests a precise question: at what point in cosmic history did the physical dynamics become capable of universal computation? Probably very early, since even simple field theories are thought to be universal, but this is a speculative and, as far as I know, little-studied question.


## Prompt 5

**Zvi:** In standard set theory, the first axiom is the existence of an empty set. However, according to physics, following from Heisenberg's uncertainty principle, such a set does not exist. I find it strange, funny, and weird that the math that describes the physics starts with axioms that are false according to physics.

**Claude:**

It's a fun observation, but I don't think the empty set conflicts with physics, because the two "nothings" are different kinds of objects.

**The mathematical empty set.** In ZF set theory, the empty set $`\varnothing`$ is the set with no members. (Strictly, many presentations derive its existence from other axioms, separation applied to any set, rather than taking it as a separate axiom, but some presentations do state it as an axiom.) It's an abstract object defined entirely by a membership relation: there's no $`x`$ with $`x\in\varnothing`$. It doesn't claim that any region of space is empty.

**The physical vacuum.** In quantum field theory, the vacuum is the lowest-energy state of the fields. It isn't "nothing": fields have zero-point fluctuations, and the uncertainty principle forbids a field from having exactly zero value and zero rate of change simultaneously. Effects such as the Casimir force between plates and the Lamb shift in hydrogen are measurable consequences of vacuum fluctuations. So physics says: *there's no region with nothing in it*.

**Why they don't conflict.** The empty set is not a model of empty space. A set of physical objects in a region could be empty (no electrons in this box), while the box still contains fields. Physics uses sets to *describe* collections, not to represent space itself. The statement "the set of electrons in this box is empty" is perfectly consistent with quantum field theory.

**But your instinct points at something real.** Mathematics begins from idealizations that have no physical counterpart: the empty set, points with no extension, lines with no width, actual infinities, the continuum with uncountably many points. Physics uses these idealizations very successfully, but it's an open question whether nature is literally continuous, infinite, or built from anything like sets. Some approaches to quantum gravity suggest that space itself is emergent or discrete at the Planck scale. So the foundations of mathematics are not a description of physics; they're a language that turns out to describe physics remarkably well, the "unreasonable effectiveness" Wigner wrote about.

That's a nice point to make in the book: the mathematical language and the physical language have different "first words".


## Prompt 6

**Zvi:** In math, engineering, and physics, the language tends to represent the universe. Therefore, it is tempting to assume that the language $`\Pi_L`$ approaches a model of the universe.

**Claude:**

That's the natural working assumption of science, and it has strong support, but I'd treat it as a hypothesis rather than a given.

**The case for it.** In the history of physics, languages have converged toward better descriptions: Ptolemy → Copernicus → Kepler → Newton → Einstein. Each new language preserves the successful predictions of the old one as a limiting case (the correspondence principle) and extends them. Scientific realists take this convergence as evidence that our languages increasingly capture the structure of the world. Structural realists, such as Worrall, refine the claim: what is preserved across theory changes is *mathematical structure*, even when the ontology changes. Fresnel's equations for light survived the abandonment of the ether, because the structure was right even though the interpretation wasn't.

**Reasons for caution**
1. **Pessimistic meta-induction.** Most past theories, though successful, were eventually judged false. Why think ours are different? Laudan pressed this argument against naive realism.
2. **Underdetermination.** Different languages could fit all possible data equally well, so convergence might be to an equivalence class of languages, not to one.
3. **Self-reference and limits.** A language used by learners inside the universe may never fully capture a universe that includes the learners themselves (Gödel-type limits).
4. **Approaching versus reaching.** Even if $`\Pi_L`$ approaches a model of $`\mathcal{U}`$, it may never arrive, like a sequence with a limit outside the space of finite languages.
5. **Mathematics and engineering differ.** In mathematics, the "universe" is a mathematical structure, so the language can in principle describe it exactly, up to incompleteness. In engineering, the language represents a designed world, which partly follows the language: engineers build what their models can describe.

**In the learning model,** I'd suggest stating it as a convergence hypothesis: there's a sequence of languages $`\Pi_L^{(t)}`$ and a notion of distance such that $`d(\Pi_L^{(t)},\mathcal{U})`$ decreases over historical time. Then the book can discuss evidence for it (correspondence, structural continuity) and limits to it (incompleteness, underdetermination) without assuming the conclusion.
