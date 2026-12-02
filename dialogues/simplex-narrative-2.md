# Narrative

*The Simplex Model of Learning — Discourse*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what a narrative is?

**Claude:**

A narrative is an account of events connected in time, and usually by causes or motives, told from some point of view.

Its main ingredients:
- **Events:** things that happen, which change some state of the world or of characters.
- **Temporal order:** the events are related by "before" and "after". This is what distinguishes a narrative from a description or a list.
- **Connection:** the events are linked: one causes, enables or motivates another. "The king died and then the queen died" is a chronicle; "the king died and then the queen died of grief" is a plot (E. M. Forster's example).
- **Agents or participants:** the entities to whom things happen or who act.
- **A teller and a perspective:** someone selects and orders the events, and the selection reflects what they consider important.

Narratologists distinguish two levels:
- the **fabula** (story): the events in their chronological order, as they "happened";
- the **sjuzhet** (plot or discourse): the events as they are presented to the reader, possibly out of order, with flashbacks, ellipses and repetitions.

A minimal sociolinguistic definition, due to Labov: a narrative is a sequence of at least two clauses whose order matters, because swapping them would change the reconstructed sequence of events.

Narratives also usually have a *point*: a reason the story is worth telling (Labov calls this evaluation). That's what separates a story from a log file.


## Prompt 2

**Zvi:** Can you give a reference to those definitions?

**Claude:**

Here are the main sources for those definitions:

- **Fabula and sjuzhet:** the distinction comes from the Russian formalists of the 1920s, notably Viktor Shklovsky and Boris Tomashevsky. Vladimir Propp's *Morphology of the Folktale* (1928; English translation 1958, second edition 1968) analyzed the structure of folktales into recurring functions.
- **Story, discourse and narration:** Gérard Genette, *Narrative Discourse: An Essay in Method* (Cornell University Press, 1980; French original 1972), developed the analysis of order, duration, frequency, mood and voice. Mieke Bal's *Narratology: Introduction to the Theory of Narrative* (University of Toronto Press, first edition 1985) is a widely used textbook.
- **Story versus plot:** E. M. Forster, *Aspects of the Novel* (1927), with the king-and-queen example.
- **Minimal narrative:** William Labov and Joshua Waletzky, "Narrative Analysis: Oral Versions of Personal Experience" (1967; reprinted in the *Journal of Narrative and Life History*, 1997), and Labov's *Language in the Inner City* (1972).
- **Narrative and cognition:** Jerome Bruner, "The Narrative Construction of Reality", *Critical Inquiry* 18(1), 1991.

Your own *Analyzing Narratives in Social Networks* (Springer, 2021) develops a computational definition based on dynamic networks of characters, which connects to the matrix-valued definition you've been using.

I'd recommend checking the page references in the editions you cite, since I'm giving these from memory and edition details vary.


## Prompt 3

**Zvi:** I'd like you to explain the following definition:

```math
\gamma:T_s \rightarrow \mathbb{M}_{n}[\mathbb{N}]
```

Let $`t\in T_s`$ and $`\gamma(t)=[m_{i,j}(t)]\in \mathbb{M}_{n}[\mathbb{N}]`$. To transform the information in $`\gamma(t)`$ into the sensory input $`\mathit{Sen}_{L}`$ of the learner $`\mathcal{L}`$, we use the vector of Turing machines $`\vec{Tm}=(tm_1,\dots,tm_k)`$.

**Claude:**

Here's how I read the definition, piece by piece.

**The narrative as a function.**
```math
\gamma:T_s\to\mathbb{M}_n[\mathbb{N}]
```
- $`T_s`$ is the **sjuzhet time**: the time of telling, the order in which the audience receives the narrative (page order, line order, the running time of a film).
- $`\mathbb{M}_n[\mathbb{N}]`$ is the set of $`n\times n`$ matrices with natural-number entries, where $`n`$ is the number of characters (or entities) in the narrative.
- For each moment $`t`$, $`\gamma(t)=[m_{i,j}(t)]`$ records the state of all pairwise relations at that moment of telling. The entry $`m_{i,j}(t)`$ is a natural number encoding the information that flows from character $`i`$ to character $`j`$, or the state of their relation: who speaks to whom, and what.

So a narrative is a **path in a space of matrices**, a time-indexed weighted directed graph on the characters.

**Turning the matrices into experience.**
The learner doesn't perceive matrices of numbers. To reach the learner's sensory input $`\mathit{Sen}_L`$, the numbers must be *decoded*. That's the role of the vector of Turing machines
```math
\vec{Tm}=(tm_1,\dots,tm_k).
```
Each $`tm_\ell`$ is a decoding procedure that takes the numerical content of $`\gamma(t)`$ (or parts of it) and produces a signal in some modality: text, sound, image or speech. For a written novel, one machine might map numbers to sentences; for a film, others map them to images and sounds. Together they produce
```math
\vec{Tm}\big(\gamma(t)\big)\in\mathit{Sen}_L .
```

**Why natural numbers and Turing machines.** Any finite information can be encoded as a natural number, and any effective decoding can be performed by a Turing machine. So the definition is fully general: it can represent any narrative in any medium, as long as the content is finite at each moment and the decoding is computable.

**The structure of the definition.** It separates three things:
1. *the structure of the narrative*, who relates to whom over time (the matrix path $`\gamma`$);
2. *the content* (the numbers in the matrices);
3. *the medium* (the machines $`\vec{Tm}`$ that render the content for a learner).

That separation is what allows the same narrative to be told in different media, and the same media to tell different narratives.

![Three boxes: interaction matrix, Turing machines, learner senses, joined by arrows.](fig/simplex-narrative-2-p03-1.svg)

*Figure 1. The definition explained in prompt 3: a narrative assigns to each moment of Sjuzhet time a matrix of natural numbers (interactions between n characters), and a vector of Turing machines translates each matrix into the learner's k sensory channels. The natural numbers play the role of the language and the machines the role of the medium (prompt 5).*


## Prompt 4

**Zvi:** What elements in the above definition are the language in which the narrative is told?

**Claude:**

I'd identify three candidates, depending on what we mean by "language".

1. **The encoding in the entries $`m_{i,j}(t)`$.** The natural numbers inside the matrices carry the content, and the *code* by which numbers stand for utterances, actions or emotions is a language in the strict sense: a system of signs with a mapping to meanings. Different narratives in the same "language" use the same code.
2. **The decoding machines $`\vec{Tm}`$.** These fix how numbers become sensory signals. If $`tm_1`$ maps numbers to English sentences and another machine maps them to Hebrew sentences, the same $`\gamma`$ is told in two natural languages. In that sense, the choice of $`\vec{Tm}`$ determines the language in which the narrative is told.
3. **The matrix structure itself.** The format $`\mathbb{M}_n[\mathbb{N}]`$, with its rows, columns and time index, is a grammar of relations: it determines what *kind* of things can be said (pairwise relations among $`n`$ characters over time). It's the syntax of the narrative.

**My suggestion:** the language is the pair (code, grammar): the format $`\mathbb{M}_n`$ provides the grammar, the numerical code provides the vocabulary, and $`\vec{Tm}`$ is the realization of the language in a medium. That's roughly the linguistic distinction between language as a system (*langue*, in Saussure's terms) and its realization in speech or writing (*parole*), where $`\vec{Tm}`$ belongs to the second.


## Prompt 5

**Zvi:** What about the natural numbers being the language and the Turing machine vector being the tools needed to use the language? For example, in order to write, we need a pen and paper. In order to read, we need paper, our eyes, or fingers, in the case of a blind person.

**Claude:**

I like that analogy, and it gives a cleaner division.

- **The natural numbers are the language.** They're the medium in which all content is expressed: a universal set of signs. Any finite message can be written as a natural number, so $`\mathbb{N}`$ is a universal alphabet.
- **The Turing machines are the tools for using the language,** the analogue of pen and paper for writing, or eyes and fingers for reading. A sighted reader and a blind reader using Braille read the same text with different tools; similarly, different machines $`tm_\ell`$ can render the same numbers for different senses.

**What this clarifies**
1. **Universality of the language.** Since any finite information can be coded in $`\mathbb{N}`$, the language is never the limitation; what limits expression is the tools and the code.
2. **Accessibility.** Different learners need different tools. A blind learner needs a tactile machine, a child needs a simpler machine, a machine reader needs a parser. The narrative stays the same; the tools change. This is a nice formal account of accessibility and of translation between media.
3. **Literacy as owning the tools.** Learning to read is acquiring a machine $`tm`$ that decodes a particular code. Someone without that tool sees only marks, numbers without meaning.

**One subtlety.** Numbers alone don't carry meaning; meaning requires a *code*, a convention linking numbers to content, and the code is shared between the writer's encoding and the reader's decoding. So perhaps the full picture is: $`\mathbb{N}`$ is the alphabet, the code is the vocabulary and grammar, and the machines are the tools that implement the code for particular senses. Pen and paper don't make a language by themselves, and neither do Turing machines, but without them the language can't be used.


## Prompt 6

**Zvi:** What happens to the narrative when the language changes through time?

**Claude:**

When the language changes, the narrative's content can be preserved, transformed or partly lost, depending on what changes and whether a translation exists.

**In your formalism**, a change of language over time means the code or the decoding machines depend on time: $`\vec{Tm}^{(\tau)}`$ for historical time $`\tau`$, distinct from the sjuzhet time $`t`$ of the narrative itself.

**What can happen**
1. **Faithful translation.** If there's a computable translation from the old code to the new, the narrative survives intact: $`\gamma`$ can be re-encoded. Homer's *Iliad* is still readable because translations exist.
2. **Drift of meaning.** Words keep their form but change meaning. A reader with the new decoder reads the old numbers differently. Shakespeare's "nice" (often "foolish" or "precise") is read today as "pleasant", and the narrative is subtly altered. In the formalism: the same $`\gamma`$, but $`\vec{Tm}^{(\tau_2)}(\gamma)\ne\vec{Tm}^{(\tau_1)}(\gamma)`$.
3. **Loss.** When a language dies and no decoder survives, the narrative becomes unreadable: numbers with no machine. Linear A is an example: we have the texts but not the decoder.
4. **Recovery.** Decipherment, such as Champollion with Egyptian hieroglyphs or Ventris with Linear B, reconstructs a lost machine from the texts themselves and from parallels (the Rosetta Stone).
5. **Reinterpretation.** Even with the language intact, cultural knowledge changes, and with it the interpretation: the narrative's events are understood against a different background.

**For learning,** scientific narratives face the same process. Newton's *Principia* was written in geometric language; today we read it through calculus and vectors, a translation that clarifies some things and hides others. A student reading an old proof needs both the original language and the translation, to know what the author meant and what we now mean.

So, in the formalism, the narrative $`\gamma`$ is invariant, but the interpreted narrative $`\vec{Tm}^{(\tau)}\circ\gamma`$ changes with the language, and the history of a narrative is the history of its decoders.


## Prompt 7

**Zvi:** I agree that the key idea is the translation. In order for the definition to work, we need two universal properties. For the informational perspective, we need Shannon's universal encoding theorem, and for the translation to work, we need a universal Turing machine.

**Claude:**

I agree that translation is the key, and that two universality properties are needed. Let me be careful about which theorems supply them.

**Informational universality.** We need to know that any information can be encoded in the natural numbers efficiently.
- Shannon's **source coding theorem** says that a source with entropy $`H`$ can be encoded with about $`H`$ bits per symbol, and no less. It's universal in the sense that it applies to any source, but the optimal code depends on knowing the source's statistics.
- The truly **universal** results are Lempel–Ziv coding (1977–78), which compresses any stationary ergodic source asymptotically to its entropy rate *without knowing its statistics*, and Kolmogorov complexity, which defines the information content of an individual string as the length of the shortest program producing it, independent of any probability model.

For your definition, Kolmogorov complexity may fit best: it measures the information in each $`\gamma(t)`$ directly, relative to a universal machine.

**Computational universality.** For translation to be possible between any two codes, we need a machine that can run any translation procedure: the **universal Turing machine**. With it, any computable translation from one code to another, or from numbers to any sensory output, can be performed by one machine given the right program.

**How they fit together.** Kolmogorov complexity is itself defined using a universal Turing machine, and the invariance theorem says that the choice of universal machine changes complexity only by an additive constant. So the two universalities are linked: universal computation makes information content well defined, and well-defined information content makes translation meaningful.

**A caveat.** Universality says translation is *possible*, not that it's easy or unique. Many translations exist between two codes, and choosing the faithful one requires knowing what should be preserved. That's where interpretation enters: universality guarantees there's a translation; interpretation decides which one is right.


## Prompt 8

**Zvi:** In fact, in Chapter 13 of my book *History by Algorithms: AI and the Future of Historical Research*, I discussed universal consciousness. I used three universality properties:

-  universality of $`\mathit{Sen}_{L}`$, i.e., the ability to sense any signal;

-  universality of $`\mathit{Nar}_{L}`$, i.e., the ability to tell any narrative;

-  universality of $`\Pi_L`$, i.e., the ability to communicate any idea.

**Claude:**

These three universality properties make a coherent and ambitious framework. I haven't read Chapter 13 of *History by Algorithms*, so I'll respond to the properties as you've stated them here.

**1. Universality of $`\mathit{Sen}_L`$: the ability to sense any signal.**
This is an idealization, since every physical sensor has restrictions, as we discussed: no detector covers the whole spectrum. But it can be understood as universality *in principle*: for any signal, some sensor can be built that the learner can attach. Humans approximate this through instruments (telescopes, microscopes, particle detectors), which extend the senses indefinitely. A universal consciousness would then be one whose sensory system is open to extension, not one that already senses everything.

**2. Universality of $`\mathit{Nar}_L`$: the ability to tell any narrative.**
With the formalism $`\gamma:T_s\to\mathbb{M}_n[\mathbb{N}]`$ and universal decoding machines, any finite narrative can be represented. The analogue of a universal Turing machine for narrative would be a narrator who can tell any story, given its code. Natural language may approximate this: it's often claimed that any thought expressible in one natural language can be expressed in another (the "effability" thesis), though some linguists dispute this for fine nuances.

**3. Universality of $`\Pi_L`$: the ability to communicate any idea.**
This is the strongest. Tarski's undefinability theorem shows that no single sufficiently rich language can express all truths about itself, so universality must be understood as open-ended: the ability to *extend* the language as needed (the hierarchy $`\Pi_1\subset\Pi_2\subset\cdots`$ we discussed), not to have everything in one fixed language.

**How the three combine.** Together they describe a learner that can receive any signal (through extensible sensors), organize it into any narrative, and communicate any idea (through an extensible language). The analogy with computational universality is close: a universal Turing machine can't do everything at once, but it can simulate any machine given the program. Similarly, a universal consciousness doesn't already know everything, but it can, in principle, come to sense, narrate and say anything, given time and the right extensions.

**A question this raises:** are the three independent? It seems that $`\Pi_L`$-universality presupposes $`\mathit{Nar}_L`$-universality (ideas are communicated through narratives), and $`\mathit{Nar}_L`$ presupposes some $`\mathit{Sen}_L`$ (narratives are built from sensed events, or from imagined ones built out of sensed material). If so, they form a chain of dependencies, which would be worth stating explicitly in the book.
