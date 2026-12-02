# Narrative

*The Simplex Model of Learning — Learner*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you give a mathematical definition of a narrative?

**Claude:**

There's no single accepted definition, but here is one built from the main ideas in narratology, stated as precisely as I can.

**Ingredients**
- A set of *events* $`E`$. Each event involves some participants (characters or entities) and changes some state.
- A partial order $`\prec`$ on $`E`$, the *story time* (fabula): $`e_1\prec e_2`$ means $`e_1`$ happens before $`e_2`$.
- A *causal* or *dependency* relation $`\to`$ on $`E`$, with $`e_1\to e_2`$ implying $`e_1\prec e_2`$: one event enables or explains another.
- A *presentation order*: a sequence $`(e_{\pi(1)},e_{\pi(2)},\dots,e_{\pi(k)})`$ in which the events are told (the sjuzhet, or discourse time). It need not agree with $`\prec`$: flashbacks and foreshadowing are exactly the places where it doesn't.

**Definition (one possible version).** A narrative is a tuple
```math
N=(E,\prec,\to,\pi,\Lambda),
```
where $`(E,\prec)`$ is a finite partially ordered set of events, $`\to\subseteq\prec`$ is a causal relation that connects the events (the causal graph is weakly connected), $`\pi`$ is a presentation order of a subset of $`E`$, and $`\Lambda`$ assigns to each event a description in some language.

The connectivity requirement captures the intuition that a list of unrelated events ("it rained; Napoleon was born; the stock market fell") is not a narrative, while two events with a temporal and causal link ("the king died, and then the queen died of grief", in E. M. Forster's famous example) is.

**Labov's minimal definition**, from sociolinguistics, is close to yours from the book: a narrative is at least two clauses whose order cannot be swapped without changing the meaning, because they are linked in time.

**Variations.** Some definitions add a *perspective* (who tells the story and what they know), a *conflict* or *goal structure*, or an *evaluation* (why the story matters). These can be added as further components of the tuple.


## Prompt 2

**Zvi:** I think that a narrative is a function from the Sjuzhet time into a space of matrices over the natural numbers, where the dimension of the matrices is related to the number of characters; the numbers inside the matrix represent information that can be decoded by some machine. Transforming the numbers in the matrix into information by the relevant machine allows us to generate an interpretation of the narrative. The advantage of this definition is that it captures all the elements of the narrative and maintains the freedom of interpretation.

**Claude:**

That definition has real strengths, and I'd like to examine it carefully.

**Restating it.** Let $`T`$ be sjuzhet time (the order of telling), and $`c`$ the number of characters. A narrative is a function
```math
N: T\to M_{c\times c}(\mathbb{N}),
```
so at each moment of telling, $`N(t)`$ is a $`c\times c`$ matrix whose entry $`N(t)_{ij}`$ encodes information about the relation between characters $`i`$ and $`j`$ at that moment, for example who speaks to whom and what is communicated. An interpretation is given by a decoding machine $`\mathcal{M}`$ that turns the numbers into meaning: $`\mathcal{M}(N(t))`$.

**Strengths**
1. **It's relational.** Narratives are largely about relations between characters, and a matrix is the natural object for pairwise relations: it is a time-indexed weighted directed graph.
2. **It separates encoding from interpretation.** The same $`N`$ with different machines $`\mathcal{M}`$ gives different interpretations. This captures the freedom of interpretation precisely: the text is fixed, the reading is not.
3. **It uses sjuzhet time,** the order in which the reader experiences the story, which is what an interpreter actually has.
4. **It's computable.** Dynamic network analysis can be applied directly: centrality over time, community changes, turning points as abrupt changes in $`N(t)`$.

**Questions and possible extensions**
- *Events without interaction.* A character alone, thinking or acting on the world, appears only on the diagonal $`N(t)_{ii}`$. That works, but it compresses a lot of narrative content into one number. One option is to add rows for non-character entities (places, objects).
- *Group interactions.* Speeches to a crowd or three-way conflicts are not pairwise. A tensor, or a hypergraph, would represent them without reduction.
- *Natural numbers as a universal code.* Since any finite information can be coded as a natural number (Gödel-numbering style), the definition is fully general, but that generality also means the structure lives in the decoding machine. Two very different narratives could have similar matrices under different encodings. So the pair $`(N,\mathcal{M})`$, not $`N`$ alone, is the narrative-with-meaning.
- *The fabula.* The definition captures the telling but not the underlying story time. One could add a map $`\phi:T\to F`$ from sjuzhet time to fabula time, which makes flashbacks visible as non-monotone stretches of $`\phi`$.

Overall it's a strong definition, especially for computational analysis of dialogue and drama, where most events are interactions between characters.

![Five small heat-map matrices labelled gamma of t1 to t5.](fig/simplex-narrative-p02-1.svg)

*Figure 1. The definition proposed in prompt 2, drawn: at each moment of narrative (Sjuzhet) time the story is described by a matrix whose entries record the interactions between characters. The sequence of matrices is the narrative; the author, the language and the reader's interpretation enter in the later prompts. (Matrices here are random, for illustration.)*


## Prompt 3

**Zvi:** The next topic I'd like to discuss is how the narrative is created. I'd like to have a single explanation that captures how biological creatures generate narratives and how machines generate narratives, perhaps even nature.

**Claude:**

Here's an attempt at a single account that covers biological creatures, machines and, in a weaker sense, nature. The core idea: **a narrative is created by selecting events from a continuous stream, ordering them, and linking them causally, in order to compress experience into a form that supports prediction and communication.**

**The common stages**

1. **A stream of states.** There's a source of continuous change: sensory input for an animal, a data stream for a machine, physical processes in nature.
2. **Segmentation into events.** The stream is cut into units at points where something changes significantly or where predictions fail. Humans segment experience at boundaries where predictions change; video models detect scene changes; a seismograph records discrete quakes in a continuous signal.
3. **Selection.** Only some events are kept, according to some measure of relevance: surprise, importance for goals, emotional weight, information content.
4. **Ordering.** The kept events are placed in a temporal order.
5. **Linking.** Causal or explanatory links are added: this happened because of that. This is the step that turns a chronicle into a narrative.
6. **Encoding.** The structure is expressed in some medium: neural memory, language, a log file, a data structure.

**Instances**
- *Biological:* the brain segments experience into events, attention selects, memory stores a sequence, and language and memory reconstruction add causal links. Narratives serve prediction ("last time the lion came from the river") and social coordination.
- *Machines:* an LLM generates a narrative by sampling a sequence of tokens, each conditioned on the previous ones; the causal links are learned statistically from human texts. A robot's event log or a system's audit trail is a simpler machine narrative.
- *Nature:* nature doesn't create narratives intentionally, but it creates *records* that can be read as narratives: tree rings, geological strata, DNA mutations accumulated over evolution. These are selections and orderings imposed by physical processes. The causal links, though, are added by the reader.

So a unified definition would say that narrative creation is a compression process: lossy, selective and organized around temporal and causal structure. Nature produces ordered records; organisms and machines add selection and causality.


## Prompt 4

**Zvi:** You forgot a crucial element. The author of the narrative usually adds their own input, which interprets part of the sensory range during the process of creating the narrative. It's impossible to eliminate the inner source of the authors.

**Claude:**

You're right, and that's an important omission. In my account, narrative creation looked like a filtering process applied to an external stream, as if the author were a camera with good editing. But authors bring something that isn't in the stream at all.

**The author's inner contribution**
1. **Prior models and expectations.** The author interprets events through what they already believe. Two witnesses of the same event produce different narratives because they bring different models.
2. **Goals and values.** What the author considers important decides what is selected. A narrative is always written from some interest.
3. **Emotion.** Fear, love and anger color both perception and memory.
4. **Imagination.** Authors add events that never happened in the sensory stream: inferences, hypotheses, and in fiction, whole worlds.
5. **Interpretation during perception.** As you say, this happens during the creation of the narrative, not only afterwards. Perception itself is already interpretive: the brain fills gaps and resolves ambiguities using expectations.

**A revised model.** The narrative is produced by a function of two inputs:
```math
\text{Narrative}=G(\text{sensory stream},\ \text{inner state of the author}),
```
and it's impossible to set the second argument to "zero": there's no author without an inner state. Even the most objective scientific report reflects choices of what to measure and how to describe it.

**For machines:** an LLM's "inner source" is its training: the patterns, biases and styles it absorbed, plus the prompt. In that sense, it too cannot produce a narrative without an inner contribution, though its inner state isn't a personal history in the human sense.

**For nature:** this is where nature differs. A tree ring has no inner author. That suggests a sharper distinction: nature produces *records*; authors produce *narratives*, and the difference is precisely the inner contribution you describe.


## Prompt 5

**Zvi:** Another important item is the language the author uses. Since the narrative is first generated locally “in the head” of the author, the author uses an inner language which is not accessible to the outside world.

**Claude:**

Yes. The narrative is first formed in an internal representation that's private: the author can't show it to anyone directly. Only after translation into a public language (speech, writing, drawing, code) does it become accessible to others.

This creates a two-stage process:
1. **Inner formation:** experience is organized in the author's internal code.
2. **Externalization:** the inner narrative is translated into a shared language.

Some consequences:

- **Loss and distortion in translation.** Every externalization loses something: the felt quality, the ambiguity, associations that have no word. Authors often feel that the written version is less than what they had in mind.
- **Gain in translation.** Externalizing also adds structure: writing forces sequencing and explicit causal links that were only implicit in the inner version. This is one reason writing is a tool for thinking: you often discover what you think by trying to write it.
- **Different inner languages.** Since each author's inner code is private and different, two authors with similar experiences may produce different narratives even in the same public language.

There's a long debate about what this inner representation is. Fodor proposed a "language of thought" with a language-like structure. Vygotsky emphasized inner speech, an abbreviated, predicate-heavy form of language that develops from social speech. Others argue that much thinking is imagistic, spatial or embodied, not linguistic.

For learning, this matters because a learner's narrative of a concept is also first formed internally. When students explain an idea in their own words, they externalize their inner narrative, and that's when gaps and errors become visible to themselves and to others.


## Prompt 6

**Zvi:** For me, it is not clear that the inner language is not a language. I agree that the inner language is a knowledge representation.
This clearly depends on the definition of language.

**Claude:**

Fair point. I described the inner representation as "not language", but whether it counts as a language depends on the definition, and there are reasonable definitions under which it does.

**Definitions under which it is a language**
- *Formal:* a language is a set of symbols with rules of combination (a syntax) and a mapping to meanings (a semantics). If inner representations are compositional, combining parts into structured wholes with systematic meanings, they qualify. Fodor's "language of thought" hypothesis claims exactly this. One argument is that thought is *systematic*: anyone who can think "John loves Mary" can think "Mary loves John", which suggests combinatorial structure.
- *Functional:* a language is any representational system used for reasoning and planning. Inner representation clearly satisfies this.

**Definitions under which it isn't**
- *Communicative:* a language is a shared code used between individuals. Inner representation is private, so it isn't a language in this sense. Wittgenstein's private language argument goes further, questioning whether a truly private language could have meaning at all, since there would be no public criteria for using its terms correctly.
- *Linguistic:* a natural language has phonology, a lexicon and a grammar learned from a community. Inner representations don't have these, though inner *speech* does.

**A middle position.** Perhaps the mind uses several representational systems: some language-like (inner speech, symbolic reasoning), some image-like (mental imagery), some procedural (motor plans). Calling all of them "inner language" stretches the word; calling none of them language ignores real structure.

So I'd revise my statement: the inner representation is a knowledge representation, and whether it is a language depends on whether we require *shareability* (then no) or only *compositional structure with meaning* (then plausibly yes). For your model, this choice matters: if inner representation is a language, then the edge $`(\mathcal{L},\mathcal{D})`$ is a translation between two languages; if not, it's a translation between a language and a different kind of representation.


## Prompt 7

**Zvi:** When creating the inner narrative, usually the learner uses some tools that are already in the discourse. For example, we may use words from our mother tongue, drawings, diagrams, pictures, and so on.

**Claude:**

Yes, and this is a key observation: the inner narrative isn't built from nothing. The learner borrows tools from the discourse $`\mathcal{D}`$ and internalizes them.

**What gets borrowed**
- **Words and concepts** from the mother tongue, and later from technical vocabularies: "derivative", "force", "recursion".
- **Notation:** once a student internalizes $`\int`$ or $`\sum`$, it becomes a tool for thinking, not just for writing.
- **Diagrams and pictures:** a commutative diagram, a free-body diagram, a phase portrait. These are cultural inventions that, once learned, shape what we can think.
- **Narrative templates:** stories of discovery, the structure of a proof, the hero's journey.
- **Metaphors:** "a function is a machine", "a field is a fluid".

**Vygotsky's insight.** Vygotsky argued that higher mental functions are formed by internalizing cultural tools, especially language. A child first uses speech socially, then to guide their own actions aloud, and finally silently as inner speech. The tools of thought come from outside.

**In the simplex model,** this means the edge $`(\mathcal{L},\mathcal{D})`$ works in both directions and has a lasting effect: the discourse doesn't only supply information to the learner, it changes the learner's internal representational system. A learner who has absorbed linear algebra *perceives* problems differently: they see vector spaces where others see lists of numbers.

**The consequence for LLMs.** An LLM is a new kind of discourse tool. Students who learn with it may internalize its patterns: its explanatory style, its way of structuring answers, perhaps even its vocabulary. That can be good (exposure to clear explanations) or limiting (homogenization of thought). It's worth asking which tools from the discourse students are internalizing when they learn through LLMs, and whether they still internalize the deep ones: notation, diagrams and proof.
