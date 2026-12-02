# Apply

*Bloom's Taxonomy — Translating the Taxonomy into Our Learning Model*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the difference between applying and understanding in Bloom's taxonomy?

**Claude:**

In the revised Bloom's taxonomy (Anderson and Krathwohl), **understanding** means constructing meaning: being able to explain, summarize, classify, compare and give examples. **Applying** means carrying out or using a procedure in a given situation: executing a known method on a familiar task, or implementing it on an unfamiliar one.

**The key differences**
- **Direction.** Understanding is mostly receptive and explanatory: the learner can say what something means. Applying is productive: the learner uses it to get a result.
- **Evidence.** Understanding is shown by explanations ("why does the chain rule have that form?"); applying is shown by performance ("compute the derivative of $`\sin(x^2)`$").
- **Possible dissociation.** One can apply without understanding (running a procedure mechanically, as students often do with algorithms they memorized) and understand without being able to apply (explaining an idea but making errors in execution).

**An example.** A student who understands the Pythagorean theorem can explain what it says and why it's true, perhaps with a dissection proof. A student who applies it can compute the distance between two points in the plane, or recognize that a ladder problem is a right-triangle problem. The second step, *recognizing* when to apply, is where much difficulty lies: it requires mapping a new situation onto the known structure.

**In the simplex model,** understanding is a change in the learner's reconstruction $`\widehat{\mathcal{U}}_L`$; applying is using that reconstruction to act on a new case, along the edge $`(\mathcal{L},\mathcal{U})`$ (solving a real problem) or $`(\mathcal{L},\mathcal{D})`$ (solving an exercise). Application tests whether the reconstruction works outside the examples it was built from.

![A six-level pyramid with the level "apply" highlighted in orange and a note beside it.](fig/bloom-apply-p01-1.svg)

*Figure 1. Bloom's revised taxonomy (remember, understand, apply, analyze, evaluate, create), with the level discussed in this dialogue highlighted and the reading of it proposed in the user's prompts.*


## Prompt 2

**Zvi:** Are induction and deduction the methods to demonstrate applying?

**Claude:**

They're two of the main ways, but I'd put it a bit differently: deduction is the core of applying, and induction is closer to understanding.

**Deduction and applying.** Applying usually means taking a general rule and using it on a particular case: from "for all right triangles, $`a^2+b^2=c^2`$" to "this triangle, with legs 3 and 4, has hypotenuse 5". That's deduction, reasoning from general to particular. Executing an algorithm is also deductive: each step follows from the rules.

**Induction and understanding.** Induction (empirical generalization) goes the other way: from particular cases to a general rule. A learner who sees many examples and extracts the pattern is *constructing understanding*, not applying. So induction belongs more naturally to the understanding stage, or to creation when the pattern is new.

**Mathematical induction is a special case.** Proof by mathematical induction is deductive, despite its name: it applies a general principle (the induction axiom) to a particular property. Using it is a clear case of applying a method.

**Other modes of applying**
- **Abduction:** inferring the best explanation. Diagnosis (medical, mechanical, debugging) applies knowledge by finding which known cause explains the observed symptoms.
- **Analogy:** applying a structure from one domain to another.
- **Procedural application:** carrying out a skill, such as integrating by parts or writing a loop, which may not feel like reasoning at all.

So I'd say deduction is the paradigm of applying, abduction and analogy are important extensions, and induction mainly feeds understanding.


## Prompt 3

**Zvi:** In general, the highest level of application is analogy. Analogies capture deduction, induction, and the transfer of knowledge from one area to another.

**Claude:**

That's a strong claim, and I think it's largely right, with a qualification about what "captures" means.

**Why analogy is a high form of application.** Applying within a domain uses a known rule on a new instance of the same kind. Analogy applies a *structure* to a domain where it wasn't known to apply, which requires recognizing the structure behind the surface. Gentner's structure-mapping theory makes this precise: a good analogy maps relations, not surface features. It's a harder and more creative application than using a formula.

**How analogy relates to deduction and induction**
- *Deduction within analogy:* once the mapping is established, conclusions in the source domain translate to conclusions in the target. If the electrical–mechanical analogy holds, results about circuits become results about springs and masses.
- *Induction within analogy:* finding an analogy often starts from noticing similar patterns in examples from two domains, an inductive step.
- *Transfer:* analogy is the main mechanism of transfer of knowledge between areas, which psychology has found to be difficult and rare without explicit prompting.

**The qualification.** Analogy doesn't *replace* deduction and induction; it combines them and adds the mapping step. And analogies can fail: a mapping that preserves some relations may break others. Deduction is valid if the premises are true; analogical inference is only as strong as the structural correspondence. That's why a precise notion of analogy (a functor between structures, as we discussed earlier) is valuable: it tells you exactly which inferences transfer.

**Where it might sit in Bloom.** Strong analogical reasoning arguably spans several levels: it requires analysis (identifying structure), evaluation (judging whether the mapping holds) and sometimes creation (a new analogy can generate a new theory, like the analogy between heat flow and electrical conduction that underlies circuit models of heat transfer). So analogy may be the point where application shades into creation.
