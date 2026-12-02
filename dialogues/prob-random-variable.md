# Random Variable

*Probability — Random Variable*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you define a random variable? Please use measure
theory notation.

**Claude:**

Let $`(\Omega,\mathcal F,P)`$ be a probability space: a set $`\Omega`$ of outcomes, a $`\sigma`$-algebra $`\mathcal F`$ of events, and a probability measure $`P:\mathcal F\to[0,1]`$. Let $`(E,\mathcal E)`$ be a measurable space (for real random variables, $`E=\mathbb R`$ with its Borel $`\sigma`$-algebra $`\mathcal B(\mathbb R)`$).

**Definition.** A **random variable** is a measurable function $`X:\Omega\to E`$:
```math
X^{-1}(B)=\{\omega\in\Omega:\ X(\omega)\in B\}\in\mathcal F\qquad\text{for every }B\in\mathcal E .
```
For real-valued $`X`$ it suffices to check $`\{X\le t\}\in\mathcal F`$ for all $`t\in\mathbb R`$, since the intervals $`(-\infty,t]`$ generate $`\mathcal B(\mathbb R)`$.

**Its distribution (law)** is the push-forward measure $`P_X=P\circ X^{-1}`$ on $`(E,\mathcal E)`$: $`P_X(B)=P(X\in B)`$. For real $`X`$ it's determined by the CDF $`F_X(t)=P(X\le t)`$.

**Expectation** is the Lebesgue integral $`\mathbb E[X]=\int_\Omega X\,dP=\int_Ex\,dP_X(x)`$, when it exists.

**The point of measurability:** it guarantees that every question of the form "what's the probability that $`X`$ lies in $`B`$?" has an answer. Note that the definition depends on the $`\sigma`$-algebras, not just the sets: with $`\mathcal F`$ too small, even simple functions fail to be random variables.

![Left oval for the sample space with an orange event inside; right a real line with an orange Borel interval; arrows for X and the preimage.](fig/prob-random-variable-p01-1.svg)

*Figure 1. A random variable is a measurable map X: Ω → ℝ: the preimage of every Borel set is an event, so P(X ∈ B) = P(X⁻¹(B)) is defined. Non-measurable sets such as Vitali's, which need the axiom of choice, never arise as such preimages.*


## Prompt 2

**Zvi:** For now, let's assume that $`\Omega=\mathbb{R}`$ with the axiom of choice and $`E=\mathbb{R}`$ without the axiom of choice. I'd like to understand what influence those two assumptions have on random variables.

**Claude:**

An interesting thought experiment. First, a caveat: the axiom of choice is an axiom about the whole universe of sets, so in a single set-theoretic universe you can't have it "on $`\Omega`$" and not "on $`E`$," especially if both are $`\mathbb R`$. The way to make sense of your proposal is to use **two models of set theory**: the full universe (ZFC) for the sample space, and an inner model where choice fails for the value space. A natural candidate for the second is **Solovay's model** (ZF + dependent choice + "every set of reals is Lebesgue measurable"), which exists if an inaccessible cardinal is consistent.

**What changes, and what doesn't**
- **Borel sets and Borel functions are unaffected.** Their definitions use only countable operations and need no choice beyond countable choice. Statements about them are absolute between models (by Shoenfield's absoluteness theorem, which covers a wide class of statements about reals). Every random variable that appears in practice is Borel measurable, so all of probability theory as used in science is the same in both settings.
- **Non-measurable sets disappear on the $`E`$ side.** In ZFC there are subsets of $`\mathbb R`$ (Vitali sets) with no Lebesgue measure. In Solovay's model every set of reals is measurable, so for a random variable $`X`$ with values in $`E`$, $`P(X\in B)`$ would be defined for **every** $`B\subseteq E`$ (with $`\mathcal E`$ the Lebesgue sets). Paradoxes like Banach–Tarski disappear on that side.
- **Some choice is still needed.** In ZF alone, without even countable choice, the reals can be a countable union of countable sets (Feferman–Lévy model), and then Lebesgue measure fails to be countably additive. So "without choice" in practice means "with dependent choice but without full choice."

**The net effect:** your setup enlarges the class of events on the value side (all sets become measurable) without changing any statement about Borel events. The probabilistic content is the same; only pathological sets behave differently.


## Prompt 3

**Zvi:** What about quantum theory? Again, on the sample space we assume $`\mathrm{ZFC}`$, and on the image of the random variable we assume $`\mathrm{ZF}+\neg\mathrm{AC}`$.

**Claude:**

The same logic carries over, with a few points specific to quantum theory.

**The structure.** States are density operators $`\rho`$ on a Hilbert space $`\mathcal H`$; an observable is a self-adjoint operator $`A`$ with spectral measure $`E_A`$; measuring $`A`$ gives a random outcome with distribution $`P(A\in B)=\mathrm{Tr}(\rho E_A(B))`$ for Borel sets $`B\subseteq\mathbb R`$. So the measurement outcome is a real random variable whose law is defined on Borel sets.

**Where choice enters**
- For **separable** Hilbert spaces (all the ones used in physics), orthonormal bases exist by countable constructions (Gram–Schmidt), and the spectral theorem and Gleason's theorem can be proved in ZF + dependent choice.
- For non-separable spaces, the existence of a basis needs Zorn's lemma, i.e. full choice.

**With ZFC on the sample side and ZF + ¬AC (say, Solovay's model) on the outcome side:**
- Outcome probabilities are defined on Borel sets, which are the same in both models, so the **Born-rule predictions are identical**.
- Every set of outcomes would be measurable on the outcome side, so you could ask "what's the probability the outcome lies in an arbitrary set $`B`$?", which ZFC can't always answer for non-measurable $`B`$. Physically, though, no apparatus can test membership in a non-Borel set: detectors report finite-precision intervals.
- No-go theorems (Kochen–Specker, Bell) are statements about finite sets of observables and outcomes, so they don't depend on the axiom of choice at all.

So quantum theory is as insensitive to this choice as classical probability. There have been philosophical arguments linking non-measurable sets to "hidden variables" (Pitowsky's work, for example), but they concern the models behind the theory, not its predictions.


## Prompt 4

**Zvi:** Is there an experiment that can distinguish between the standard model and the one that I proposed, i.e., the axiom of choice holds only on the sample space
$`\Omega`$ of the random variable?

**Claude:**

No, at least not with any experiment of the usual kind, and here's the reason in three steps.

1. **Experiments produce finite data.** Every experiment yields finitely many outcomes, each recorded with finite precision. The events an experiment can test are finite Boolean combinations of intervals, which are Borel sets (in fact, of very low complexity).
2. **Probabilities of Borel events agree in both models.** Statements about Borel sets and their probabilities are absolute between the ZFC universe and Solovay-type models, so both models assign the same probability to every testable event.
3. **The difference lies only in non-Borel events,** like "the outcome belongs to a Vitali set," and no finite procedure can decide membership in such sets.

So the two models are **empirically equivalent**: they make identical predictions for every possible observation, and differ only in what they say about events no experiment can test. In that sense the axiom of choice is like a choice of gauge: it changes the description, not the physics. (A philosopher might add that this makes the question a matter of mathematical convenience: ZFC is convenient for proofs; models where every set is measurable are convenient for probability, since every event has a probability.)


## Prompt 5

**Zvi:** I see now that since Borel sets are constructive and do not use the axiom of choice, having the axiom of choice on $`\Omega`$ does not change the theory.

**Claude:**

Yes, that's the key point. A random variable only ever needs inverse images of **Borel sets** to be events, and the Borel $`\sigma`$-algebra is generated by intervals through countable unions, intersections and complements, with no choice beyond countable choice. Everything probability actually uses (laws, expectations, conditional expectations, limit theorems) is defined through Borel sets and integrals of Borel functions.

The axiom of choice matters only for **constructing** pathological objects: non-measurable sets, non-measurable functions, ultrafilters, bases of non-separable spaces. Having choice on $`\Omega`$ lets such objects exist there, but they never enter the definition of a random variable or of its distribution, so the theory is unchanged.

One refinement: "constructive" is a bit strong. Some basic results do use a weak form of choice: countable additivity of Lebesgue measure needs countable choice, and some limit theorems use dependent choice. Full choice (well-ordering the reals, Zorn's lemma) is never needed. So the precise statement is: **probability theory lives in ZF + dependent choice**, and adding full choice on either side changes nothing observable.
