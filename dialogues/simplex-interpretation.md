# Interpretation

*The Simplex Model of Learning — Discourse*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I'd like you to clarify the difference between the narrative and the interpretation in the definition of the discourse:

```math
\mathcal{D}=(\Pi_L,\gamma_C,I)
```


**Claude:**

In the definition $`\mathcal{D}=(\Pi_L,\gamma_C,I)`$, the narrative and the interpretation play different roles: the narrative is *what is told*, and the interpretation is *what the told thing is taken to mean*.

**The narrative $`\gamma_C`$.** A structured account in the shared discourse: a path through time, with characters, events and relations, expressed in the language $`\Pi_L`$. It's public: it can be written down, transmitted and stored. Two people reading the same text receive the same $`\gamma_C`$.

**The interpretation $`I`$.** A map from the narrative to meaning, the content a reader assigns to it. It isn't fixed by the narrative: the same $`\gamma_C`$ can admit several interpretations. Interpretation involves the reader's knowledge, purposes and framework.

**An analogy from logic.** The narrative is like a set of sentences in a formal language (a theory, a text); the interpretation is like a *model*, an assignment of meaning under which the sentences say something about a structure. One theory can have many models, and one narrative many interpretations.

**An analogy from physics.** The equations of quantum mechanics are the narrative; the Copenhagen, many-worlds and Bohmian views are interpretations. All agree on the narrative (the formalism and its predictions) and differ on what it means.

**Why the separation matters for learning.** A student can reproduce a narrative perfectly (recite a proof, quote a definition) while having the wrong interpretation, or none. Conversely, students with the same interpretation may express it in different narratives. Assessing learning means assessing interpretations, which is harder than checking narratives, because interpretations aren't directly visible: they show only in how the student uses the narrative in new situations.


## Prompt 2

**Zvi:** The definition of interpretation is a function from the narrative $`\gamma`$ to?

**Claude:**

There are a few natural choices for the codomain, each emphasizing something different.

1. **To the universe:** $`I:\gamma\to\mathcal{U}`$. The interpretation says what the narrative is *about*: which objects and relations of the universe it refers to. This is Tarski's view of semantics: meaning is reference to a structure. The problem is that the learner doesn't have direct access to $`\mathcal{U}`$, so this interpretation can't be computed by the learner.
2. **To the learner's reconstruction:** $`I:\gamma\to\widehat{\mathcal{U}}_L`$. The interpretation is how the narrative changes or populates the learner's model of the universe. This is what the learner actually does when they understand a text: they map it into their internal structure.
3. **To the learner's state:** $`I:\gamma\to\mathcal{L}`$, more broadly, including not only beliefs about the universe but also emotions, intentions and actions. A narrative can make you afraid, change your plans or inspire you. This is the pragmatic view: meaning is the effect on the receiver.
4. **To another narrative:** $`I:\gamma\to\gamma'`$. Interpretation as translation or paraphrase: explaining a text in other words. This is how interpretation appears in hermeneutics and in commentary traditions, where commentary interprets text by producing new text.

**My suggestion.** Option 2, with $`\widehat{\mathcal{U}}_L`$ as codomain, fits the learning model best: it keeps interpretation inside the learner, where it actually happens, and it connects to the universe indirectly, through the learner's reconstruction. One can then define a *correct* interpretation as one that composes with the correspondence between $`\widehat{\mathcal{U}}_L`$ and $`\mathcal{U}`$ to give option 1. That is, the interpretation is correct when the learner's understanding of the narrative matches what the narrative is really about.

![Two boxes, narrative and universe, joined by an arrow labelled interpretation and a return arrow labelled verification.](fig/simplex-interpretation-p02-1.svg)

*Figure 1. Interpretation as a map from the discourse's narrative to the universe, in analogy with a model of a logical theory. In logic one can check whether a structure M satisfies a theory T; for narratives in general no such check exists, which is the difficulty raised in prompts 4 and 5.*


## Prompt 3

**Zvi:** I tend to agree that interpretation is a function from the narrative $`\gamma`$ to the learner or, more precisely, to the image of the universe reconstructed by the learner, $`\widehat{\mathcal{U}}_L`$. In this case, the learner has a method to interact with the universe by constructing an experiment. The learner has a method to interact with the discourse by writing and publishing his ideas or by submitting exercises and taking exams. The discourse is a method that acts on the learner, which allows changing the perception of the universe. The universe has methods to act on the learner and the discourse through experiment; however, I do not see a direct method for the discourse to act on the universe.

**Claude:**

I agree with that choice, and the picture you describe is a clear account of the interactions in the simplex. Let me lay out the methods along each edge and direction, and then comment on the missing one.

| From → to | Method |
|---|---|
| Learner → universe | Experiment, intervention, building |
| Universe → learner | Signals: observations, outcomes of experiments |
| Learner → discourse | Writing, publishing, submitting exercises, taking exams, speaking |
| Discourse → learner | Narratives that the learner interprets, changing $`\widehat{\mathcal{U}}_L`$ |
| Universe → discourse | Through experiments that others record and report, and through phenomena that become topics of discourse |
| Discourse → universe | ? |

**On the missing arrow, discourse → universe.** I agree that there's no *direct* method: words don't move planets. But there are three indirect routes worth considering:

1. **Through learners and engineering.** The discourse acts on learners, who then act on the universe. A textbook on bridge design leads, through engineers, to bridges. So the composite discourse → learner → universe exists, but always factors through a learner. In categorical terms, the arrow is not a generator but a composite.
2. **Social universe.** If the universe includes social reality (laws, institutions, money, markets), then discourse acts on it more directly: a declaration of independence, a contract or a court ruling *creates* social facts by being stated. John Searle's work on the construction of social reality describes such "declarations". In the physical universe, there's no such effect; in the social universe there is.
3. **Self-fulfilling predictions.** Economic forecasts change markets; announced theories change behavior. Again, it goes through learners, but the effect is systematic.

So I'd state: in the physical universe there's no arrow from discourse to universe except as a composite through learners; in a universe that includes social structures, discourse acts on the universe through performative speech. This asymmetry is worth stating in the book, because it explains why experiment is irreplaceable: it's the only route by which the physical universe can correct the discourse.


## Prompt 4

**Zvi:** In logic, the key ingredient is the ability to verify if a model $`M`$ is an interpretation of theory $`T`$. Now, if an interpretation $`I`$ in our model is a function from the narrative $`\gamma`$ to the learner's perception of the universe $`\widehat{\mathcal{U}}_L`$, how do we know that the interpretation $`I`$ is indeed faithful to the narrative $`\gamma`$?

**Claude:**

That's exactly the right question to ask. In logic, verification is well defined: given a model $`M`$ and a theory $`T`$, one checks whether every sentence of $`T`$ is true in $`M`$ (by Tarski's definition of truth). In the learning model, there's no such clean procedure, because the learner's reconstruction is partly hidden and the narrative is informal. But we can borrow ideas from logic and science to approximate it.

**1. Consistency check.** The interpretation $`I(\gamma)`$ should satisfy every statement of the narrative. If the narrative says "$`A`$ caused $`B`$", the learner's model should contain a corresponding morphism. Contradictions between $`I(\gamma)`$ and $`\gamma`$ show unfaithfulness.

**2. Back-translation.** Ask the learner to retell the narrative from their interpretation: compute a narrative $`\gamma'`$ from $`I(\gamma)`$. If $`\gamma'`$ is equivalent to $`\gamma`$ (agrees on events, order and relations), the interpretation captured the narrative. This is like round-trip translation, and like the "explain it back" test in teaching.

**3. Predictions.** A faithful interpretation should predict consequences that the narrative implies but doesn't state. Ask the learner questions whose answers follow from the narrative; correct answers suggest a faithful interpretation.

**4. Independent interpreters.** Compare interpretations by different learners. Agreement doesn't prove faithfulness, since they could share a bias, but disagreement shows that at least one is unfaithful or that the narrative is ambiguous.

**5. Grounding in the universe.** Where the narrative makes claims about the universe, experiments can check whether $`I(\gamma)`$, used as a model, predicts correctly.

**A key difference from logic.** In logic, the theory is fixed and precise, so "is $`M`$ a model of $`T`$?" has a yes or no answer. A narrative is often vague and open, so many interpretations are faithful, and faithfulness is a matter of degree. That's why the freedom of interpretation you mentioned earlier is not a defect but a feature of narratives. We can still rule out interpretations that contradict the narrative, but we can't usually single out one correct interpretation.


## Prompt 5

**Zvi:** I think the problem is even worse than you suggest. The learner may conflict with itself, i.e., hold conflicting beliefs, one supporting an interpretation and the other contradicting it. Here we come to a delicate notion of common perception: when students learn, usually, there is a central dogma that is accepted by the discourse. It may be that the discourse actually determines whether an interpretation is valid.

**Claude:**

Yes, I agree it's worse, and you've identified two separate problems.

**1. The learner is not a consistent theory.** People hold conflicting beliefs, often without noticing. In the model, the learner's reconstruction $`\widehat{\mathcal{U}}_L`$ may not be a single consistent structure but a patchwork of locally consistent pieces that contradict each other when combined. A student can believe that heavier objects fall faster (in everyday reasoning) and that all objects fall at the same rate (in exam reasoning). Each belief supports a different interpretation of the same narrative. Cognitive dissonance theory (Festinger) describes the discomfort this causes and the strategies people use to avoid noticing it, often by compartmentalizing.

**2. Faithfulness may be decided socially.** As you say, there's usually a central dogma accepted by the discourse: the standard interpretation of quantum mechanics in a physics course, the canonical reading of a classic text, the accepted proof method. In practice, an interpretation is "valid" if the community of practitioners accepts it. Ludwik Fleck described this in 1935 as a "thought collective" with its "thought style"; Kuhn's paradigms are a similar idea; Stanley Fish's "interpretive communities" make the point for literature.

**Consequences for the model**
- Interpretation $`I`$ may need to be a relation or a family, not a function, since the learner may map one narrative to several conflicting interpretations.
- Validity becomes a three-way relation involving the narrative, the learner's interpretation and the discourse: $`\mathrm{Valid}_{\mathcal{D}}(\gamma, I)`$. The discourse provides the criterion.
- This creates a risk: if the discourse decides validity, then a learner who sees something truer than the dogma is judged wrong. History has many examples, from Semmelweis on hand-washing to Wegener on continental drift.

**What anchors validity beyond the discourse?** In mathematics, proof; in science, experiment. These are the routes by which the universe, or logic, can overrule the discourse. In domains without them, such as interpreting literature, validity really is largely social. So I'd suggest the model distinguish two kinds of validity: *social validity* (accepted by the discourse) and *structural validity* (checkable against the universe or by proof), and recognize that learning often means acquiring the first while striving for the second.
