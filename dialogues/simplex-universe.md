# The Universe

*The Simplex Model of Learning — The Universe*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Why is a structured model of the universe preferable to a collection of isolated true statements?

**Claude:**

Because a structure *generates* its true statements, explains why they're true, and lets you produce new ones; a list does none of this.

1. **Compression.** The natural numbers with addition generate infinitely many true equations: $`1+1=2`$, $`17+25=42`$, and so on. A finite structure (Peano's axioms, or a definition of $`+`$ by recursion) contains all of them. A list can only ever hold finitely many.
2. **Explanation.** In a structure, a fact is true *because* of other facts. $`2+3=3+2`$ is an instance of commutativity, which follows from the recursive definition by induction. A list says what is true, never why.
3. **Prediction.** A learner who has the structure can derive facts they have never seen. That's the difference between understanding and memorization, and it's the human version of generalization in machine learning.
4. **Consistency checking.** In a structure, new claims can be tested against the rest. If someone claims $`7\times8=54`$, the structure ($`7\times8=7\times7+7=56`$) refutes it. With a list, you can only check whether the claim is on the list.
5. **Transfer.** Structures can be recognized in other domains. The same group structure describes rotations of a square, permutations and symmetries of molecules. A list of facts about squares tells you nothing about molecules.
6. **Error localization.** When a prediction fails, a structure tells you where to look: which axiom, which assumption, which composition. A list just contains a wrong entry.

In terms of the simplex model, the universe $`\mathcal{U}`$ isn't a database of facts but a structure the learner tries to reconstruct, and the reconstruction is successful when it reproduces the facts *and* their relations.

![A shaded triangle with vertices A, B, C, arrows f and g along two sides and an orange arrow g∘f along the base.](fig/simplex-universe-p01-1.svg)

*Figure 1. A piece of the universe as the book models it: objects (0-simplices), transformations between them (1-simplices) and a 2-simplex that records that g ∘ f is a composite. Knowing "1 + 1 = 2" is one simplex; understanding the structure means knowing how such simplices fit together.*


## Prompt 2

**Zvi:** In an engineering problem, what should count as an object and what should count as a transformation?

**Claude:**

A useful rule: **objects are the states or configurations you want to describe, and transformations are the processes, operations or design steps that turn one into another.** Which is which depends on the question, but here are typical choices in engineering.

**Mechanical engineering**
- *Objects:* configurations of a mechanism (positions and velocities), stress states of a beam, designs.
- *Transformations:* motions, applied loads, time evolution under the equations of motion, design modifications.

**Electrical engineering and signal processing**
- *Objects:* signals (functions of time), circuit states.
- *Transformations:* filters, amplifiers, Fourier transforms, sampling, and the circuit itself viewed as a map from input to output signals.

**Control engineering**
- *Objects:* system states.
- *Transformations:* the dynamics (how state evolves), controllers (how state is steered), and feedback interconnections.

**Software engineering**
- *Objects:* data types, program states, database contents.
- *Transformations:* functions, programs, database transactions, refactorings (which transform programs into equivalent programs).

**Composition** is the key test. If you can perform transformation $`f`$ and then transformation $`g`$, and the result is again a transformation of the same kind, $`g\circ f`$, then you've chosen objects and transformations well. Cascading two filters gives a filter; running two programs in sequence gives a program; applying two loads gives a load. This is exactly the structure of a category: objects, arrows between them, and associative composition with identities.

**Higher structure.** Sometimes transformations between transformations matter: two programs that compute the same function, or two control laws that achieve the same behavior, are related by a "2-dimensional" relation (a proof of equivalence, or a homotopy between paths in a design space). That's where the simplicial picture in your model of the universe, with its higher-dimensional relations, becomes useful.


## Prompt 3

**Zvi:** Your suggestion is very similar to the definition of a Markov chain. Can you explain the similarity and the difference between those two models?

**Claude:**

Yes, there's a clear similarity, and the comparison helps clarify what your model does and doesn't assume.

**A Markov chain** consists of:
- a set of states $`S`$;
- transition probabilities $`P(x\to y)`$ for $`x,y\in S`$, with $`\sum_y P(x\to y)=1`$;
- the *Markov property*: the next state depends only on the current state, not on the history;
- composition: the $`n`$-step transition probabilities are given by the matrix power $`P^n`$, by the Chapman–Kolmogorov equation $`P^{m+n}=P^mP^n`$.

**The similarity**
- Both have *objects* (states) and *transformations* (transitions).
- Both have *composition*: in a Markov chain, transitions compose by matrix multiplication; in a category or quasi-category, arrows compose.
- A Markov chain can even be viewed as a category-like structure: states as objects and transitions weighted by probabilities, with composition summing over intermediate states.

**The differences**
1. **Probabilities versus structure.** A Markov chain assigns numbers to transitions; the categorical model asks only which transformations exist and how they compose.
2. **Memorylessness.** The Markov property is a strong assumption about dynamics. The structural model makes no such assumption: it describes possible transformations, not a stochastic process.
3. **Higher relations.** A Markov chain has states and transitions only. Your model includes higher-dimensional relations between transformations (2-simplices witnessing that one path is the composite of two others, and so on).
4. **Time.** A Markov chain is a dynamical model with a built-in time parameter. The universe model is static; time enters, if at all, through the learner's trajectory.

So a Markov chain is a special kind of universe model: one-dimensional, quantitative and memoryless.


## Prompt 4

**Zvi:** The main difference between a Markov chain and our model of the universe is that, in a Markov chain, we explicitly describe the mechanism for changing; therefore, this describes the way we compose the change, while in our model this is left undefined.

**Claude:**

That's a precise way to state it. In a Markov chain the mechanism of change is part of the model: the transition matrix tells you exactly how to compose steps, and $`P^{m+n}=P^mP^n`$ is a formula you can compute with. In your universe model, the existence of composites is asserted, but how they arise is not specified.

Let me make this concrete in the language of quasi-categories. The inner Kan condition says: whenever you have arrows $`f:x\to y`$ and $`g:y\to z`$, there exists a 2-simplex filling the horn, with some third edge $`h:x\to z`$ that serves as a composite. But
- the filler is not unique, only unique up to higher homotopy; and
- no formula is given for computing it.

So the model says "composition exists and is coherent", but not "here is the mechanism".

**Why this is an advantage for a model of learning**
1. **It matches the learner's situation.** A learner usually knows that two processes can be combined before knowing how the combination works. A student knows that applying two rotations gives a rotation long before they can compute the resulting angle and axis.
2. **It's more general.** Many domains have composition without a numerical mechanism: proofs compose (lemmas into theorems), algorithms compose, narratives compose. Requiring transition probabilities would exclude them.
3. **Discovering the mechanism is part of learning.** Finding how composition works, for example the formula for composing rotations with quaternions, is exactly what a learner reconstructs. If the model specified it in advance, there would be nothing left to learn.

**The cost** is that the model, by itself, can't be simulated: you can't compute predictions until the mechanism is supplied. A Markov chain is a tool for computation; your universe model is a framework for describing what there is to be learned.


## Prompt 5

**Zvi:** Can you give an example of two different mathematical structures that describe the same observed phenomenon?

**Claude:**

A classic example: planetary motion.

**Geocentric model with epicycles (Ptolemy).** The Earth is fixed; planets move on small circles (epicycles) whose centers move on larger circles (deferents). With enough circles, this reproduces the observed positions of planets in the sky with good accuracy. Mathematically, it's a sum of uniform circular motions, essentially a Fourier series in the complex plane:
```math
z(t)=\sum_k r_k e^{i(\omega_k t+\phi_k)}.
```

**Heliocentric model with ellipses (Kepler and Newton).** The Sun is at a focus of each planet's elliptical orbit; motion follows Kepler's laws, derived from Newton's inverse-square law.

Both reproduce the observed angular positions of planets from Earth, at the accuracy available before the seventeenth century. Yet they're different structures:
- different objects (Earth-centered versus Sun-centered coordinates);
- different laws (circular kinematics versus gravitational dynamics);
- different generalizations: Newton's model also explains tides, falling bodies and comets; epicycles don't.

**A modern example: quantum mechanics.** Heisenberg's matrix mechanics (1925) and Schrödinger's wave mechanics (1926) looked entirely different, with infinite matrices on one side and differential equations on the other, but gave the same predictions. Schrödinger and others soon showed they're equivalent: two representations of the same abstract structure (operators on a Hilbert space).

These two examples show two possibilities: structures that agree on observations but differ in depth (Ptolemy and Newton), and structures that turn out to be isomorphic underneath (Heisenberg and Schrödinger).


## Prompt 6

**Zvi:** Can you give an algebraic example?

**Claude:**

Here's a simple algebraic example: the symmetries of an equilateral triangle.

**Structure 1: geometric transformations.** The six rigid motions that map the triangle onto itself: the identity, rotations by $`120^\circ`$ and $`240^\circ`$, and three reflections. Composition is "do one motion, then another".

**Structure 2: permutations.** Label the vertices $`1,2,3`$. Each symmetry permutes the labels, so we get the symmetric group $`S_3`$ of all six permutations of $`\{1,2,3\}`$, with composition of permutations.

**Structure 3: a presentation by generators and relations.**
```math
D_3=\langle r,s\mid r^3=1,\ s^2=1,\ srs=r^{-1}\rangle,
```
where $`r`$ is a rotation and $`s`$ a reflection.

**Structure 4: matrices.** The $`2\times2`$ real matrices
```math
R=\begin{pmatrix}\cos\frac{2\pi}{3}&-\sin\frac{2\pi}{3}\\ \sin\frac{2\pi}{3}&\cos\frac{2\pi}{3}\end{pmatrix},\qquad
S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
```
and their products, under matrix multiplication.

All four describe the same "phenomenon", the symmetries of the triangle, and they're all isomorphic as groups. Yet each suggests different questions and generalizations: permutations generalize to $`S_n`$, presentations to combinatorial group theory, matrices to representation theory, and geometric motions to symmetry groups of other shapes.

A contrasting example, where the structures are *not* isomorphic: the integers modulo 4, $`\mathbb{Z}/4`$, and the Klein four-group $`\mathbb{Z}/2\times\mathbb{Z}/2`$. Both have four elements, both are commutative, and both describe some "four-state" phenomena. But in $`\mathbb{Z}/4`$ there's an element of order 4, and in the Klein group every non-identity element has order 2. If the observations you make only count elements, you can't tell them apart; you need an observation that tests the composition structure.


## Prompt 7

**Zvi:** What does a learner gain by reconstructing a structure rather than memorizing its consequences?

**Claude:**

Several things, all of them durable.

1. **Generative power.** A reconstructed structure produces infinitely many consequences, including ones never seen. Memorized consequences are finite and fixed.
2. **Error detection.** With the structure, the learner can check whether a new claim fits. A student who understands the derivative as a limit can detect that a proposed derivative is wrong by testing a value. A student who memorized a table of derivatives can't check a function not in the table.
3. **Compression and memory.** A structure is much smaller than its consequences. It's easier to remember the rules of multiplication than all products, and the structure survives better in long-term memory because it's connected.
4. **Transfer and analogy.** A structure can be recognized elsewhere. The learner who reconstructed the structure of linear systems sees it in circuits, mechanics and economics.
5. **Robustness to forgetting.** If you forget a consequence, you can regenerate it. If you memorized it, it's gone.
6. **Ability to modify.** Research and engineering often consist of changing a structure: dropping an axiom, adding a dimension, altering a rule. You can only modify what you've reconstructed.
7. **Ownership and confidence.** A learner who has reconstructed a structure knows *why* things are true. This produces a confidence that's grounded, as opposed to the brittle confidence of recall.
8. **Independence from the LLM.** This is especially relevant here. An LLM can supply consequences on demand, so memorizing consequences has lost much of its value. What it can't supply is the learner's own internal structure, which is what allows them to judge the LLM's output.

In short, memorizing consequences gives you answers to the questions you've seen. Reconstructing the structure gives you the ability to answer, check and invent questions you haven't seen.


## Prompt 8

**Zvi:** Why not model the universe as a probability space?

**Claude:**

A probability space is a good model for some aspects of the universe, but it doesn't capture what we want here by itself.

**What a probability space provides.** Kolmogorov's triple $`(\Omega,\mathcal{F},\mathbb{P})`$: a set of outcomes, a $`\sigma`$-algebra of events and a measure assigning probabilities. It models uncertainty: what might happen and how likely it is.

**Why it isn't enough as a model of the universe for learning**
1. **No transformations.** A probability space has outcomes and events, but no notion of *processes* that transform one object into another, or of composition. These are central for mathematics and engineering: functions, operations, proofs, dynamics.
2. **No internal structure of outcomes.** The outcomes $`\omega\in\Omega`$ are typically unstructured points. To say that outcomes are numbers, graphs or programs, and to use their structure, you have to add it on top, as random variables, which map $`\Omega`$ to structured spaces.
3. **Probability is about the learner's uncertainty or about frequency,** not about the structure itself. In Bayesian terms, probability lives in the learner's state of knowledge; in frequentist terms, in repeated experiments. Either way, it's better placed on an edge of the simplex, $`(\mathcal{L},\mathcal{U})`$, than in $`\mathcal{U}`$.
4. **Deterministic mathematics.** That $`2+2=4`$ isn't a probabilistic fact. Much of the universe we teach is deterministic structure.

**When it is the right model.** When the phenomenon is itself random (quantum measurement, thermodynamic fluctuations, genetic drift) or when the question concerns frequencies. Even then, one usually needs both: a structured universe of states and transformations, and probability measures on it (a stochastic process is exactly such a combination).

So I'd use probability as an additional layer on the structural model rather than a replacement for it: structure says what exists and how it composes; probability says how likely or how often.


## Prompt 9

**Zvi:** I think that the main advantage of the categorical approach is that it allows analogies between different behaviors of the universe.

**Claude:**

I agree, and I think this is one of the strongest arguments for the categorical approach in a theory of learning.

**Analogy as structure-preserving mapping.** In category theory, a *functor* maps objects to objects and arrows to arrows, preserving composition. That's precisely what a good analogy does: it maps the elements of one domain to another in a way that preserves relations. Dedre Gentner's structure-mapping theory of analogy, from cognitive science, says much the same: good analogies preserve relational structure, not surface features.

**Examples**
- *Electrical and mechanical systems.* Voltage ↔ force, current ↔ velocity, capacitance ↔ compliance (inverse stiffness), inductance ↔ mass. The equations of an RLC circuit and a mass–spring–damper are the same, so a functor between the two categories of systems exists. Engineers have used this analogy for a century.
- *Heat and diffusion.* The heat equation also describes diffusion of particles, spreading of probability in random walks and option pricing in finance (the Black–Scholes equation transforms into the heat equation).
- *Logic and computation.* The Curry–Howard correspondence: propositions ↔ types, proofs ↔ programs. A deep analogy that's an actual equivalence of structures.

**Why it matters for learning**
- A learner who has reconstructed one structure can transfer it through the analogy, learning the new domain faster.
- Analogies can also mislead: a functor preserves *some* structure, not all. Knowing exactly what is preserved, and what isn't, is the difference between a productive analogy and a confusing one. The categorical language makes this precise.
- LLMs are good at producing analogies, because they've seen many domains, but they don't reliably check which structure the analogy preserves. A learner who thinks categorically can ask: "Is this a functor? What composition does it preserve? Where does it break?"

So the categorical approach turns analogy from a rhetorical device into a mathematical object, a functor, that can be tested.


## Prompt 10

**Zvi:** One of the main tools natural language has is metaphors and metonymies. How do those tools appear in the universe model?

**Claude:**

This is a lovely question, because the two classical figures correspond quite naturally to structures in the categorical model.

**Metaphor: mapping between domains.** A metaphor understands one domain in terms of another: "time is money", "an electric current is a flow of water". In Lakoff and Johnson's analysis, a metaphor is a mapping from a source domain to a target domain that carries inferences across ("you can save time, spend time, waste time"). In the universe model, this is a *functor* (or a partial one) between two structures, as in the previous answer. Its quality is measured by how much composition it preserves.

**Metonymy: association within a domain.** A metonymy refers to something by something closely associated with it within the same domain: "the White House said" (the building for the administration), "she read Shakespeare" (the author for the works). In the universe model, this is a *morphism within one structure*: an arrow from one object to another associated object, often a part–whole or container–contents relation. Following a metonymy is following an arrow.

**Jakobson's two axes.** Roman Jakobson argued that language works along two axes: *selection and substitution* (similarity, which is the metaphoric pole) and *combination and contiguity* (the metonymic pole). He even linked two types of aphasia to the loss of one axis or the other. In categorical terms:
- the metaphoric axis corresponds to maps *between* structures (functors, analogies);
- the metonymic axis corresponds to arrows *within* a structure (composition, adjacency).

**In mathematics and science**
- Metaphor: "a group is a symmetry", "a function is a machine", "the brain is a computer".
- Metonymy: naming a theorem by its key lemma, referring to a matrix by its determinant, or to a graph by its spectrum, using a part or a property to stand for the whole. Interesting cases are those where the stand-in loses information: two graphs with the same spectrum can be different, so "the spectrum" is a lossy metonymy for "the graph".

So natural language's two great figures have mathematical counterparts in the model: metaphor as functor, metonymy as morphism.


## Prompt 11

**Zvi:** What is the relationship between the universe and the learner in our learning model?

**Claude:**

In the model, the universe $`\mathcal{U}`$ is the structure to be learned, and the learner $`\mathcal{L}`$ holds an internal model that tries to reconstruct part of it. Their relationship, the edge $`(\mathcal{L},\mathcal{U})`$, has several aspects.

1. **Access through experiments and observations.** The learner never sees $`\mathcal{U}`$ directly. They probe it: apply a transformation and observe the result, take a measurement, compute an example. Each probe reveals a small piece of the structure.
2. **Reconstruction.** The learner builds an internal structure $`M`$, a model, and a correspondence between $`M`$ and the observed parts of $`\mathcal{U}`$. Ideally this correspondence preserves composition: if the learner predicts the result of doing $`f`$ then $`g`$, it should match what the universe does. In categorical terms, the learner seeks a functor (or a representation) from $`\mathcal{U}`$, or a fragment of it, into $`M`$.
3. **Partiality.** The reconstruction is always partial: the learner models a sub-structure relevant to their questions. Two learners can reconstruct different fragments.
4. **Non-uniqueness.** The same observations are compatible with different internal structures, as we saw with Ptolemy and Newton. The learner chooses among them by further experiments, simplicity and generality.
5. **Feedback loop.** Predictions that fail lead to revision of $`M`$. That's the learning dynamics.
6. **Influence of the learner's priors.** What the learner already has (concepts, intuitions, tools from the discourse) determines which structures they can even consider.

So the learner and the universe aren't symmetric: the universe constrains, the learner constructs. Learning is the construction of an internal structure that mirrors the universe's structure, through limited and indirect access, well enough to predict and act.


## Prompt 12

**Zvi:** This is similar to what Kant said.

**Claude:**

Yes, the resemblance is real, and it's worth spelling out where it holds and where your model departs from Kant.

**Where it's similar**
- Kant distinguished *things in themselves* (noumena), which we can't know directly, from *appearances* (phenomena), which are shaped by our faculties. In your model, the universe $`\mathcal{U}`$ is never accessed directly; the learner knows it only through experiments and observations filtered by their own structure.
- Kant argued that the mind contributes structure to experience: space and time as forms of intuition, and categories of understanding (causality, unity, plurality and others) that organize perceptions into knowledge. In your model, the learner's priors, concepts and tools shape which reconstructions are possible.
- For Kant, knowledge requires both: "Thoughts without content are empty, intuitions without concepts are blind." In the simplex model, learning requires both the universe (content) and the learner's structure (concepts), joined along the edge.

**Where it's different**
1. **Kant's categories are fixed and universal;** your learner's structures are learned and changeable. The learner revises their model in response to failed predictions, which is closer to the evolving frameworks of Kuhn, or to Piaget's developmental account, than to Kant's fixed forms.
2. **Your model includes the discourse.** Kant focuses on the individual mind and experience. The simplex adds a third vertex: the learner's structures come partly from shared language and accumulated knowledge, which is a social and historical element largely absent in Kant (Hegel moved in that direction).
3. **The universe as a mathematical structure.** Kant considered things in themselves unknowable. Your model assumes the universe *is* a mathematical structure, which the learner can partially reconstruct. That's a stronger, more realist assumption, closer to structural realism in the philosophy of science, which holds that science captures the structure of the world even if not its "nature".

So I'd say the model is Kantian in its epistemology (no direct access; the learner's structure shapes knowledge), but post-Kantian in making the learner's structure dynamic and socially supplied, and structurally realist about the universe.
