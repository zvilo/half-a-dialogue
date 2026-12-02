# Nim Game and Dynamic Programming

*Graph Algorithms · Dialogue 66 of 113*

**Learner:** Why is XOR the winning test in Nim?

**ChatGPT:** If the XOR is nonzero, use its highest set bit to choose a pile and reduce it so the new XOR is zero. From a zero XOR position, changing exactly one pile makes it nonzero.

**Learner:** Does that carry over to a graph version?

**ChatGPT:** It carries over via Grundy numbers when moves form a finite impartial normal-play game and independent components form a disjunctive sum. First check whether one move can affect more than one component.

[All ChatGPT dialogues](README.md)
