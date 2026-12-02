# Matching in a Graph

*Graph Algorithms · Dialogue 70 of 113*

**Learner:** How many bijections preserve even and odd labels?

**ChatGPT:** If there are $e$ even and $o$ odd labels, choose the two permutations independently, for $e!o!$ possibilities.

**Learner:** How do I handle arbitrary forbidden pairs?

**ChatGPT:** Build a bipartite graph of allowed pairs. Existence is a perfect-matching problem. Counting all such bijections is computing the permanent of the zero-one adjacency matrix.

[All ChatGPT dialogues](README.md)
