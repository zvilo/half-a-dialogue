# Narrative

*The Simplex Model of Learning — Narrative*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you give a mathematical definition of a narrative?

**ChatGPT:**

Choose an ordered set of presentation times $T_s$, a space $E$ of encoded events, and a map $\gamma:T_s\to E$. To make this a definition of narrative for a particular study, specify what one event records and which differences in telling count as meaningful.

## Prompt 2

**Zvi:** I think that a narrative is a function from the Sjuzhet time into a space of matrices over the natural numbers, where the dimension of the matrices is related to the number of characters; the numbers inside the matrix represent information that can be decoded by some machine. Transforming the numbers in the matrix into information by the relevant machine allows us to generate an interpretation of the narrative. The advantage of this definition is that it captures all the elements of the narrative and maintains the freedom of interpretation.

**ChatGPT:**

With $n$ characters take $E=\mathbb M_n[\mathbb N]$. If the entry $(i,j)$ counts directed interactions, then exchanging the roles of giver and recipient transposes an asymmetric interaction. Specify whether a matrix records a scene or all interactions accumulated so far. Those conventions give different paths for the same telling.

## Prompt 3

**Zvi:** The next topic I'd like to discuss is how the narrative is created. I'd like to have a single explanation that captures how biological creatures generate narratives and how machines generate narratives, perhaps even nature.

**ChatGPT:**

Model narration as selection, ordering and encoding of event representations. Both a biological and a computational author can implement that abstract operation. The abstraction does not establish that they use the same mechanism or experience the result in the same way.

## Prompt 4

**Zvi:** You forgot a crucial element. The author of the narrative usually adds their own input, which interprets part of the sensory range during the process of creating the narrative. It's impossible to eliminate the inner source of the authors.

**ChatGPT:**

Include the author's prior state $h$ in the map: $\gamma=N(s,h)$ for sensory stream $s$. The same sound can enter a story as a warning or a celebration. To recover which part came from observation, attach provenance to events inferred from the author's background.

## Prompt 5

**Zvi:** Another important item is the language the author uses. Since the narrative is first generated locally “in the head” of the author, the author uses an inner language which is not accessible to the outside world.

**ChatGPT:**

Introduce an internal code, an external code, and a translation between them. A learner might first represent a route spatially and then describe it in words. Another reader can reconstruct the route even if their spatial representation differs.

## Prompt 6

**Zvi:** For me, it is not clear that the inner language is not a language. I agree that the inner language is a knowledge representation.
This clearly depends on the definition of language.

**ChatGPT:**

Under a broad definition, an internal representation qualifies as a language when it has distinguishable expressions and rules for interpreting or combining them. Calling every internal state a language would erase the distinction your model needs. Choose a concrete test, such as whether replacing an expression systematically changes its interpretation.

## Prompt 7

**Zvi:** When creating the inner narrative, usually the learner uses some tools that are already in the discourse. For example, we may use words from our mother tongue, drawings, diagrams, pictures, and so on.

**ChatGPT:**

Then construction is a feedback process. A public diagram becomes sensory input, contributes to an internal narrative, and is revised and returned to the discourse. In a classroom you can observe the loop by preserving the first diagram and asking what change in understanding produced the second.

[Dialogue index](README.md)
