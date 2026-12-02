# Distributed Stable Matching

*Critical Thinking and AI Mistakes — Distributed Stable Matching*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what the stable matching problem is?

**Claude:**

The stable matching problem asks how to pair the members of two groups, each of whom ranks the members of the other group, so that no two people would both rather be with each other than with their assigned partners.

**Setup.** There are $`n`$ men and $`n`$ women (the traditional terminology; the same problem models students and schools, doctors and hospitals). Each man ranks all the women in a strict order of preference, and each woman ranks all the men.

**Matching.** A perfect matching pairs each man with exactly one woman.

**Blocking pair.** A man $`m`$ and a woman $`w`$ who are *not* matched to each other form a blocking pair if
- $`m`$ prefers $`w`$ to his current partner, and
- $`w`$ prefers $`m`$ to her current partner.

**Stability.** A matching is stable if it has no blocking pair. Otherwise, $`m`$ and $`w`$ would have an incentive to leave their partners for each other.

**The Gale–Shapley theorem (1962).** A stable matching always exists, and the *deferred acceptance* algorithm finds one:
1. Each free man proposes to the woman he ranks highest among those who haven't rejected him.
2. Each woman keeps the best proposal she has received so far (tentatively) and rejects the others.
3. Repeat until no man is free.

It terminates after at most $`n^2`$ proposals. The result is *man-optimal*: every man gets the best partner he can have in any stable matching, and every woman gets the worst partner she can have in any stable matching.

**Applications.** The National Resident Matching Program for doctors in the US uses a variant, as do school choice systems in New York and Boston. Lloyd Shapley and Alvin Roth received the 2012 Nobel Memorial Prize in Economics for this theory and its applications.

![Two columns of six nodes with their preference lists printed beside them and six lines showing the stable matching.](fig/mistakes-distributed-stable-matching-p01-1.svg)

*Figure 1. A random instance with six men (blue) and six women (orange), each listing the other side from best to worst. Men propose in order of preference and women keep the best offer so far; the result has no blocking pair, a man and a woman who both prefer each other to their partners.*


## Prompt 2

**Zvi:** Can you write a function in Wolfram Mathematica that takes as input two $`n\times n`$ matrices, $`\mathit{Man}`$ and $`\mathit{Woman}`$, and a list of edges representing a matching between the men and the women? Each column of $`\mathit{Man}`$ describes the preferences of one man, i.e., each column of $`\mathit{Man}`$ is a permutation, and each column of $`\mathit{Woman}`$ describes the preferences of one woman. The function outputs true if the matching is stable and false otherwise. If the matching is not stable, the function reports all blocking edges.

**Claude:**

Here's a Mathematica function that checks stability and reports blocking pairs. I've followed your conventions: column $`j`$ of `man` is man $`j`$'s preference list (first entry = most preferred woman), and similarly for `woman`.

```mathematica
(* man[[k, j]]   = the k-th most preferred woman of man j
   woman[[k, j]] = the k-th most preferred man of woman j
   matching      = list of edges {m, w}                     *)
stableMatchingQ[man_?MatrixQ, woman_?MatrixQ, matching_List] :=
 Module[{n = Length[man], rankM, rankW, pM, pW, rM, rW, blocking},
  (* rankM[[m, w]] = position of woman w in man m's list (1 = best) *)
  rankM = Table[Ordering[man[[All, m]]], {m, n}];
  rankW = Table[Ordering[woman[[All, w]]], {w, n}];
  pM = Association[Rule @@@ matching];               (* man   -> woman *)
  pW = Association[Rule @@@ (Reverse /@ matching)];  (* woman -> man   *)
  (* rank of the current partner; an unmatched person ranks it as n + 1 *)
  rM[m_] := With[{w = Lookup[pM, m, None]}, If[w === None, n + 1, rankM[[m, w]]]];
  rW[w_] := With[{m = Lookup[pW, w, None]}, If[m === None, n + 1, rankW[[w, m]]]];
  blocking = Select[Tuples[{Range[n], Range[n]}],
    Function[e, With[{m = e[[1]], w = e[[2]]},
      Lookup[pM, m, None] =!= w &&
      rankM[[m, w]] < rM[m] &&      (* m prefers w to his partner *)
      rankW[[w, m]] < rW[w]]]];     (* w prefers m to her partner *)
  If[blocking === {}, True, {False, blocking}]
 ]
```

**How it works.** `Ordering` applied to a permutation gives its inverse, so `rankM[[m, w]]` is the rank of woman $`w`$ in man $`m`$'s list. A pair $`(m,w)`$ blocks if they aren't matched and each ranks the other above their current partner. Checking all pairs takes $`O(n^2)`$ time after the $`O(n^2)`$ preprocessing.

**A small test.**
```mathematica
man   = {{1, 2}, {2, 1}};   (* man 1: w1 > w2;  man 2: w2 > w1 *)
woman = {{2, 1}, {1, 2}};   (* woman 1: m2 > m1; woman 2: m1 > m2 *)
stableMatchingQ[man, woman, {{1, 1}, {2, 2}}]   (* True: men get their first choices *)
stableMatchingQ[man, woman, {{1, 2}, {2, 1}}]   (* True: women get their first choices *)
```
Both matchings are stable, which illustrates that a problem can have several stable matchings (the man-optimal and the woman-optimal).

Please run it on a few more examples, including unstable ones, to make sure it behaves as you expect; I haven't executed this code.


## Prompt 3

**Zvi:** Is there a linear programming formulation of the stable matching problem?

**Claude:**

Yes. Stable matchings can be described exactly by a linear program whose feasible region is a polytope with integral vertices. The formulation is due to John Vande Vate (1989), with a simpler description by Uriel Rothblum (1992).

**Variables.** $`x_{mw}\ge0`$ for each man $`m`$ and woman $`w`$, intended as 1 if they're matched and 0 otherwise.

**Constraints**
1. Each person is matched at most once:
   ```math
   \sum_{w}x_{mw}\le1\ \ \forall m,\qquad \sum_{m}x_{mw}\le1\ \ \forall w.
   ```
2. Stability: for every pair $`(m,w)`$,
   ```math
   x_{mw}+\sum_{w'\succ_m w}x_{mw'}+\sum_{m'\succ_w m}x_{m'w}\ \ge\ 1,
   ```
   where $`w'\succ_m w`$ means $`m`$ prefers $`w'`$ to $`w`$. In words: either $`m`$ and $`w`$ are matched, or $`m`$ is matched to someone he prefers to $`w`$, or $`w`$ is matched to someone she prefers to $`m`$. That's exactly "$`(m,w)`$ is not a blocking pair".

**The key theorem.** The extreme points of this polytope are integral, and they're exactly the stable matchings. So stable matchings can be found by linear programming, and optimizing a linear objective over the polytope gives, for example, the stable matching that maximizes total satisfaction (the "egalitarian" stable matching, also solvable by combinatorial algorithms).

**Why it's interesting.** The LP view explains structural facts: the set of stable matchings forms a distributive lattice (a result attributed to Conway and studied by Knuth), and fractional solutions of the LP have interpretations as probability distributions over stable matchings. Teo and Sethuraman (1998) used the LP to prove results about "median" stable matchings.


## Prompt 4

**Zvi:** Can you explain what the LP-type method is for solving linear programming problems?

**Claude:**

LP-type problems are an abstract framework, introduced by Micha Sharir and Emo Welzl (1992), that captures the combinatorial structure that makes some linear programming algorithms work, and extends them to many non-linear problems.

**Definition.** An LP-type problem is a pair $`(H,w)`$ where $`H`$ is a finite set of constraints and $`w`$ assigns to each subset $`G\subseteq H`$ a value $`w(G)`$ in a totally ordered set (the optimum subject to the constraints in $`G`$), satisfying:
1. **Monotonicity:** if $`F\subseteq G`$, then $`w(F)\le w(G)`$. Adding constraints can't improve the optimum.
2. **Locality:** if $`F\subseteq G`$, $`w(F)=w(G)`$, and adding a constraint $`h`$ changes the value for $`G`$, then it also changes it for $`F`$: $`w(G\cup\{h\})>w(G)\Rightarrow w(F\cup\{h\})>w(F)`$.

A **basis** of $`G`$ is a minimal subset with the same value. The **combinatorial dimension** $`\delta`$ is the maximum size of a basis. For linear programming in $`d`$ variables, $`\delta=d`$.

**Examples.** Linear programming in fixed dimension; the smallest enclosing circle (or ball) of a set of points ($`\delta=3`$ in the plane); the smallest enclosing ellipsoid; distance between polytopes; some problems in robust statistics.

**The algorithms.** The randomized incremental algorithm in the style of Seidel (1991): process constraints in random order, maintain the optimum, and when a new constraint is violated, recompute the optimum recursively with that constraint forced to be tight. For fixed $`\delta`$, the expected running time is linear in $`|H|`$. Matoušek, Sharir and Welzl (1996) refined the analysis to a *subexponential* bound in the dimension, roughly $`e^{O(\sqrt{\delta\log |H|})}`$ for linear programming, and Kalai found a similar subexponential simplex variant independently. Clarkson's algorithms (1995) use random sampling in a related way.

**Relation to stable matching.** The stable matching LP has $`n^2`$ variables, so its dimension isn't small, and LP-type methods aren't the natural tool for it: Gale–Shapley is far faster. LP-type methods shine when the dimension is small and the number of constraints is huge.


## Prompt 5

**Zvi:** Consider the stable matching problem in the distributed setting. In this case, the communication graph is $`G(V,E)=K_{n,n}`$. Each node knows its own preferences. The $`i`$th node on the left side is called $`\mathit{Man}_i`$, and the $`i`$th node on the right side is called $`\mathit{Woman}_i`$. Each node $`v\in V`$ has its own probability distribution $`\pi_v(t)`$ at time $`t`$. Each man node selects one woman at random according to its distribution $`\pi_v(t)`$. Each man then proposes to his chosen woman, and each woman chooses a man from the offers she receives according to her preferences, rejecting the rest. Then we extend the matching to a maximum matching by randomly matching the unmatched women and men. Assume that this can be done in one round. Once we have a maximum matching, each node can verify locally whether the matching is stable. If it is, the node does nothing. If it is not, the node updates its distribution by halving the probabilities of nodes that are not stable and doubling the probabilities of nodes that are stable, i.e., the probabilities of blocking edges are multiplied by 2.

Can you write a function that takes the preference matrices $`\mathit{Man}`$ and $`\mathit{Woman}`$ and the distribution matrices $`\Pi_{\mathit{man}}(t)`$ and $`\Pi_{\mathit{woman}}(t)`$, where the $`i`$th column $`\pi_{i,\mathit{man}}(t)`$ of $`\Pi_{\mathit{man}}(t)`$ describes the distribution of man $`i`$ and the $`i`$th column $`\pi_{i,\mathit{woman}}(t)`$ of $`\Pi_{\mathit{woman}}(t)`$ describes the distribution of woman $`i`$? The output of the function should be the matrices $`\Pi_{\mathit{man}}(t+1)`$ and $`\Pi_{\mathit{woman}}(t+1)`$.

**Claude:**

Here's an implementation of one round of the process you describe. Before the code, two points in the update rule need a decision, so I'll state the interpretation I used.

**Interpretation of the update.** You wrote that probabilities of blocking edges are multiplied by 2. I implemented: for each node, the probabilities of the partners with whom it forms a blocking pair are multiplied by a factor `up` (default 2), the probability of its current partner, if that partner is involved in instability, is multiplied by `down` (default 1/2), and then the distribution is renormalized so it sums to 1. If you want only the doubling, set `down = 1`.

**The women's distributions.** In the protocol as described, only men use their distributions to propose; women choose deterministically by preference. I update the women's distributions symmetrically anyway, so they're available if you later let women propose in alternate rounds.

```mathematica
(* Preferences: column j of man is man j's ranking of women (best first).
   Distributions: column j of piMan is man j's probability vector over women. *)
distributedRound[man_, woman_, piMan_, piWoman_, up_: 2, down_: 1/2] :=
 Module[{n = Length[man], rankM, rankW, choice, offers, accepted,
   freeM, freeW, matching, pM, pW, blocking, newM = piMan, newW = piWoman},
  rankM = Table[Ordering[man[[All, m]]], {m, n}];
  rankW = Table[Ordering[woman[[All, w]]], {w, n}];
  (* 1. each man samples a woman from his distribution *)
  choice = Table[RandomChoice[piMan[[All, m]] -> Range[n]], {m, n}];
  (* 2. each woman keeps her most preferred proposer *)
  offers = GroupBy[Transpose[{Range[n], choice}], Last -> First];
  accepted = KeyValueMap[Function[{w, ms}, {First@MinimalBy[ms, rankW[[w, #]] &], w}], offers];
  (* 3. complete to a perfect matching at random *)
  freeM = Complement[Range[n], accepted[[All, 1]]];
  freeW = Complement[Range[n], accepted[[All, 2]]];
  matching = Join[accepted, Transpose[{freeM, RandomSample[freeW]}]];
  pM = Association[Rule @@@ matching];
  pW = Association[Rule @@@ (Reverse /@ matching)];
  (* 4. local stability check: blocking pairs *)
  blocking = Select[Tuples[{Range[n], Range[n]}],
    Function[e, With[{m = e[[1]], w = e[[2]]},
      pM[m] =!= w && rankM[[m, w]] < rankM[[m, pM[m]]] &&
      rankW[[w, m]] < rankW[[w, pW[w]]]]]];
  If[blocking === {}, Return[{piMan, piWoman, matching, True}]];
  (* 5. multiplicative update at the nodes involved in blocking pairs *)
  Do[With[{m = e[[1]], w = e[[2]]},
     newM[[w, m]] *= up;  newM[[pM[m], m]] *= down;
     newW[[m, w]] *= up;  newW[[pW[w], w]] *= down], {e, blocking}];
  newM = Transpose[Normalize[#, Total] & /@ Transpose[newM]];
  newW = Transpose[Normalize[#, Total] & /@ Transpose[newW]];
  {newM, newW, matching, False}
 ]
```

The function returns $`\Pi_{\mathit{man}}(t+1)`$, $`\Pi_{\mathit{woman}}(t+1)`$, the matching produced in this round, and whether it was stable. To run the process, iterate it, starting from uniform distributions `ConstantArray[1/n, {n, n}]`, until the last component is `True`.

I haven't executed this code, so please test it on small instances; the `Do` loop applies the update once per blocking pair, so a node in several blocking pairs gets several multiplications, which you may or may not want.


## Prompt 6

**Zvi:** Can you analyze the time complexity of such an algorithm?

**Claude:**

Here's an analysis, separating the cost of one round from the number of rounds.

**Cost of one round**
- *Local computation:* each man samples in $`O(n)`$ (or $`O(\log n)`$ with preprocessing); each woman picks the best of her offers in time proportional to their number. In total $`O(n)`$ for proposals.
- *Completion to a perfect matching:* you assumed this takes one round. In a real distributed system, matching the leftover nodes at random isn't free; it requires coordination, which typically costs more than one round. Let's keep your assumption.
- *Stability check:* a node can tell whether it's in a blocking pair only by knowing, for each potential partner, whether that partner prefers it to their current match. That requires each node to exchange information with all $`n`$ nodes on the other side: $`O(n)`$ messages per node and $`O(n^2)`$ messages per round, in $`O(1)`$ communication rounds on $`K_{n,n}`$.
- *Update:* $`O(n)`$ per node.

So one round costs $`O(1)`$ communication rounds and $`O(n^2)`$ messages in total.

**Number of rounds.** This is the hard part, and I don't know a proof of a good bound. Some observations:

1. **It terminates with probability 1** (if no probability ever becomes zero). Fix any stable matching $`M`$. In each round, the event "every man proposes to his partner in $`M`$" has probability $`\prod_m \pi_m(M(m))>0`$, and then every woman receives exactly one proposal, so $`M`$ is produced. Since rounds are independent given the distributions, the process eventually hits a stable matching.
2. **Without the updates it would be hopeless.** With uniform distributions, that probability is $`n^{-n}`$, so the expected number of rounds to hit a specific stable matching could be enormous. Everything depends on whether the multiplicative updates concentrate probability on stable partners fast enough.
3. **The updates may not concentrate on a stable matching.** The rule increases the probability of proposing to blocking partners. But resolving one blocking pair can create others, which is why the Roth–Vande Vate theorem is needed for random blocking-pair dynamics: Roth and Vande Vate (1990) showed that a process that repeatedly satisfies a randomly chosen blocking pair reaches a stable matching with probability 1. Your process is different (it resamples the whole matching each round), so their theorem doesn't apply directly, and cycling of probability mass among unstable configurations is possible in principle.
4. **Comparison.** Gale–Shapley run distributedly takes $`O(n^2)`$ proposal steps in the worst case, though often far fewer. Floréen, Kaski, Polishchuk and Suomela (2010) showed that truncating Gale–Shapley after a constant number of rounds already gives an *almost stable* matching, with few blocking pairs. Any analysis of your algorithm should compare it with these.

**A good next step** is a simulation: run the process on random preference profiles for $`n=5,10,20,50`$ and plot the number of rounds until stability, and the number of blocking pairs over time. If the rounds grow polynomially, that suggests a conjecture to try to prove; if they explode, the update rule needs changing, for example by also using the women's distributions, or by updating more cautiously, as in the multiplicative weights method.

![Log-log plot: blue proposals near the n ln n line, orange rounds much lower, dashed n squared line above.](fig/mistakes-distributed-stable-matching-p06-1.svg)

*Figure 2. Cost of the proposal algorithm on random preference lists (10 instances per size). The number of proposals grows like n ln n, and the number of synchronous rounds in a distributed version grows much more slowly; the n² worst case needs specially built preferences.*
