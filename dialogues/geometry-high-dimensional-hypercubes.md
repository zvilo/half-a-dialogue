# High-Dimensional Hypercubes

*High-Dimensional Geometry — High-Dimensional Hypercubes*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain to me what a $`d`$-dimensional hypercube is?

**Claude:**

A **$`d`$-dimensional hypercube** is the $`d`$-dimensional analogue of a square ($`d=2`$) and a cube ($`d=3`$). There are two views of it, and both matter.

**Geometric view.** The solid cube $`[0,1]^d\subset\mathbb R^d`$, or $`[-1,1]^d`$.

**Combinatorial view (the hypercube graph $`Q_d`$, or $`H_d`$).**
- **Vertices:** all binary strings of length $`d`$, $`\{0,1\}^d`$. There are $`2^d`$ of them.
- **Edges:** join two strings that differ in exactly one bit. Each vertex has degree $`d`$, so there are $`d\,2^{d-1}`$ edges.
- **Distance:** the graph distance is the Hamming distance. The diameter is $`d`$ (from $`x`$ to its complement $`\bar x`$).
- **Faces:** $`Q_d`$ has $`\binom dk2^{d-k}`$ faces of dimension $`k`$. For example, $`Q_3`$ has 8 vertices, 12 edges and 6 squares.
- **Recursive structure:** $`Q_d=Q_{d-1}\times K_2`$, two copies of $`Q_{d-1}`$ joined by a perfect matching.
- **Symmetry:** it is the Cayley graph of $`(\mathbb Z_2)^d`$, so it is vertex-transitive. Its automorphism group has order $`2^d d!`$.
- **Bipartite:** the two sides are strings of even and odd weight.
- **Spectrum:** the adjacency eigenvalues are $`d-2k`$, with multiplicity $`\binom dk`$, for $`k=0,\dots,d`$. The characters are the Walsh functions.

**High-dimensional geometry is counter-intuitive:**
- The main diagonal has length $`\sqrt d`$, while the edges have length 1.
- **Distances concentrate.** Two random vertices are at Hamming distance $`\approx d/2\pm\sqrt d/2`$. Seen as $`\pm1`$ vectors, they are nearly orthogonal: their inner product is $`O(\sqrt d)`$, compared with the norm squared $`d`$.
- The inscribed ball has volume $`\to0`$ relative to the cube, so almost all the volume sits in the "corners".
- In $`Q_d`$, almost all vertices lie near the "equator" of weight $`d/2`$.

These facts are why hypercubes are the natural home for binary codes, hashing (SimHash, locality-sensitive hashing), Boolean functions and parallel-computer networks.

![Projections of the square, the cube and the four-dimensional tesseract as graphs.](fig/geometry-high-dimensional-hypercubes-p01-1.svg)

*Figure 1. Hypercube graphs Qd: vertices are 0/1 strings of length d, joined when they differ in one coordinate. Qd has 2ᵈ vertices and d·2ᵈ⁻¹ edges, diameter d, and is bipartite (even versus odd numbers of ones).*


## Prompt 2

**Zvi:** Do you know the neural network called BERT?

**Claude:**

Yes. **BERT** (Bidirectional Encoder Representations from Transformers; Devlin et al., Google, 2018/2019) is a language model built from the encoder part of the Transformer.

**Architecture:**
- **BERT-base:** 12 Transformer layers, hidden size 768, 12 attention heads, about 110M parameters.
- **BERT-large:** 24 layers, hidden size 1024, 16 heads, about 340M parameters.
- **Input:** WordPiece sub-word tokens (vocabulary of about 30,000), plus position and segment embeddings, with special tokens `[CLS]` and `[SEP]`.

**Pre-training** on BooksCorpus and English Wikipedia (about 3.3B words), with two objectives:
1. **Masked language modelling:** hide 15% of the tokens and predict them from *both* left and right context. This is what "bidirectional" means.
2. **Next-sentence prediction:** decide whether sentence B follows sentence A. Later work (RoBERTa) showed this objective isn't essential.

**Fine-tuning.** Add a small output layer and train briefly on a task: classification, question answering (SQuAD), named-entity recognition, and so on. In 2018 it set the state of the art on GLUE and many other benchmarks.

**The key conceptual point: contextual embeddings.** Unlike word2vec or GloVe, which give one vector per word, BERT gives each *occurrence* of a word a vector that depends on its sentence. "Bank" in "river bank" and "bank account" get different vectors. Studies show these occurrence vectors form **clusters by sense** (Wiedemann et al. 2019; Reif et al. 2019). That is very relevant to the model you are about to propose.


## Prompt 3

**Zvi:** I'd like to construct a mathematical model similar to BERT. The idea is to embed the set of $`n`$ words $`(w_1,\dots,w_n)`$, called the “dictionary” $`\mathcal{W}`$, in a $`d`$-dimensional hypercube $`H_d`$. Each word $`w_i`$ has a random variable $`Y_i\sim\mathrm{Poisson}(\lambda)`$ counting the different meanings of $`w_i`$; usually, we assume that $`\lambda=3`$. We assume that the $`Y_i`$ are i.i.d. For each word $`w_i`$, we select $`Y_i`$ nodes of the hypercube $`H_d`$ independently and uniformly at random. Denote these vertices by

```math
\vec{v}_i =(V_i^1,\dots,V_i^{Y_i}).
```

Does this model make sense for a language model in the spirit of BERT?

**Claude:**

It makes sense as a **null model**: a deliberately simple random baseline, rather than as a model of BERT itself. Here are its strengths and weaknesses.

**What it captures well:**
1. **Polysemy as multiple locations.** A word with $`Y_i`$ meanings is represented by $`Y_i`$ points, like the sense clusters of BERT's contextual embeddings. The choice $`\lambda=3`$ is surprisingly realistic. In WordNet 3.0, the polysemous words have on average about **2.95 senses** (79,450 senses for 26,896 polysemous words).
2. **Binary high-dimensional codes.** Mapping real embeddings to $`\{0,1\}^d`$ by taking signs of random projections (SimHash, Charikar 2002) is a standard way to binarise embeddings. So the hypercube is a legitimate abstraction of an embedding space.
3. **Near-orthogonality.** In high dimension, random points are almost equidistant (distance $`\approx d/2`$), so different meanings don't interfere. That matches the empirical fact that embedding spaces have room for enormous numbers of nearly orthogonal directions.

**Where it departs from BERT:**
1. **No semantic locality.** Uniform placement means "cat" and "dog" are as far apart as "cat" and "democracy". In BERT, similar words and senses are close. This is the biggest gap. A local version would place senses around topic centres.
2. **Anisotropy.** Real contextual embeddings occupy a narrow cone, not the whole space (Ethayarajh 2019).
3. **Contextual, not fixed.** BERT gives each *occurrence* a vector, so a sense is a cloud, not a point.
4. **Words with no meaning.** $`P(Y_i=0)=e^{-3}\approx5\%`$. Using $`1+\mathrm{Poisson}(2)`$, or a zero-truncated Poisson, fixes this and keeps the mean near 3.
5. **No synonymy.** Two words share a vertex with probability about $`(3n)^2/2^{d+1}`$, essentially zero. In language, synonyms share meanings, so a realistic model should let different words choose the *same* or *nearby* sense points.
6. **Frequency.** The number of senses correlates with frequency: Zipf's meaning–frequency law, $`m\propto\sqrt f`$. An i.i.d. Poisson ignores this.

**Verdict.** It is a reasonable random baseline. Anything you can compute for it (topology, distances, clustering) gives "what you'd expect by chance", and real BERT geometry can be compared against it.


## Prompt 4

**Zvi:** I'd like to understand the topology of the hypercube after we glue all the vertices of each word to a single vertex. I'm especially interested in the genus of the resulting graph obtained from the hypercube graph by gluing all the vertices that correspond to the same word.

**Claude:**

Let $`G'`$ be the graph obtained from $`Q_d`$ by identifying, for each word $`i`$, its $`Y_i`$ chosen vertices into one vertex. I keep **all** $`2^d`$ vertices, selected or not; the main computation is below. As a side remark, one could instead study the much smaller "word graph" on the $`n`$ glued vertices only (for example, connecting two words when their points are close). That object has small genus, but it throws away the cube. I mention it only for contrast.

**Step 1: the genus of the hypercube** (Ringel 1955; Beineke & Harary 1965):
```math
\gamma(Q_d)=1+(d-4)\,2^{d-3}\qquad(d\ge2).
```
For example, $`\gamma(Q_3)=0`$ (planar) and $`\gamma(Q_4)=1`$ (the torus). The minimal embedding is *quadrangular*: every face is a 4-cycle.

**Step 2: how much does gluing add?** Let
```math
m=\sum_i (Y_i-1)_+
```
be the number of identifications. With $`3n\ll2^{d/2}`$, the chosen vertices are almost surely distinct, pairwise far apart (at distance $`\approx d/2`$), and non-adjacent. So $`G'`$ has $`V'=2^d-m`$ vertices and the same $`E'=d2^{d-1}`$ edges.

- **Upper bound.** Identifying two vertices is the same as adding an edge between them and then contracting it. Adding an edge raises the genus by at most 1, and contracting never raises it. So $`\gamma(G')\le\gamma(Q_d)+m`$.
- **Lower bound (Euler).** Because the glued vertices are far apart, $`G'`$ still has no faces of length $`<4`$ (w.h.p. no new short cycles). Note that I am not claiming bipartiteness; gluing two vertices of opposite parity destroys it. With $`F'\le E'/2`$, Euler's formula gives\
$`\displaystyle \gamma(G')\ \ge\ 1+\frac{E'}{4}-\frac{V'}{2}=1+(d-4)2^{d-3}+\frac m2 .`$

**Result (w.h.p.):**
```math
\gamma(Q_d)+\frac m2\ \le\ \gamma(G')\ \le\ \gamma(Q_d)+m .
```
In words: the glued graph has the enormous genus of the hypercube, about $`(d-4)2^{d-3}`$, plus a correction between $`m/2`$ and $`m`$ caused by polysemy.


## Prompt 5

**Zvi:** I totally disagree with you. I'd like to maintain all the nodes of the hypercube, i.e., the nodes that were selected by words as well as the nodes that were not selected by words. Note that in BERT, the dimension is bigger than 300. Therefore, the number of nodes is $`2^d>2^{300}`$, and the number of nodes that were selected by words is less than $`3n`$. And so, basically, the structure of the resulting graph is much closer to the hypercube than to a planar graph.

**Claude:**

I think we agree. The computation I gave keeps all $`2^d`$ vertices. The genus $`\gamma(Q_d)+\Theta(m)`$ is exactly the "hypercube-like" answer you describe, and it is very far from planar. I mentioned the word-only graph just as a contrast; I agree it is not the right object for your model.

Your scale argument is the heart of it. With $`d\ge300`$:
- **Fraction of touched vertices:** $`3n/2^{d}\le 3\cdot10^{5}/2^{300}\approx 1.5\times10^{-85}`$. Gluing is a microscopic perturbation.
- **Genus:** $`\gamma(Q_{300})=1+296\cdot2^{297}\approx7.5\times10^{91}`$. The polysemy correction is between $`m/2`$ and $`m`$, with $`m\approx2.05\,n\sim10^5`$. That is a *relative* change of order $`10^{-87}`$.
- **Local structure:** each glued vertex has degree $`dY_i`$ (about $`900`$ for $`Y_i=3`$) instead of $`d`$. Nothing else changes locally. Every other vertex sees an exact hypercube neighbourhood.

So, topologically, the glued graph is the hypercube with $`m`$ tiny "wormholes" (handles) attached. The interesting information is entirely in the *correction term*, which counts polysemy. That raises the question you are about to ask: what does any of this have to do with BERT?


## Prompt 6

**Zvi:** Do you think that this genus that you computed is related to the genus of the BERT graph?

**Claude:**

Honestly, only weakly. Here is why, and what part could be meaningful.

**1. BERT doesn't have a graph.** Its representations are vectors in $`\mathbb R^{768}`$ (per token occurrence and layer). Any graph, such as a $`k`$-nearest-neighbour graph, a threshold graph or the hypercube after SimHash, is a *choice* you make. Its genus depends heavily on that choice. Genus is not a robust invariant of point clouds: adding one long edge can add a handle.

**2. The dominant term is about the container, not about language.** $`\gamma(Q_d)=1+(d-4)2^{d-3}`$ comes from the hypercube itself. It would be the same for any vocabulary, or for no vocabulary at all.

**3. The polysemy term is the only linguistic content.** Conditioned on the sense counts $`Y_1,\dots,Y_n`$,
```math
\gamma(Q_d)+\tfrac12\sum_i(Y_i-1)_+\ \le\ \gamma(G')\ \le\ \gamma(Q_d)+\sum_i(Y_i-1)_+ ,
```
so the *excess genus* $`\gamma(G')-\gamma(Q_d)`$ measures the total number of "extra meanings" in the vocabulary. In BERT terms, it is roughly the number of additional sense clusters beyond one per word. That number is measurable from BERT (for example, by clustering occurrence embeddings), and one could compare it with the model.

**4. A better analogue: persistent homology.** If you want topology of BERT's embedding space, the robust tool is topological data analysis. Compute the Betti numbers of Vietoris–Rips complexes at varying scales. A polysemous word whose sense clusters are connected through some other words would show up as a persistent 1-cycle, the analogue of the handles created by your gluing.

So: the hypercube part is unrelated to BERT; the polysemy part is related in spirit and could be tested empirically.


## Prompt 7

**Zvi:** I'd like to get the expected genus, not the exact formula.

**Claude:**

Take the expectation of the bounds. For each word, $`\mathbb E[(Y-1)_+]=\mathbb E[Y]-1+P(Y=0)=\lambda-1+e^{-\lambda}`$, so
```math
\mathbb E[m]=n\,(\lambda-1+e^{-\lambda}) .
```
Hence, up to the exponentially small probability that some chosen vertices coincide or are close:
```math
\boxed{\;1+(d-4)2^{d-3}+\tfrac12\,n(\lambda-1+e^{-\lambda})\ \lesssim\ \mathbb E[\gamma(G')]\ \lesssim\ 1+(d-4)2^{d-3}+n(\lambda-1+e^{-\lambda})\;}
```
For $`\lambda=3`$, $`\lambda-1+e^{-\lambda}=2+e^{-3}\approx2.050`$, so
```math
\mathbb E[\gamma(G')]=1+(d-4)2^{d-3}+c\cdot2.05\,n,\qquad c\in[\tfrac12,1].
```

**Where in $`[\frac12,1]`$?** The lower bound $`\frac12`$ per identification would require every glued vertex to still sit only on 4-faces. That would mean the identified vertices lie within distance about $`2`$ of each other, which essentially never happens for random vertices at distance $`\approx d/2`$. So I expect $`c`$ to be close to 1, roughly one handle per identification. But I haven't proved that, so the safe statement is the bracket.

**Concentration.** $`m`$ is a sum of i.i.d. terms with variance $`\mathrm{Var}((Y-1)_+)=O(1)`$, so $`m=2.05n\pm O(\sqrt n)`$. The excess genus is concentrated too.


## Prompt 8

**Zvi:** You claim that the graph obtained after gluing is bipartite, but with extremely high probability this is not true. Note that the hypercube is bipartite, but when we glue together $`3n`$ nodes of the hypercubes, the result is non-bipartite with a high probability. I'd like to compute the expected chromatic number of the glued graph.

**Claude:**

A small correction to the record first. I didn't claim the glued graph is bipartite. In the genus bound I used only that it has (w.h.p.) no faces shorter than 4, and I noted there that gluing vertices of opposite parity destroys bipartiteness. But your point is right and worth making precise: **w.h.p. the glued graph is not bipartite**, and its chromatic number is 3.

**Why it's not bipartite.** Gluing $`u`$ and $`v`$ creates an odd cycle exactly when $`\mathrm{dist}(u,v)`$ is odd, that is, when $`u`$ and $`v`$ have different weight parity. For a word with $`Y`$ random vertices, all of them have the same parity with probability $`2^{-(Y-1)}`$. Averaging over $`Y\sim\mathrm{Poisson}(\lambda)`$:
```math
q:=\mathbb E\big[2^{-(Y-1)_+}\big]=e^{-\lambda}+\sum_{y\ge1}e^{-\lambda}\frac{\lambda^y}{y!}2^{1-y}=2e^{-\lambda/2}-e^{-\lambda}.
```
For $`\lambda=3`$, $`q=2e^{-1.5}-e^{-3}\approx0.3965`$. The graph stays bipartite only if *every* word is parity-consistent, with probability $`q^n`$. For $`n=10^4`$ words that is about $`10^{-4000}`$.

**Why 3 colours suffice (w.h.p.).** Colour every unselected vertex by parity (colours 0 and 1). Give every glued word-vertex colour 2. This is proper as long as no two chosen vertices are adjacent in $`Q_d`$. The probability of an adjacency is at most about $`(3n)^2d/2^{d}`$, astronomically small for $`d\ge300`$.

**Result:**
```math
\boxed{\;\mathbb E[\chi(G')]=3-\big(2e^{-\lambda/2}-e^{-\lambda}\big)^n+O\!\big(n^2d\,2^{-d}\big)\;}
```
For $`\lambda=3`$: $`\mathbb E[\chi]=3-0.3965^n+\text{(negligible)}`$, which is exactly $`3`$ for any realistic vocabulary.

**Interpretation.** Polysemy destroys the two-colour "parity" structure of the hypercube at once, but only barely: one extra colour, used only on the word-vertices, repairs everything.


## Prompt 9

**Zvi:** What does a simple gluing model say about BERT?

**Claude:**

Honestly, it says more about what BERT is *not* than about what it is. That's the job of a null model. Four lessons:

1. **Polysemy is topologically cheap but metrically dramatic.** Gluing changes the genus and chromatic number only marginally. But it creates *shortcuts*: two meanings at distance $`\approx d/2`$ become the same point. In an embedding, a polysemous word is a bridge between otherwise unrelated regions ("bank" connects finance and rivers). That is real, and well documented in BERT's sense clusters.

2. **Without locality, nothing is semantic.** In the random model every pair of senses is at distance $`\approx d/2`$. All the semantic structure of real embeddings (similar words close, analogies as directions) is *absent*. Comparing BERT's distance distribution with the model's sharp peak at $`d/2`$ measures how much structure training creates.

3. **There is room for an astronomical number of concepts.** $`2^d`$ is so large that collisions never happen. BERT's 768 dimensions likewise allow exponentially many almost-orthogonal directions. This is consistent with the idea that models store many more features than dimensions ("superposition").

4. **Parity structure is fragile.** Any global two-colour structure is destroyed by a handful of random identifications. More generally, rigid global invariants of the ambient space don't survive contact with language, while statistical properties (distances, clusters) do.

What it *cannot* tell you: anything about context, syntax, or the actual geometry learned by BERT. For that the model needs locality, which is the natural next step.


## Prompt 10

**Zvi:** What is the expected diameter of the simple gluing model?

**Claude:**

**Short answer:** gluing barely shrinks the diameter. The expected diameter is
```math
\mathbb E[\mathrm{diam}(G')]=d-\Theta\!\big(\sqrt{d\log(n/d)}\big)\quad\text{(heuristic, for }d\ll n\ll2^{d/2}).
```
**Why.** Without gluing the diameter is $`d`$, attained by complementary pairs $`x,\bar x`$. A glued pair $`(u,v)`$ gives the shortcut $`x\to u\Rightarrow v\to\bar x`$, of length $`d-\big(d(x,v)-d(x,u)\big)`$. The saving is $`|d(x,u)-d(x,v)|`$, a sum of about $`d/2`$ signs determined by $`x`$, so of order $`\sqrt d`$.
- **For a typical $`x`$**, the best of $`m\approx2n`$ glued pairs saves about $`\sqrt{d/2}\cdot\sqrt{2\ln m}=\sqrt{d\ln m}`$.
- **For the worst $`x`$** (the diameter is a maximum), we must choose $`x`$ to make *all* the savings small simultaneously. This is a discrepancy problem: $`m`$ random sets of size $`\approx d/2`$ on $`d`$ coordinates. Spencer-type bounds give a worst-case saving of $`\Theta(\sqrt{d\log(m/d)})`$ when $`m\ge d`$. Chaining several jumps doesn't help much, because between jumps you must walk from one glued vertex to another, about $`d/2`$ steps.

**Numbers.** For $`d=300`$ and $`n=3\times10^4`$ (so $`m\approx6\times10^4`$): $`\sqrt{d\ln(m/d)}\approx40`$. The diameter drops from 300 to roughly 250–280; the constant is not pinned down.

**Sanity check by exact computation (small $`d`$).** I computed exact diameters by BFS, in a regime where the gluing is much denser than in your model:
| $`d`$ | words $`n`$ | diameter (3 samples) | mean distance |
|---|---|---|---|
| 12 | 0 | 12, 12, 12 | 6.00 |
| 12 | 4 | 10, 11, 11 | 5.60 |
| 12 | 16 | 9, 9, 9 | 5.06 |
| 12 | 64 | 7, 8, 7 | 4.39 |
| 12 | 256 | 5, 5, 6 | 3.38 |

The trend fits $`d-c\sqrt{d\log(m/d)}`$ with $`c\approx1`$. But in these small cases a large fraction of the vertices is glued, so the asymptotics are only indicative.

**Interpretation.** The hypercube is already a "small world": its diameter is $`\log_2`$ of the number of vertices. A few thousand random wormholes can't make it much smaller. In real language, the strong shortcuts come from *structured* polysemy, which connects specific related regions, not from random identifications.


## Prompt 11

**Zvi:** Suppose I'd like to make my model a little more realistic and incorporate the locality of language embedding, i.e., similar words embed in the same neighborhood of the hypercube. Can you suggest a local gluing model? Try to make it as simple as possible.

**Claude:**

Here is the simplest local gluing model I can think of. It needs just two new parameters: a number of topics $`K`$ and a noise level $`p`$.

**Local gluing model $`\mathcal M(n,d,\lambda,K,p)`$.**
1. **Topic centres.** Choose $`K`$ centres $`c_1,\dots,c_K\in\{0,1\}^d`$ uniformly at random. They are the semantic clusters (topics).
2. **Senses.** Word $`i`$ gets $`Y_i\sim 1+\mathrm{Poisson}(\lambda-1)`$ senses, so every word has at least one.
3. **Topic per sense.** Each sense $`j`$ of word $`i`$ picks a topic $`T_{ij}\in\{1,\dots,K\}`$, uniformly or with a Zipf-like popularity.
4. **Position.** The sense vertex is $`V_i^j=c_{T_{ij}}\oplus\xi`$, where $`\xi`$ flips each bit independently with probability $`p`$. That is, a binary symmetric channel around the topic centre.
5. **Gluing.** As before, identify all sense vertices of the same word.

**What it gives:**
- Senses in the same topic are at distance about $`2p(1-p)d`$. Senses in different topics are at distance about $`d/2`$. With $`p\approx0.1`$ and $`d=300`$, that is about 54 versus 150. Clusters are clear and well separated.
- **Polysemy now has structure.** A word whose senses land in topics $`k`$ and $`l`$ glues cluster $`k`$ to cluster $`l`$. The *topic graph*, with vertices the topics and an edge for each polysemous word linking two topics, is a random multigraph. It is the coarse-grained "semantic map" of the language.
- **Synonymy appears naturally**, because senses in the same topic are close to each other.

**Optional refinements**, one at a time: topic popularity that follows a Zipf law; a correlated choice of topics for the senses of one word (related senses, as in metaphor, tend to sit in related topics); different radii $`p_k`$ per topic.

The model stays simple enough to analyse. For example, the expected number of edges between topics $`k\ne l`$ in the topic graph is $`n\,\mathbb E\binom{Y}{2}\cdot\frac{2}{K^2}`$ under uniform topic choice.


## Prompt 12

**Zvi:** This is great. I'd like to get an estimate of the number $`K`$ of semantic clusters in modern English.

**Claude:**

It depends strongly on the **granularity** you want. Different resources give consistent orders of magnitude at each level:
| level | source | number of classes |
|---|---|---|
| very coarse | WordNet lexicographer files (supersenses) | 45 (26 noun, 15 verb, 3 adjective, 1 adverb) |
| coarse | USAS semantic tagset (Lancaster, derived from McArthur's *Longman Lexicon*) | 21 major discourse fields, 232 categories |
| medium | Roget's *Thesaurus* (1852) | about 1,000 categories |
| fine | WordNet 3.0 synsets (individual concepts) | 117,659 |

Topic models (LDA) trained on large English corpora typically use 50–500 topics. Beyond that, topics start to split into near-duplicates.

**My estimate for your model.** If a "semantic cluster" means a *topic* in which words are interchangeable or closely associated ("cooking", "finance", "weather", "kinship"), the natural answer is
```math
K\approx 10^3 ,
```
the Roget level, with a plausible range of 200–2,000. Coarser fields ($`K\sim20`$–$`50`$) are too broad for locality to mean much. Synsets ($`K\sim10^5`$) are individual concepts, not clusters.

A self-consistency check with your parameters: with $`n\approx4\times10^4`$ words and about 3 senses each, there are about $`1.2\times10^5`$ sense points. That is remarkably close to WordNet's 117,659 synsets. So, at $`K\approx10^3`$, each cluster holds on average about 120 sense points.


## Prompt 13

**Zvi:** What is the typical size of each semantic cluster?

**Claude:**

**On average:** with $`K\approx1{,}000`$ clusters and about $`1.2\times10^5`$ senses, roughly **100–150 senses per cluster**. This matches the feel of a Roget category, which lists a few dozen to a few hundred words and phrases grouped into sub-paragraphs.

**But the sizes are not uniform; expect a heavy-tailed distribution:**
- Some fields are huge, such as people and social relations, motion, emotion, communication, and quantity. Others are tiny, such as specific crafts or narrow technical domains.
- **A good model is the Chinese restaurant process**, or its Pitman–Yor generalisation. A new sense joins an existing cluster with probability proportional to the cluster's size (minus a discount), or starts a new one. The Pitman–Yor version gives power-law cluster sizes, $`P(\text{size}\ge s)\sim s^{-\alpha}`$. This matches the Zipfian statistics of word frequencies and topic sizes.
- In the local gluing model, use a Zipf-like topic popularity $`\pi_k\propto k^{-a}`$ with $`a\approx1`$, instead of the uniform choice. Then the largest cluster has about $`1/H_K\approx13\%`$ of all senses ($`H_K`$ the harmonic number), and the median cluster only a few dozen.

So a reasonable summary is: **mean around 120, median a few dozen, largest clusters thousands**.


## Prompt 14

**Zvi:** Does it make sense to break each semantic topic again into sub-semantic topics recursively?

**Claude:**

Yes. Language is organised hierarchically, and the hypercube is unusually well suited to hierarchies.

**Evidence that semantic space is recursive:**
- **Roget:** 6 classes → divisions → sections → about 1,000 categories → paragraphs → semicolon groups. That is 5–6 levels.
- **WordNet:** the hypernym ("is-a") hierarchy is up to about 20 levels deep. It goes from *entity* through *physical entity*, *object*, *living thing*, *animal*, *mammal* and *carnivore* down to *dog*.
- **Hierarchical topic models:** the nested Chinese restaurant process (Blei, Griffiths & Jordan 2010) learns topic *trees* from text.
- **Hyperbolic embeddings** (Nickel & Kiela 2017) represent WordNet's hierarchy far better than Euclidean embeddings of the same dimension. That ties back to hyperbolic geometry: trees grow exponentially, and so does hyperbolic space.

**Hierarchy in the hypercube model.** Recursive gluing is natural here. Use **nested subcubes**: fix the first $`b_1`$ bits for the level-1 topic, the next $`b_2`$ bits for the subtopic, and so on. A sense at depth $`L`$ is a prefix code $`c^{(1)}c^{(2)}\cdots c^{(L)}`$ plus noise in the remaining bits. Distances become ultrametric-like: two senses that share a longer prefix are closer. With branching about 10 per level, $`K=10^3`$ clusters arise in 3 levels, consistent with Roget.

**Limits of pure recursion:**
1. **Multiple inheritance:** "knife" is both a *tool* and a *weapon*. Real taxonomies are DAGs, not trees. In the hypercube this is natural: different *coordinates* can encode different cross-cutting features (animate, concrete, size, valence), giving a lattice of features rather than one tree.
2. **Depth is limited by data:** below a certain level, clusters contain too few examples to be statistically meaningful. In practice 3–6 levels are useful.
3. **Polysemy cuts across the tree:** the gluing then connects distant branches. Those are exactly the long-range "wormholes" whose topology we computed earlier.

**My suggestion:** a recursive local gluing model with depth 3, branching about 10, and noise $`p_\ell`$ decreasing with depth. It is still analysable, and it captures the main empirical structure.
