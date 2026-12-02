# Distributed Stable Matching

*Critical Thinking and AI Mistakes — Distributed Stable Matching*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what the stable matching problem is?

**ChatGPT:**

Given two sets of participants, each with strict preferences over the other set, a perfect matching is stable if there is no pair who both prefer each other to their assigned partners. The test concerns mutual preference: one person wanting to switch is insufficient.

## Prompt 2

**Zvi:** Can you write a function in Wolfram Mathematica that takes as input two $n\times n$ matrices, $\mathit{Man}$ and $\mathit{Woman}$, and a list of edges representing a matching between the men and the women? Each column of $\mathit{Man}$ describes the preferences of one man, i.e., each column of $\mathit{Man}$ is a permutation, and each column of $\mathit{Woman}$ describes the preferences of one woman. The function outputs true if the matching is stable and false otherwise. If the matching is not stable, the function reports all blocking edges.

**ChatGPT:**

I interpret column $i$ as IDs ordered from best to worst, and edges as lists {man,woman} numbered from one. The function returns True when stable. Otherwise it returns the blocking pairs alongside False. 
~~~wolfram
stableQ[men_, women_, pairs_] := Module[{n = Length[men], m, w, mr, wr, blocks},
  If[Sort[First /@ pairs] != Range[n] || Sort[Last /@ pairs] != Range[n], Return[$Failed]];
  m = Last /@ SortBy[pairs, First];
  w = First /@ SortBy[pairs, Last];
  mr = Ordering /@ Transpose[men]; wr = Ordering /@ Transpose[women];
  blocks = Select[Tuples[Range[n], 2], Function[e, With[{i=e[[1]], j=e[[2]]},
    mr[[i,j]] < mr[[i,m[[i]]]] && wr[[j,i]] < wr[[j,w[[j]]]]]]];
  If[blocks === {}, True, {False, blocks}]]
~~~
For example, with both preference tables having columns {1,2}, the crossed matching {{1,2},{2,1}} has blocking pair {1,1}.

## Prompt 3

**Zvi:** Is there a linear programming formulation of the stable matching problem?

**ChatGPT:**

Yes. Use nonnegative variables $x_{ij}$ with unit row and column sums. For every pair require $x_{ij}+\sum_{j'\succ_i j}x_{ij'}+\sum_{i'\succ_j i}x_{i'j}\ge1$. At an integral point this says that the pair is matched or at least one member already has a better partner. For strict complete preferences in the bipartite model these inequalities describe the stable matching polytope.

## Prompt 4

**Zvi:** Can you explain what the LP-type method is for solving linear programming problems?

**ChatGPT:**

An LP-type problem has a value for each subset of constraints satisfying monotonicity and locality, and a small basis determining the value. Randomized incremental algorithms exploit a bound on the largest basis. Merely writing a matching problem as an LP does not establish a small constant combinatorial dimension.

## Prompt 5

**Zvi:** Consider the stable matching problem in the distributed setting. In this case, the communication graph is $G(V,E)=K_{n,n}$. Each node knows its own preferences. The $i$th node on the left side is called $\mathit{Man}_i$, and the $i$th node on the right side is called $\mathit{Woman}_i$. Each node $v\in V$ has its own probability distribution $\pi_v(t)$ at time $t$. Each man node selects one woman at random according to its distribution $\pi_v(t)$. Each man then proposes to his chosen woman, and each woman chooses a man from the offers she receives according to her preferences, rejecting the rest. Then we extend the matching to a maximum matching by randomly matching the unmatched women and men. Assume that this can be done in one round. Once we have a maximum matching, each node can verify locally whether the matching is stable. If it is, the node does nothing. If it is not, the node updates its distribution by halving the probabilities of nodes that are not stable and doubling the probabilities of nodes that are stable, i.e., the probabilities of blocking edges are multiplied by 2. 
 Can you write a function that takes the preference matrices $\mathit{Man}$ and $\mathit{Woman}$ and the distribution matrices $\Pi_{\mathit{man}}(t)$ and $\Pi_{\mathit{woman}}(t)$, where the $i$th column $\pi_{i,\mathit{man}}(t)$ of $\Pi_{\mathit{man}}(t)$ describes the distribution of man $i$ and the $i$th column $\pi_{i,\mathit{woman}}(t)$ of $\Pi_{\mathit{woman}}(t)$ describes the distribution of woman $i$? The output of the function should be the matrices $\Pi_{\mathit{man}}(t+1)$ and $\Pi_{\mathit{woman}}(t+1)$.

**ChatGPT:**

Your description gives two competing update directions. I use the explicit final convention: multiply weights on blocking edges by two and the other weights of an affected node by one-half, then normalize. Receivers choose their favorite proposer, so their distributions are updated but do not govern acceptance in this version. Here is one round (with valid permutation columns and positive probability columns). 
~~~wolfram
round[men_, women_, pm_, pw_] := Module[{n=Length[men],offer,rank,m,w,free,rem,b,m2=pm,w2=pw,hit},
  offer=Table[RandomChoice[pm[[All,i]]->Range[n]],{i,n}];
  rank=Ordering /@ Transpose[women]; m=ConstantArray[0,n];
  Do[With[{cand=Flatten@Position[offer,j]},If[cand=!={},m[[First@MinimalBy[cand,rank[[j,#]]&]]]=j]],{j,n}];
  free=Flatten@Position[m,0]; rem=RandomSample@Complement[Range[n],m]; If[free=!={},m[[free]]=rem];
  b=stableQ[men,women,Transpose[{Range[n],m}]]; If[b===True,Return[{pm,pw}]];
  hit=b[[2]];
  Do[With[{partners=Cases[hit,{i,j_}:>j]},If[partners=!={},m2[[All,i]]=Normalize[pm[[All,i]] Table[If[MemberQ[partners,j],2,1/2],{j,n}],Total]]],{i,n}];
  Do[With[{partners=Cases[hit,{i_,j}:>i]},If[partners=!={},w2[[All,j]]=Normalize[pw[[All,j]] Table[If[MemberQ[partners,i],2,1/2],{i,n}],Total]]],{j,n}];
  {m2,w2}]
~~~
This is Wolfram Language source; the sampling and assignment syntax has not been runtime-tested here.

## Prompt 6

**Zvi:** Can you analyze the time complexity of such an algorithm?

**ChatGPT:**

The conceptual round can use $O(n^2)$ local preference comparisons and dense weight updates if ranks and a Boolean blocking matrix are indexed in advance. The direct list scans above may cost more. Under your one-round completion assumption, with all-to-all rank exchange and sufficient bandwidth, the number of communication phases per trial is constant. An expected bound on trials requires a convergence or hitting-probability argument; the update rule alone supplies neither.

[Dialogue index](README.md)
