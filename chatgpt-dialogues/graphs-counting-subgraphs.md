# Counting Subgraphs

*Graph Algorithms · Dialogue 63 of 113*

**Learner:** How many simple graphs are there on $n$ vertices?

**ChatGPT:** For labelled undirected simple graphs, each unordered vertex pair independently contributes a yes or no, so there are $2^{\binom n2}$.

**Learner:** What changes if labels are removed?

**ChatGPT:** Now take orbits under simultaneous row and column permutations of the adjacency matrix. One can average the fixed-graph counts over permutations using Burnside's lemma.

[All ChatGPT dialogues](README.md)
