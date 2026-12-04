# High-Dimensional Hypercubes

*High-Dimensional Geometry — High-Dimensional Hypercubes*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain to me what a $d$-dimensional hypercube is?

**ChatGPT:**

Start with a point. Make a second copy one unit away and join the two. You have a segment. Repeat with the segment to get a square, and with the square to get a cube. Each repetition adds a coordinate saying which copy you are in.

The solid $d$-cube is $[0,1]^d$. Its graph $H_d$, also called $Q_d$, has one vertex for every binary string of length $d$. An edge flips exactly one bit. There are $2^d$ vertices and $d2^{d-1}$ edges, since each vertex has $d$ neighbors and both endpoints count each edge.

For example, the distance from $0010$ to $1111$ is three. Each of the three differing bits must change, and changing each once suffices. Thus graph distance equals Hamming distance, and the diameter is $d$. Coloring by the parity of the number of ones gives a proper two-coloring. Remember that coloring when we start identifying vertices.

## Prompt 2

**Zvi:** Do you know the neural network called BERT?

**ChatGPT:**

Yes. BERT is a Transformer encoder trained to use surrounding text on both sides of a token. One of its training tasks hides selected tokens and asks the network to predict them. Compare “She deposited the check at the bank” with “She watched the river erode the bank.” The same token can acquire different vectors because the surrounding tokens differ.

In the original BERT-Base architecture each hidden vector has 768 real coordinates. A word can also be broken into several subword tokens. To give one occurrence a binary address, we might average its subword vectors at a chosen layer and take the signs of $d$ fixed projections. With 768 coordinates one can choose 768 sign bits, but that equality is a modeling decision.

Your cube gives us a precise question to ask about the resulting addresses. Do two uses of “bank” referring to rivers tend to be closer to each other than either is to the financial use? That can be measured on held-out sentences.

## Prompt 3

**Zvi:** I'd like to construct a mathematical model similar to BERT. The idea is to embed the set of $n$ words $(w_1,\dots,w_n)$, called the “dictionary” $\mathcal{W}$, in a $d$-dimensional hypercube $H_d$. Each word $w_i$ has a random variable $Y_i\sim\mathrm{Poisson}(\lambda)$ counting the different meanings of $w_i$; usually, we assume that $\lambda=3$. We assume that the $Y_i$ are i.i.d. For each word $w_i$, we select $Y_i$ nodes of the hypercube $H_d$ independently and uniformly at random. Denote these vertices by

$$

       \vec{v}_i =(V_i^1,\dots,V_i^{Y_i}).
    
$$

Does this model make sense for a language model in the spirit of BERT?

**ChatGPT:**

Yes, as a baseline for testing what random placement alone can explain. A word owns several addresses, and the number of addresses varies across words. Two consequences of your assumptions will help us interpret the results.

First, $P(Y_i=0)=e^{-3}\approx0.0498$. In a dictionary of 100,000 words we expect about 4,979 words with no address. If every entry needs a meaning, $1+\mathrm{Poisson}(2)$ preserves mean three and guarantees an address. I will keep your original Poisson law for the calculations below.

Second, two independently chosen addresses have distance $D\sim\mathrm{Binomial}(d,1/2)$, since each coordinate differs with probability one half. At $d=768$ the mean is 384 and the standard deviation is about 13.86. This prediction is identical for two meanings of one word, two synonyms, and two unrelated words. The word labels carry the entire association.

To turn the model into a predictor we would also need a rule assigning a meaning to an occurrence given its context. For now the model generates a random geometry whose predictions can be compared with contextual embeddings.

## Prompt 4

**Zvi:** I'd like to understand the topology of the hypercube after we glue all the vertices of each word to a single vertex. I'm especially interested in the genus of the resulting graph obtained from the hypercube graph by gluing all the vertices that correspond to the same word.

**ChatGPT:**

I will take genus to mean the minimum number of handles on a closed orientable surface needed to draw the graph without crossings. Keep the entire cube. Identify all addresses of each word, taking the transitive closure if two words share an address. For graph statistics discard loops and combine parallel edges. Let $R$ count the actual reduction in vertex count.

We can derive the starting genus for $d\ge2$:

$$
g_0=1+(d-4)2^{d-3}.
$$

Indeed the cube is bipartite, so a cellular embedding has faces of length at least four. With $V=2^d$ and $E=d2^{d-1}$, Euler's formula gives $g\ge1-V/2+E/4$. To attain this bound for $d\ge3$, cyclically order the coordinate directions $1,\ldots,d$ around every even vertex and reverse that order around every odd vertex. Following a face alternates two consecutive coordinate directions. Flipping each twice closes a square. Thus all faces have length four. The case $d=2$ is the plane square.

For an upper bound, draw a new edge between two vertices to be identified, using at most one extra handle, and contract that edge. Repeat $R$ times. This proves $g\le g_0+R$. A matching lower estimate requires checking whether gluing has created short faces or removed edges. Those are precisely the events that become rare in your high-dimensional model.

## Prompt 5

**Zvi:** I totally disagree with you. I'd like to maintain all the nodes of the hypercube, i.e., the nodes that were selected by words as well as the nodes that were not selected by words. Note that in BERT, the dimension is bigger than 300. Therefore, the number of nodes is $2^d>2^{300}$, and the number of nodes that were selected by words is less than $3n$. And so, basically, the structure of the resulting graph is much closer to the hypercube than to a planar graph.

**ChatGPT:**

Your insistence on retaining the unused vertices gives a particularly sharp result. Write $M=\sum_iY_i$. Then $M\sim\mathrm{Poisson}(3n)$, so $3n$ is its mean. The number of distinct selected sites is at most $M$ and can exceed $3n$. What matters is how rarely any two selections are close.

Suppose all selected addresses are pairwise at distance at least four. Adjacent selected vertices cannot create a loop. Two selected vertices cannot share a neighbor, so no edges merge. A triangle in the quotient would have to pass through one merged vertex, since distinct merged vertices are nonadjacent. Lifting it back gives either an original triangle or a three-edge path between selected sites. Both are impossible. The quotient is also bridgeless because the original square cycles survive under this separation condition.

We may therefore apply the four-edge face bound again with $V'=2^d-R$ and $E'=d2^{d-1}$. Together with the handle construction this gives

$$
g_0+\lceil R/2\rceil\ \le g\le g_0+R.
$$

For $d=300$ the starting genus is $1+296\cdot2^{297}$. Even a few hundred thousand identifications make a tiny relative change. The same argument permits odd cycles of length five or more. We used absence of triangles, a weaker condition than bipartiteness.

## Prompt 6

**Zvi:** Do you think that this genus that you computed is related to the genus of the BERT graph?

**ChatGPT:**

It is the genus of a graph we have chosen to build from a representation. BERT supplies contextual vectors. A graph could connect tokens by attention, connect nearby vectors by similarity, or include every one of the $2^d$ binary addresses as you propose. These choices give different surfaces even when the vectors come from exactly the same sentences.

I would compare the **change in genus** $g-g_0$ under two placements with identical word multiplicities. One uses your uniform draws. The other uses addresses obtained from a fixed BERT layer and fixed projection rule. If both placements satisfy our separation condition, their genus changes are confined to the same factor-of-two range for a given $R$.

There is a cheaper way to detect a departure from the uniform model. Count same-word pairs at distances one, two and three. These are the distances at which loops, shared neighbors and triangles first become possible. Computing those counts requires only the selected addresses. It avoids ever constructing $2^{768}$ vertices and identifies specific words responsible for local changes.

## Prompt 7

**Zvi:** I'd like to get the expected genus, not the exact formula.

**ChatGPT:**

We can bound the expectation including the rare failures of separation. Put $\mu=3n$ and let $R_0=\sum_i(Y_i-1)_+$ be the number of identifications we would make if all draws were distinct. Each nonempty word keeps one representative, so

$$
r=\mathbb E R_0=n(3-1+e^{-3})\approx2.049787n.
$$

Write $B$ for the event that some pair of draws is at distance at most three, including duplicates. For a particular pair the probability is $b=2^{-d}\sum_{j=0}^3\binom dj$. Conditional on $M$, a union bound gives $P(B\mid M)\le\binom M2 b$. Thus $P(B)\le\mu^2 b/2$.

A rare event still needs a bound on its cost. Delete the selected sites from the original cube. The remaining induced graph sits inside the quotient. Rebuilding the cube from that subgraph takes at most $dM$ edges and hence at most $dM$ additional handles. Thus even on $B$ we have $g\ge g_0-dM$. On the good event $R=R_0$, and always $R\le R_0\le M$. Combining gives

$$
g_0+\frac r2-\left(d+\frac12\right)\frac{b(\mu^3+2\mu^2)}2
\le\mathbb E g\le g_0+r.
$$

Here we used $\mathbb E[M\binom M2]=(\mu^3+2\mu^2)/2$, from the Poisson factorial moments. With $n=100{,}000$ and $d=300$, the bad-event probability is below $10^{-73}$. The expected genus increase lies between approximately 102,489 and 204,979 handles, with rounding outward. The midpoint of those bounds would require an additional assumption to serve as a point prediction.

## Prompt 8

**Zvi:** You claim that the graph obtained after gluing is bipartite, but with extremely high probability this is not true. Note that the hypercube is bipartite, but when we glue together $3n$ nodes of the hypercubes, the result is non-bipartite with a high probability. I'd like to compute the expected chromatic number of the glued graph.

**ChatGPT:**

You are right about parity. Identifying vertices of opposite parity forces a conflict with the cube's unique two-coloring whenever the identification preserves all edges. We can go further and show why **three colors suffice with overwhelming probability**.

![The six vertices left after identifying opposite corners of a cube form a hexagon, with the merged corner adjacent to all six.](figures/hypercube-gluing.svg)

*In $Q_3$, merge 000 and 111 into the central vertex. Each rim edge now lies in a triangle with the center. This small example illustrates the parity obstruction. In higher dimensions the odd cycle can be much longer.*

For each word, Poisson splitting gives independent even and odd counts, each of mean $3/2$. The probability that at least one count is zero is $q=2e^{-3/2}-e^{-3}\approx0.396473$. All $n$ words respect parity with probability $q^n$.

On the separation event from above, a two-coloring of the quotient would pull back to a two-coloring of the original connected cube. It exists exactly when every word respects parity. Otherwise keep the parity colors on the unselected sites and assign every selected class a third color. No two selected sites are adjacent, so this works.

We can even control the expectation on exceptional outcomes. At most $M$ extra colors suffice by giving each selected class its own color. Comparing with the ideal value of two or three gives, for $d\ge2$,

$$
\left|\mathbb E\chi-(3-q^n)\right|
\le\mathbb E[(M+2)\mathbf1_B]
\le \frac b2(\mu^3+4\mu^2).
$$

The last inequality follows by conditioning on $M$ as before. For your sparse regime the expected chromatic number is essentially three. A vanishing fraction of altered vertices changes a global coloring constraint.

## Prompt 9

**Zvi:** What does a simple gluing model say about BERT?

**ChatGPT:**

It gives three predictions to test. Uniform placement puts typical meanings about $d/2$ bits apart. It predicts almost no selected pairs within three flips at the dimensions we considered. And it predicts an almost certain failure of the original parity coloring even while the relative genus change stays tiny.

I would run a permutation test. Freeze the contextual addresses and randomly shuffle their word labels, keeping each word's count. Compare the observed mean within-word distance with the shuffled values. If meanings of the same word cluster unusually closely, the test detects that association even when the entire cloud occupies a narrow part of the cube. A second comparison with fully uniform addresses measures the geometry of the cloud itself.

One modeling choice deserves particular attention. Gluing “bank” puts its river and financial uses at zero graph distance. A shortest path can then jump from one topic to the other for free. That is a prediction about navigation through the dictionary. To test whether a reader or a contextual encoder makes such a jump, compare it with a version where changing senses costs one edge.

## Prompt 10

**Zvi:** What is the expected diameter of the simple gluing model?

**ChatGPT:**

Every original path projects to a walk of at most its old length, so the quotient diameter $D$ is at most $d$. For a lower bound take the opposite corners $0^d$ and $1^d$. Suppose every selected address has weight between $d/2-t$ and $d/2+t$ for some $0<t<d/2$.

Any route using a selected class must first travel at least $d/2-t$ steps to reach a selected address and finally at least $d/2-t$ steps from one to the opposite corner. Even if all intermediate travel were free, the route would cost at least $d-2t$. A route avoiding all selected classes costs at least $d$.

A uniform address has binomial weight. Hoeffding's inequality and the expected number of draws give

$$
(d-2t)\max\{0,1-2\mu e^{-2t^2/d}\}\le\mathbb E D\le d.
$$

For $d=768$, $n=100{,}000$ and $t=90$, the probability factor exceeds $0.9995$, giving an expected diameter above 587 and at most 768. More generally, choosing $t=\sqrt{(d/2)\ln(2\mu d)}$ when it lies in the required range makes the failure bound $1/d$. Thus if $\ln n=o(d)$, the expected diameter divided by $d$ tends to one. This leaves ample room for very short paths between specific words.

## Prompt 11

**Zvi:** Suppose I'd like to make my model a little more realistic and incorporate the locality of language embedding, i.e., similar words embed in the same neighborhood of the hypercube. Can you suggest a local gluing model? Try to make it as simple as possible.

**ChatGPT:**

Choose $K$ binary centers $c_1,\ldots,c_K$. Give each word a home topic $k$. For each meaning copy its home center, then flip each bit independently with probability $p<1/2$. Glue the resulting addresses exactly as before. A single parameter $p$ now controls how far meanings wander.

The expected distance from a center is $dp$. Two independent meanings from the same center differ in a coordinate if exactly one flips it, giving mean distance $2dp(1-p)$. For centers $h$ bits apart, the expected distance becomes

$$
2dp(1-p)+h(1-2p)^2.
$$

Indeed, on the $h$ initially differing coordinates the probability of disagreement changes from $2p(1-p)$ to $1-2p(1-p)$. For $d=768$ and $p=0.05$, the within-topic mean is 72.96. Two centers 384 bits apart give mean distance 384.

To accommodate “bank,” let each meaning independently switch to a different topic with a small probability $\varepsilon$ before applying the flips. A word can then connect remote regions. The separation estimates from the uniform model must be recomputed because draws sharing a center are now more likely to be near one another.

## Prompt 12

**Zvi:** This is great. I'd like to get an estimate of the number $K$ of semantic clusters in modern English.

**ChatGPT:**

I would start the experiment at **$K=1{,}000$** for a medium-grained model and repeat it at 250 and 4,000. These are proposed resolutions for a sensitivity analysis. The number of clusters in modern English depends on the vocabulary, corpus, and what counts as the same topic. “Transport” might occupy one cluster in a news classifier while a technical dictionary separates rail signaling, ship navigation and aircraft control.

Your manuscript cites Roget's thesaurus, McArthur's *Longman Lexicon of Contemporary English* and the UCREL Semantic Analysis System. Their category systems suggest ways to define a level of detail. A defensible empirical estimate would first fix a modern corpus and a rule for turning occurrences into sense representatives.

For the binary model we can then fit centers and mixing weights on training data. For address $x$ the fitted probability is $\sum_k \pi_k p^{h_k}(1-p)^{d-h_k}$, where $h_k$ is its distance to center $k$. Compare average negative log probability on held-out documents across candidate values of $K$. Choose the smallest value within one estimated standard error of the best score, then check how stable the topics are across samples. Without those observations I can give a starting scale and a selection rule, but no measured English-wide count.

## Prompt 13

**Zvi:** What is the typical size of each semantic cluster?

**ChatGPT:**

We must decide whether a cluster contains words or meanings. Suppose $n=100{,}000$, $K=1{,}000$ and each word independently chooses a uniform home topic. Then the number of home words in a given cluster is binomial with mean 100 and standard deviation $\sqrt{99.9}\approx10$. About five of those hundred words will typically have zero meanings under the original Poisson assumption.

If all meanings stay in their home topic, let $N$ denote that topic's word count and $S$ its sense count. Conditional on $N$, $S$ is Poisson with mean $3N$. Thus

$$
\mathbb E S=300,\qquad
\mathrm{Var}(S)=3\mathbb E N+9\mathrm{Var}(N)=1199.1.
$$

That gives a standard deviation of about 34.6 senses. Assigning each sense independently to a uniform topic instead would give a Poisson count of mean 300 and standard deviation about 17.3. The same mean can conceal twice the spread.

In an actual corpus I would report the median and interquartile range alongside the mean. A random word encounters a cluster of size $s$ with probability proportional to $s$ times the number of such clusters. A random cluster gives each cluster equal weight. Those two meanings of “typical” can differ substantially.

## Prompt 14

**Zvi:** Does it make sense to break each semantic topic again into sub-semantic topics recursively?

**ChatGPT:**

Yes. We can make depth in the hierarchy correspond to an observable Hamming distance. Start with a root address. For every child independently flip each bit of its parent's address with probability $p$. Repeat down the tree. A sense inherits the address at its leaf, with optional extra noise for individual occurrences.

Suppose two leaves are separated by $\ell$ tree edges through their most recent common ancestor. A coordinate differs exactly when the path contains an odd number of flips. Encoding a flip by $-1$ and a stay by $+1$, the expected product of the signs is $(1-2p)^\ell$. Therefore

$$
\mathbb E\,d_H=\frac d2\big(1-(1-2p)^\ell\big).
$$

At $p=0.05$ and $d=768$, siblings two edges apart have expected distance 72.96. Cousins four edges apart have expected distance about 132.06. Very distant branches approach the uniform baseline of 384. The formula gives a way to see when further distinctions become hard to resolve in a fixed number of bits.

I would split a topic only while its children improve prediction on held-out examples and recur across independent samples. A word may still attach to several leaves. In this construction the hierarchy describes how meanings specialize, while the identifications record which branches share a word. We can now ask whether the observed shortcuts cross more branches than a random reassignment of the same words would predict.

[Dialogue index](README.md)
