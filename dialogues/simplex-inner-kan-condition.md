# The Inner Kan Condition $`\mathcal{K}`$

*The Simplex Model of Learning — The Universe*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Why does filling a two-dimensional inner horn correspond to composition?

**Claude:**

Because the inner horn of dimension two is exactly the shape of "two composable arrows waiting for their composite".

**The horn.** The 2-simplex $`\Delta^2`$ has vertices $`0,1,2`$ and edges $`0\to1`$, $`1\to2`$ and $`0\to2`$. The horn $`\Lambda^2_1`$ is $`\Delta^2`$ with the face opposite vertex 1 removed, together with the interior. What remains is the two edges meeting at vertex 1:
```math
0\xrightarrow{\ f\ }1\xrightarrow{\ g\ }2 .
```
It's called *inner* because the missing vertex, 1, is neither the first nor the last.

**A map $`\Lambda^2_1\to X`$** picks out objects $`A,B,C`$ and morphisms $`f:A\to B`$, $`g:B\to C`$: a composable pair.

**Filling it** means extending to $`\Delta^2\to X`$, that is, finding a 2-simplex $`\sigma\in X_2`$ with
```math
d_2\sigma=f,\qquad d_0\sigma=g .
```
The remaining face $`h=d_1\sigma:A\to C`$ is the new edge, and $`\sigma`$ is a witness that "$`h`$ is a composite of $`f`$ and $`g`$".

**Why inner and not outer.** The outer horns $`\Lambda^2_0`$ (edges $`0\to1`$ and $`0\to2`$) and $`\Lambda^2_2`$ (edges $`0\to2`$ and $`1\to2`$) ask for a different thing: given $`f:A\to B`$ and $`h:A\to C`$, find $`g`$ with $`g\circ f=h`$. Filling outer horns amounts to dividing, or inverting, morphisms. Requiring all horns to fill gives a Kan complex, an $`\infty`$-groupoid in which every morphism is invertible. Requiring only inner horns gives a quasi-category, where composition exists but inverses need not. That's the right setting for transformations that are irreversible, which is the typical case in learning and in physics.

**Higher inner horns.** Filling $`\Lambda^3_1`$ and $`\Lambda^3_2`$ provides associativity, up to higher simplices: given composites for $`(f,g)`$, $`(g,k)`$ and $`(f,\,k\circ g)`$, there's a composite for $`(g\circ f,\,k)`$ that agrees. So the whole tower of inner horn conditions encodes "composition is defined and coherent".

![Three triangles: an open horn with edges f and g and a dashed question-mark edge, and two filled triangles with different third edges h and h-prime.](fig/simplex-inner-kan-condition-p01-1.svg)

*Figure 1. Filling an inner horn. Given f: A → B and g: B → C, the inner Kan condition guarantees a 2-simplex whose third edge is a composite of g and f. Different fillers h and h′ are allowed, and they are equivalent rather than equal; prompt 4 reads them as competing theories that compose the same observations.*


## Prompt 2

**Zvi:** Why is the filler not required to be unique?

**Claude:**

Because in many natural structures, composition is only determined up to equivalence, and insisting on a unique filler would exclude them, or force us to make arbitrary choices.

**Where uniqueness holds.** If every inner horn has a *unique* filler, the simplicial set is the nerve of an ordinary category: composition is a function $`(f,g)\mapsto g\circ f`$, and higher simplices carry no extra information. So uniqueness is a special case, not the general situation.

**Where uniqueness fails naturally**
1. **Paths in a space.** Given a path from $`a`$ to $`b`$ and one from $`b`$ to $`c`$, there are infinitely many ways to make a path from $`a`$ to $`c`$ out of them: concatenation at different speeds, smoothed versions and so on. None is canonical. All are homotopic, but they're not equal.
2. **Proofs.** Given a proof of $`P\Rightarrow Q`$ and a proof of $`Q\Rightarrow R`$, there are many ways to produce a proof of $`P\Rightarrow R`$, depending on how you combine them, simplify and inline lemmas.
3. **Processes in engineering.** Combining two manufacturing steps can be done in different ways that produce equivalent results.

**What replaces uniqueness.** In a quasi-category, the space of all fillers for a given inner horn is *contractible* (a theorem of Joyal). That means any two fillers are connected by a higher simplex, any two such connections are connected, and so on. So composition is unique *up to a contractible space of choices*, which is as good as unique for all structural purposes, without requiring an arbitrary choice.

**For learning,** this is attractive. A learner who composes two transformations in their own way, not the textbook's, isn't wrong, provided their composite is equivalent to the standard one. The model permits multiple correct routes, and treats "equivalence of solutions" as a structure to be understood, not an annoyance.


## Prompt 3

**Zvi:** Can you provide a simple example with full details? I'd like to see different fillers. Basically the example has to provide two different compositions and fillers.

**Claude:**

Here are two examples, one geometric and one combinatorial, each with two different fillers of the same inner horn.

### Example 1: paths in the plane

Work in the singular simplicial set of $`\mathbb{R}^2`$: 0-simplices are points, 1-simplices are continuous paths $`[0,1]\to\mathbb{R}^2`$, and 2-simplices are continuous maps from the standard triangle $`\Delta^2`$ to $`\mathbb{R}^2`$.

**The horn.** Let $`a=(0,0)`$, $`b=(1,0)`$, $`c=(1,1)`$, and
```math
f(t)=(t,0)\ \ (a\to b),\qquad g(t)=(1,t)\ \ (b\to c).
```

**Filler 1: the straight diagonal.** Write points of $`\Delta^2`$ in barycentric coordinates $`(u_0,u_1,u_2)`$ with $`u_i\ge0`$, $`\sum u_i=1`$, and define the affine map
```math
\sigma_1(u_0,u_1,u_2)=u_0\,a+u_1\,b+u_2\,c=(u_1+u_2,\ u_2).
```
Its faces:
- $`d_2\sigma_1`$ (set $`u_2=0`$, so $`u_1=t`$): $`(t,0)=f(t)`$;
- $`d_0\sigma_1`$ (set $`u_0=0`$, so $`u_2=t`$): $`(1,t)=g(t)`$;
- $`d_1\sigma_1`$ (set $`u_1=0`$, so $`u_2=t`$): $`h_1(t)=(t,t)`$, the straight diagonal from $`a`$ to $`c`$.

So $`\sigma_1`$ fills the horn, and its composite is the diagonal $`h_1`$.

**Filler 2: the corner path.** Let $`h_2`$ be the concatenation, "first $`f`$ at double speed, then $`g`$ at double speed":
```math
h_2(t)=\begin{cases}(2t,0)&0\le t\le\tfrac12,\\ (1,2t-1)&\tfrac12\le t\le1.\end{cases}
```
To build a 2-simplex $`\sigma_2`$ with faces $`f`$, $`g`$ and $`h_2`$, note that the triangle's boundary is a closed loop, $`f`$, then $`g`$, then $`h_2`$ backwards, which runs along the two legs of the right angle and back. This loop is null-homotopic in $`\mathbb{R}^2`$, since the plane is contractible, so it extends to a map of the whole triangle. Explicitly, $`\sigma_2`$ can be obtained by straight-line interpolation in $`\mathbb{R}^2`$ between the boundary values, using radial coordinates centered at the barycenter of $`\Delta^2`$.

**Two composites, two fillers.** $`h_1\ne h_2`$ as paths, so the horn has two different fillers with two different third edges. They're related by a 3-simplex, or more simply by a homotopy $`H(s,t)=(1-s)h_1(t)+s\,h_2(t)`$ between $`h_1`$ and $`h_2`$ fixing the endpoints. Equivalent but not equal.

### Example 2: a small combinatorial model

Let $`X_0=\{A,B,C\}`$, with non-identity 1-simplices $`f:A\to B`$, $`g:B\to C`$ and two arrows $`h,h':A\to C`$. Let $`X_2`$ contain:
- $`\sigma`$ with faces $`(d_2,d_0,d_1)=(f,g,h)`$,
- $`\sigma'`$ with faces $`(f,g,h')`$,
- $`\tau`$ with faces $`(h,\mathrm{id}_C,h')`$, witnessing that $`h'`$ is equivalent to $`h`$,

together with the degenerate simplices and the 3-simplex needed to make $`\sigma`$, $`\sigma'`$ and $`\tau`$ compatible. Then the horn $`(f,g)`$ has two fillers, $`\sigma`$ and $`\sigma'`$, with different composites $`h`$ and $`h'`$, and the structure knows they're equivalent through $`\tau`$.

In a real quasi-category the higher simplices are what make "$`h`$ and $`h'`$ are both valid composites" a precise and coherent statement.


## Prompt 4

**Zvi:** This allows us to have a different theory, for example, Aristotle's, Newton's, and Einstein's physics. All of them explained the motion of planets but each predicted a different path.

**Claude:**

That's an appealing reading, but I think the model treats those three theories differently from different fillers, and the difference is instructive.

**What different fillers mean.** In a quasi-category, different fillers of the same horn are *equivalent*: their composites are connected by higher simplices. They're different descriptions of the same composite, all "correct". So different fillers don't make different predictions; they're different ways of saying the same thing.

**What Aristotle, Newton and Einstein are.** These theories make *different* predictions. Newtonian mechanics and general relativity disagree on the precession of Mercury's perihelion (by 43 arcseconds per century) and on the bending of light. Aristotle's physics disagrees with both on falling bodies. If all three were fillers in one quasi-category, their predicted composites would be equivalent, which they're not.

**Where they do belong in the model.** I'd suggest:
1. **Different reconstructions $`M_{\text{Ar}}`$, $`M_{\text{N}}`$, $`M_{\text{E}}`$ by different learners**, or by the scientific community at different times, each attempting to match the universe $`\mathcal{U}`$. They fill horns differently, and experiment decides which filling matches $`\mathcal{U}`$. Mercury's orbit is a horn that Newton fills one way and Einstein another, and only one agrees with observation.
2. **Approximate agreement.** Newton and Einstein agree in the limit of low velocities and weak fields. In the model, that's a statement that their fillers are equivalent *on a sub-structure* (the low-speed fragment of the universe) but not globally. That's a precise and useful way to describe correspondence between theories.

**Where your intuition does fit.** Within a single correct theory, there are equivalent but different ways of computing the same motion, such as Newtonian, Lagrangian and Hamiltonian formulations of classical mechanics. These are genuinely like different fillers: different routes, same composite, connected by higher structure (the Legendre transform relates the Lagrangian and Hamiltonian formulations).

So: equivalent formulations of one theory correspond to different fillers; competing theories correspond to different reconstructions, of which at most one matches the universe in a given regime.


## Prompt 5

**Zvi:** Is looking at all possible fillers, together with the correct probabilities on the fillers, equivalent to the Feynman path integral?

**Claude:**

It's a suggestive analogy, but I don't think they're equivalent, and the differences point in opposite directions.

**What the path integral does.** In Feynman's formulation of quantum mechanics, the amplitude to go from $`x_a`$ at time $`t_a`$ to $`x_b`$ at time $`t_b`$ is
```math
K(b,a)=\int \mathcal{D}[x(t)]\ e^{iS[x]/\hbar},
```
a sum over *all* paths with fixed endpoints, weighted by a complex phase determined by the classical action $`S`$. Two crucial features:
1. **The weights are complex amplitudes, not probabilities.** Paths interfere: contributions can cancel. Probabilities come only at the end, as $`|K|^2`$.
2. **Different paths matter.** The result depends on the whole collection of paths and their phases; that's where quantum effects come from. Near the classical limit, paths near the stationary-action path dominate.

**What the space of fillers is.** In a quasi-category, the space of fillers for an inner horn is contractible: all fillers are equivalent, and there's no information in *which* filler you choose. Summing over them with weights would carry no new information.

**So the two are almost opposite.** In the path integral, the variety of paths is the physics; in a quasi-category, the variety of fillers is structurally trivial.

**Where the analogy can be made to work**
1. **Brownian motion and the Feynman–Kac formula.** If the weights are real and positive, the sum over paths is a genuine probability measure, the Wiener measure. "All paths with probabilities" then describes diffusion, and Feynman–Kac connects such path sums to solutions of the heat equation. That's a real case of "all fillers with probabilities", for paths in a space, but the paths aren't equivalent here: different paths are different outcomes.
2. **A non-contractible space of fillers.** If the universe structure isn't a quasi-category (composites genuinely differ), one can imagine weighting the different composites. That's closer to a statistical model of competing explanations, like Bayesian model averaging, than to the path integral.
3. **Topological quantum field theory.** In TQFTs, path integrals become functors on categories of cobordisms, where higher categorical structure is essential. That's the most serious mathematical connection between path integrals and higher categories, but it's a different construction from summing over horn fillers.

So: suggestive, with real mathematical connections through TQFT and Feynman–Kac, but the sum over fillers of a quasi-category isn't the path integral.


## Prompt 6

**Zvi:** How should several different proofs of the same theorem be represented?

**Claude:**

Different proofs of the same theorem are naturally different morphisms with the same boundary, and the relations between them are higher simplices.

**Level 1: proofs as morphisms.** A theorem "$`H\Rightarrow C`$" (hypothesis to conclusion) is a pair of objects, and each proof is a 1-simplex $`p:H\to C`$. Two proofs $`p`$ and $`q`$ are *parallel* morphisms.

**Level 2: relations between proofs.** We can ask whether $`p`$ and $`q`$ are "the same proof" in some sense, for example if one is obtained from the other by reordering independent steps or by inlining a lemma. Such a transformation is a 2-dimensional relation between $`p`$ and $`q`$. In proof theory, normalization (cut elimination) gives one: two proofs are equivalent if they reduce to the same normal form.

**Level 3 and beyond.** Two different ways of showing that $`p`$ and $`q`$ are equivalent can themselves be compared, and so on.

**Examples**
- The *Pythagorean theorem* has hundreds of proofs: algebraic, by dissection, by similarity. Some are trivially related (rearrangements of the same dissection); others are genuinely different (one uses similar triangles, another areas).
- The *fundamental theorem of algebra* has proofs via complex analysis (Liouville's theorem), topology (winding numbers) and algebra (Galois theory plus the intermediate value theorem). These seem fundamentally different, and it's unclear whether any natural 2-dimensional relation connects them.

**Two policies**
1. **Proof-irrelevance:** all proofs of the same statement are identified. This collapses the structure to a preorder: we care only *that* $`H\Rightarrow C`$. Classical mathematics often does this.
2. **Proof-relevance:** different proofs are different objects. Constructive mathematics and homotopy type theory do this, and it's the right choice when proofs carry content, for example when a proof contains an algorithm.

For learning, proof-relevance is closer to reality: understanding several proofs of a theorem, and how they relate, is deeper understanding than knowing that it's true. And the question "is this new proof really different?" is a 2-dimensional question that students can explore.


## Prompt 7

**Zvi:** Can two algorithms computing the same function be different morphisms connected by higher structure?

**Claude:**

Yes, that's a natural example of higher structure.

**Level 1.** Two algorithms $`\mathcal{A},\mathcal{B}:I\to O`$ computing the same function are parallel morphisms. If we keep algorithms distinct (rather than identifying them with the functions they compute), they're different 1-simplices.

**Level 2.** A 2-dimensional relation between them is a *witness of equivalence*: a proof that $`\mathcal{A}(x)=\mathcal{B}(x)`$ for all $`x`$, or a sequence of program transformations turning $`\mathcal{A}`$ into $`\mathcal{B}`$. Examples:
- Merge sort and quicksort: both sort; the witness is a proof that each outputs the unique sorted permutation of the input.
- A recursive and an iterative Fibonacci: related by a standard transformation (adding an accumulator), a 2-cell.
- Compiler optimizations: each optimization step is a 2-cell between the program before and after, and compiler correctness proofs (as in the CompCert project) construct these witnesses formally.

**Level 3.** Two different equivalence proofs between $`\mathcal{A}`$ and $`\mathcal{B}`$ can be compared.

**What's preserved and what isn't.** The 2-cell says the algorithms agree on *outputs*, but they can differ in time complexity, memory use, stability (whether equal elements keep their order), parallelizability and numerical behavior. This shows why it's useful to keep the 1-level distinction: the "same function" can have very different costs. Complexity theory lives precisely in the gap between algorithms and functions.

**In the learning model,** this gives a nice account of programming knowledge: a beginner knows functions, $`X_1`$ modulo equivalence; an expert knows algorithms, $`X_1`$ with higher structure, and can reason about which equivalent algorithm to use and why.


## Prompt 8

**Zvi:** Can conservation laws, symmetries, or logical consistency be interpreted as restrictions on admissible morphisms and simplices?

**Claude:**

Yes, all three fit naturally as restrictions on which morphisms and simplices exist.

**Conservation laws.** A conservation law says that some quantity $`Q`$ is the same before and after any admissible process. In the model: each object $`A`$ has a value $`Q(A)`$, and a morphism $`f:A\to B`$ is admissible only if $`Q(A)=Q(B)`$. Composition preserves this automatically. So conservation laws carve out a sub-structure. A perpetual motion machine is a proposed morphism that violates energy conservation, and the model says such a 1-simplex doesn't exist.

More generally, a conserved quantity is a *functor* from the universe to a simple structure (a set of values with only identity morphisms): it maps every admissible process to an identity.

**Symmetries.** A symmetry is a transformation of the whole universe structure, mapping objects to objects and morphisms to morphisms, preserving composition: an automorphism of $`X`$. Noether's theorem connects continuous symmetries of a physical system with conservation laws, so the two kinds of restriction are related. Symmetries also restrict which morphisms exist: if the universe is rotation-invariant and a process $`A\to B`$ exists, then the rotated process must exist as well.

**Logical consistency.** Consistency excludes certain morphisms entirely: there's no morphism from "true" to "false". In a category of propositions, this is the requirement that the initial and terminal objects are not isomorphic. More locally, consistency means that compositions agree: if two routes give different results, and the results are distinct objects that can't both hold, the structure is inconsistent.

**Higher restrictions.** Some constraints restrict 2-simplices directly: requiring that certain diagrams commute (that two composites are equal) is a condition on which triangles exist. Gauge consistency, path-independence of work in a conservative field and integrability conditions in differential equations all have this form.

So the model handles laws of nature as restrictions on admissible simplices: conservation laws restrict 1-simplices, commutativity conditions restrict 2-simplices, and symmetries act on the whole structure.


## Prompt 9

**Zvi:** What kinds of constraints require higher-dimensional structure rather than pairwise relations alone?

**Claude:**

Constraints that involve three or more elements *jointly*, and that can't be reduced to conditions on pairs, require higher-dimensional structure. Some examples:

**1. Commutativity of diagrams.** "Doing $`f`$ then $`g`$ is the same as doing $`h`$" involves three morphisms at once: a 2-simplex. No condition on pairs of morphisms expresses it.

**2. The Borromean rings.** Three rings linked so that no two are linked, yet the three together can't be separated. Every pairwise relation is "unlinked"; the linking is a genuinely three-way property, detected by higher invariants (Milnor's triple linking number) rather than pairwise linking numbers.

**3. Associativity and coherence.** For three composable morphisms, associativity relates two composites, a 3-simplex condition. For four, the different bracketings form a pentagon (Mac Lane's pentagon identity), which involves still higher structure.

**4. Cocycle conditions.** Gluing local data, such as charts of a manifold or transition functions of a bundle, requires that on triple overlaps the transitions compose consistently: $`g_{ij}g_{jk}=g_{ik}`$. This condition lives on triples, a 2-dimensional constraint.

**5. Quantum contextuality.** In the Kochen–Specker theorem, measurements can be assigned values consistently on every small set of compatible observables (local, pairwise consistency) but not globally. Abramsky and Brandenburger formalized this as the non-existence of a global section of a presheaf, a higher, sheaf-theoretic phenomenon.

**6. Many-body interactions.** Three-body forces in nuclear physics, or chemical reactions requiring three species to meet, can't be written as sums of pairwise interactions.

**7. Social and voting paradoxes.** In Condorcet's paradox, each pairwise majority preference is consistent, but together they form a cycle (A beats B, B beats C, C beats A), so no consistent global ranking exists. The obstruction is a property of the triple.

**8. Triangles in graphs.** Whether three people are mutual friends depends on all three edges; counting triangles is a 2-dimensional quantity, as the book's graph chapter explores with $`\mathrm{Tr}(A^3)`$.

The general pattern: **pairwise consistency doesn't imply global consistency**, and the gap is measured by higher-dimensional structure. Cohomology is the mathematical tool that measures exactly this gap.
