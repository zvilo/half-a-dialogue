# Narrative

*The Simplex Model of Learning — Narrative*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what a narrative is?

**ChatGPT:**

A narrative organizes events into a telling. Decide which entities participate, which relations are encoded and in what order the audience learns about them. The order of telling can differ from the chronology reconstructed by a reader.

## Prompt 2

**Zvi:** Can you give a reference to those definitions?

**ChatGPT:**

For the distinction between order of telling and story chronology, Gérard Genette's *Narrative Discourse* provides a standard narratological treatment. For your matrix-based approach the relevant starting point is your *Analyzing Narratives in Social Networks: Taking Turing to the Arts*. These address different levels of formalization.

## Prompt 3

**Zvi:** I'd like you to explain the following definition:

$$

        \gamma:T_s \rightarrow \mathbb{M}_{n}[\mathbb{N}]
    
$$

Let $t\in T_s$ and $\gamma(t)=[m_{i,j}(t)]\in \mathbb{M}_{n}[\mathbb{N}]$. To transform the information in $\gamma(t)$ into the sensory input $\mathit{Sen}_{L}$ of the learner $\mathcal{L}$, we use the vector of Turing machines $\vec{Tm}=(tm_1,\dots,tm_k)$.

**ChatGPT:**

At narrative time $t$, entry $m_{ij}(t)$ encodes a specified interaction between entities $i$ and $j$. Fix an encoding of the matrix as input to the machines. Machine $tm_j$ then generates the representation accessible to sensory channel $j$. Two different matrices can give the same sensory record if the machines discard a distinction.

## Prompt 4

**Zvi:** What elements in the above definition are the language in which the narrative is told?

**ChatGPT:**

The language includes a codebook for entries, identities of characters, ordering conventions and interpretation of matrix changes. The matrix shape supplies a syntax. The meaning of an increment depends on whether it encodes an encounter, an utterance or something else.

## Prompt 5

**Zvi:** What about the natural numbers being the language and the Turing machine vector being the tools needed to use the language? For example, in order to write, we need a pen and paper. In order to read, we need paper, our eyes, or fingers, in the case of a blind person.

**ChatGPT:**

That division is workable. Natural numbers supply the alphabet of codes, and machines implement encoding or decoding operations. A pen inscribes symbols; a decoder also embodies rules about how to read them. Therefore the same number can express different events under different coding conventions.

## Prompt 6

**Zvi:** What happens to the narrative when the language changes through time?

**ChatGPT:**

Use a language $\Pi_t$ for each period and translation maps on overlapping ranges. Preserve the original expression alongside a later translation where meanings drift. Otherwise a change in coding can look like a change in the narrated world.

## Prompt 7

**Zvi:** I agree that the key idea is the translation. In order for the definition to work, we need two universal properties. For the informational perspective, we need Shannon's universal encoding theorem, and for the translation to work, we need a universal Turing machine.

**ChatGPT:**

Specify the universality claims separately. Lossless coding concerns recoverable distinctions in a defined source. Universal computation concerns simulation of effectively described procedures. Neither alone guarantees that a translation preserves the social or historical interpretation of an expression.

## Prompt 8

**Zvi:** In fact, in Chapter 13 of my book  History by Algorithms: AI and the Future of Historical Research , I discussed universal consciousness. I used three universality properties: 
 
 
 universality of $\mathit{Sen}_{L}$, i.e., the ability to sense any signal; 
 
 
 universality of $\mathit{Nar}_{L}$, i.e., the ability to tell any narrative; 
 
 
 universality of $\Pi_L$, i.e., the ability to communicate any idea.

**ChatGPT:**

Your three conditions become testable as relative universality statements by specifying admissible signals, narratives and communicable ideas, then asking whether encoders and decoders cover each class. A countable finite-string language can encode every computable description, while arbitrary real-valued signals would need a representation and an accuracy criterion.

[Dialogue index](README.md)
