# The Simplicial Set $`X`$

*The Simplex Model of Learning — The Universe*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** In the model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$, the universe is modeled by

```math
\mathcal{U}=(X,\Sigma,\mathcal{K}),
```

Can an algorithm be regarded as an element of $`X_1`$?

**Claude:**

Yes, in a natural way. Recall the roles: $`X_0`$ is the set of objects (0-simplices), $`X_1`$ the set of morphisms or transformations (1-simplices), each with a source $`d_1(f)\in X_0`$ and a target $`d_0(f)\in X_0`$.

An algorithm transforms an input into an output, so it's naturally a 1-simplex
```math
\mathcal{A}: I\to O,
```
where the objects $`I`$ and $`O`$ are the input and output types: for example, $`I`$ = finite lists of integers and $`O`$ = sorted lists of integers, for a sorting algorithm.

A few refinements:

- **Algorithm or function?** Two different algorithms (merge sort and quicksort) compute the same function. If $`X_1`$ contains *functions*, they're the same 1-simplex. If $`X_1`$ contains *algorithms*, they're different 1-simplices with the same source and target, and the fact that they compute the same function is a higher relation, a 2-dimensional witness between them. Which choice you make depends on what the learner is studying: computability (functions) or complexity and design (algorithms).
- **Composition.** Running algorithm $`\mathcal{A}:I\to M`$ and then $`\mathcal{B}:M\to O`$ gives an algorithm $`I\to O`$. The 2-simplex with edges $`\mathcal{A}`$, $`\mathcal{B}`$ and $`\mathcal{B}\circ\mathcal{A}`$ records this composition.
- **Identity.** The algorithm that returns its input unchanged is the degenerate 1-simplex $`s_0(I)`$.

So algorithms fit very well into $`X_1`$, and the choice between "algorithms" and "functions" is exactly the choice of whether to keep or collapse higher structure.

![Three boxes X0, X1, X2 connected by pairs of grey arrows pointing left (faces) and orange arrows pointing right (degeneracies).](fig/simplex-simplicial-set-p01-1.svg)

*Figure 1. A simplicial set: sets Xₙ of n-dimensional pieces with face maps dᵢ (taking the boundary pieces of a simplex) and degeneracy maps sᵢ (inserting identities). The simplicial structure Σ is these maps and their identities; it is the "grammar" in which the universe's facts are assembled.*


## Prompt 2

**Zvi:** Can an algorithm be regarded as an element of $`X_0`$?

**Claude:**

Also yes, but it plays a different role there.

An element of $`X_0`$ is an object, something that transformations act on. An algorithm becomes an object when we study it rather than run it:

- **Program analysis and verification.** An algorithm is the input to a compiler, an optimizer or a correctness checker. A compiler is a 1-simplex from the object "source program" to the object "machine program". Program transformations such as optimizations, refactorings and proofs of equivalence are morphisms between algorithms.
- **Universal machines.** Turing's universal machine takes the description of another machine as input. The algorithm is data. This is the classic insight that programs and data are interchangeable.
- **Complexity theory.** We compare algorithms by their running time and space, treating them as objects in a space with an order ("faster than").

**The two views together.** In many structures the same thing appears at two levels:
- as a morphism $`\mathcal{A}\in X_1`$, when we use it;
- as an object $`\ulcorner\mathcal{A}\urcorner\in X_0`$, when we reason about it.

In category theory this is captured by *internal homs* or exponential objects: in a cartesian closed category, morphisms $`I\to O`$ correspond to points of an object $`O^I`$. Functional programming languages work exactly like this: functions are values that can be passed to other functions. Logic has the same phenomenon through Gödel numbering, where proofs become numbers, which is how self-reference enters arithmetic.

For learning, moving an algorithm from $`X_1`$ to $`X_0`$ is a step up in abstraction: from using a tool to understanding it as an object of study.


## Prompt 3

**Zvi:** Can we have an $`X_{-1}`$? Can we have $`X_{-2},\dots,X_{-n}`$?

**Claude:**

Yes to $`X_{-1}`$, and in a sense yes to further negative levels, though they're not part of ordinary simplicial sets.

**$`X_{-1}`$: augmented simplicial sets.** An augmented simplicial set adds a set $`X_{-1}`$ and a map $`d_0:X_0\to X_{-1}`$ compatible with the face maps from $`X_1`$. Intuitively, $`X_{-1}`$ is the "empty simplex" level, sitting below the objects. Common uses:
- $`X_{-1}`$ as a set of *contexts* or *components*: each object belongs to one context. In a universe with several disconnected theories, $`X_{-1}`$ could label which theory an object belongs to.
- In topology and algebra, augmentation is used to define reduced homology and in constructions like the bar resolution, where $`X_{-1}`$ is the thing being resolved.

**Further negative levels: $`(-1)`$- and $`(-2)`$-categories.** In higher category theory there's a well-known "negative thinking" pattern (described by Baez and Shulman):
- A 0-category is a set.
- A $`(-1)`$-category is a truth value: either empty (false) or a single point (true).
- A $`(-2)`$-category is trivial: just a single point, "necessarily true".

Read in the other direction, each level of a higher category is a structure of "ways two things at the level below can be related":
- given two objects, the morphisms between them form a set (a 0-category);
- given two parallel morphisms, the question "are they equal?" is a truth value (a $`(-1)`$-category) in a 1-category;
- given two truth values, whether they're "equal as truths" is trivial.

So negative levels measure "less structure than a set": propositions, then triviality.

**In the learning model,** this suggests a nice interpretation: $`X_{-1}`$ could be the level of *propositions*, true or false statements about the universe, and $`X_{-2}`$ the level of logical necessity. Learning that something is true would be a $`(-1)`$-level fact; learning how two objects are related, a 0-level structure; learning how relations compose, the 1-level structure; and so on. Below $`-2`$ the hierarchy stops: there's nothing less than "trivially true".


## Prompt 4

**Zvi:** Can an experiment be represented by a morphism, or does it sometimes require a higher-dimensional simplex?

**Claude:**

Both, depending on what the experiment does.

**An experiment as a morphism.** The simplest view: an experiment takes a prepared state and produces an outcome, so it's a 1-simplex
```math
E:\text{prepared system}\to\text{measured outcome}.
```
For example, dropping a ball from a height $`h`$ (the object "ball at rest at height $`h`$") and recording its arrival time (the object "measurement record").

**When higher simplices are needed**
1. **Comparison of two routes.** Many experiments test whether two ways of getting from $`A`$ to $`C`$ agree: a theoretical prediction ($`A\to B\to C`$ via a model) and a direct measurement ($`A\to C`$). The experiment's real content is the comparison, a 2-simplex whose boundary consists of the two paths. If they agree, the triangle "fills"; if they don't, the experiment has shown that no filler exists, that is, the model is wrong.
2. **Controls.** An experiment with a control group compares two paths (treatment and control) from the same initial population to outcomes: again a 2-dimensional relation.
3. **Interference experiments.** In the double-slit experiment, the outcome depends on two paths *together*; you can't decompose it into two separate morphisms. The result is a property of the pair, which suggests a higher-dimensional object.
4. **Repetition and consistency.** Repeating an experiment and checking that results agree is a relation between morphisms, which is also 2-dimensional.
5. **Multi-factor experiments.** If three factors must be varied jointly because their effects don't decompose pairwise, the experiment probes a 3-dimensional relation.

So a single measurement is a morphism, but the *logic* of experiments, testing whether two routes commute, is naturally 2-dimensional: an experiment checks whether a horn can be filled.


## Prompt 5

**Zvi:** Can a mathematical proof be regarded as a transformation between mathematical structures or propositions?

**Claude:**

Yes, and there are two standard ways to see it.

**Proofs as morphisms between propositions.** In a category whose objects are propositions, a morphism $`P\to Q`$ is a proof of $`Q`$ from $`P`$. Composition is chaining proofs: from $`P\Rightarrow Q`$ and $`Q\Rightarrow R`$ we get $`P\Rightarrow R`$. The identity is the trivial proof $`P\Rightarrow P`$. This category is studied in categorical logic; when we care only whether a proof exists, it collapses to a preorder (an implication order).

**Proofs as programs (Curry–Howard).** Under the Curry–Howard correspondence, propositions are types and proofs are programs: a proof of $`P\Rightarrow Q`$ is a function that turns evidence for $`P`$ into evidence for $`Q`$. Here proofs really are transformations, and composition of proofs is composition of functions. Proof assistants like Lean are built on this: a Lean proof is a term of a type.

**Proofs between structures.** Many proofs construct maps between mathematical structures: a proof that two groups are isomorphic exhibits an isomorphism; a proof of a classification theorem gives a correspondence between two classes of objects.

**Higher structure.** Different proofs of the same implication are different morphisms $`P\to Q`$. Whether they're "the same proof" is a 2-dimensional question. In homotopy type theory, proofs of equalities form spaces, and there can be nontrivial paths between proofs, so the higher simplices of your model have direct counterparts there.

For learning, this view is useful: understanding a proof means understanding it as a transformation, what it takes in, what it produces, and how it composes with other proofs, rather than as a sequence of lines to be checked.


## Prompt 6

**Zvi:** What about induction? How does induction appear in the universe model?

**Claude:**

Induction appears in the universe model in at least three ways.

**1. As a structural property of $`\mathbb{N}`$: initiality.** The natural numbers can be characterized as the *initial algebra* for the structure "a point and a successor map": an object $`\mathbb{N}`$ with $`0:1\to\mathbb{N}`$ and $`S:\mathbb{N}\to\mathbb{N}`$, such that for any other object $`A`$ with $`a:1\to A`$ and $`f:A\to A`$ there is a *unique* morphism $`h:\mathbb{N}\to A`$ with
```math
h(0)=a,\qquad h(S(n))=f(h(n)).
```
This is definition by recursion. Proof by induction is the special case where $`A`$ is the subset of numbers satisfying a property: uniqueness of $`h`$ forces the subset to be all of $`\mathbb{N}`$. So induction is a universal property, a statement about morphisms out of $`\mathbb{N}`$, which is exactly the language of the model.

**2. As a pattern of composition.** An induction proof builds an infinite chain of morphisms
```math
P(0)\to P(1)\to P(2)\to\cdots,
```
from a base case and one step $`P(n)\to P(n+1)`$, composed repeatedly. The induction principle asserts that this chain, specified by finitely much data, covers every $`n`$.

**3. As a horn-filling principle.** In the simplicial picture, the step $`P(n)\to P(n+1)`$ and the composites form a sequence of 2-simplices, each obtained by filling an inner horn. Induction guarantees that the whole infinite diagram exists: it's a coherence condition on infinitely many compositions.

**In learning,** there's also induction in the empirical sense: generalizing from examples to a rule. This is how a learner reconstructs $`X`$ from finite observations. Mathematical induction is the rare case where the generalization from finitely many steps to all cases is *guaranteed*, because of the structure of $`\mathbb{N}`$. Empirical induction has no such guarantee, which is Hume's problem. The model can express both: mathematical induction as a property of the universe's structure, and empirical induction as the learner's process of reconstruction.


## Prompt 7

**Zvi:** If a learner knows the objects of a theory but not the transformations, can we say that the learner knows part of $`X_0`$ but not $`X_1`$?

**Claude:**

Yes, that's a precise way to describe a common stage of learning, with one refinement.

Saying the learner knows part of $`X_0`$ but not $`X_1`$ means they can name and recognize the objects of the theory, but not how they relate or transform. Typical examples:
- A student knows what matrices are but not what matrix multiplication *means* as composition of linear maps.
- A student knows the names of chemical compounds but not the reactions between them.
- A programmer knows the data types but not the functions that operate on them.

**The refinement.** Strictly, knowing an object in a structure involves knowing something about its morphisms. In category theory, the Yoneda lemma says an object is determined (up to isomorphism) by its relationships to all other objects, that is, by the morphisms into or out of it. So a learner who knows *only* the objects, with no transformations at all, has a thin kind of knowledge: names without behavior. They know $`X_0`$ as a set of labels, not as objects of the structure.

**Levels of knowledge**
1. Knowing $`X_0`$ as labels: vocabulary.
2. Knowing some of $`X_1`$: how objects are related.
3. Knowing composition, part of $`X_2`$: how relations combine.
4. Knowing higher coherence: why different compositions agree.

This gives a nice diagnostic: ask a student not "what is a group?" but "what are the maps between groups, and what do they preserve?" A student who can answer the first but not the second knows $`X_0`$ but not $`X_1`$.


## Prompt 8

**Zvi:** Can the dimension of the reconstructed structure serve as a notion of depth of understanding?

**Claude:**

It's an attractive idea, and I think it captures something real, with a few cautions.

**Why it's attractive.** Reconstructing higher-dimensional structure corresponds to deeper levels of understanding:
- **Dimension 0:** knowing the objects (vocabulary).
- **Dimension 1:** knowing the transformations (how things change).
- **Dimension 2:** knowing composition and commutativity (which routes give the same result: "doing $`f`$ then $`g`$ equals doing $`h`$").
- **Dimension 3 and above:** knowing coherence (why different ways of proving that two routes agree are themselves compatible). This is the level at which mathematicians understand, for example, why associativity of composition makes all bracketings equivalent.

A student who can verify that a diagram commutes understands more than one who knows the individual maps; a student who knows why two proofs of commutativity are equivalent understands more still. This matches the intuition that understanding is about relations among relations.

**Cautions**
1. **Dimension isn't the only axis.** Breadth (how many objects and transformations the learner knows) and accuracy (whether the reconstructed simplices actually exist in the universe) matter too. A learner can build a high-dimensional but wrong structure.
2. **Higher dimensions aren't always present.** In many structures, everything above dimension 2 is trivial: in an ordinary category viewed as a simplicial set (its nerve), all higher simplices are determined by the 1- and 2-dimensional data. In such a universe, understanding stops being "deeper" after dimension 2.
3. **Measurement.** To use it as a measure, you'd need a way to determine what a learner has reconstructed. Questions such as "do these two paths agree, and why?" probe dimension 2; "are these two explanations of why they agree compatible?" probe dimension 3.

**A possible formal version.** Define the depth of understanding as the largest $`n`$ such that the learner's reconstruction agrees with the universe on all simplices up to dimension $`n`$ within the relevant fragment. Equivalently, the learner's model is a good approximation of the *$`n`$-skeleton* of the universe. This links depth of understanding to a standard notion in topology: skeleta and truncations.
