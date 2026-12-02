# Backgammon and Stochastic Dynamic Programming

*Graph Algorithms — Backgammon and Stochastic Dynamic Programming*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Are you familiar with the game of backgammon?

**Claude:**

Yes. Backgammon is a two-player race game played on a board of 24 points (narrow triangles), with each player's 15 checkers moving in opposite directions according to rolls of two dice. Each player wants to bring all their checkers into their **home board** (the last six points) and then **bear them off**; the first to bear off all 15 checkers wins.

**Key rules**
- Each die gives a separate move of that many points; doubles are played four times.
- You must use both dice if possible; if only one can be used, you must use the larger.
- A point with two or more opposing checkers is blocked. A single checker (a "blot") can be hit and sent back to the start.
- Bearing off is allowed only when all your checkers are in your home board. A die can bear off a checker exactly that many points from the edge, or a checker from the highest occupied point if the die is larger than every occupied point.
- The **doubling cube** lets players raise the stakes, which adds a layer of decision-making.

**Why it's mathematically interesting:** it's a stochastic game with a huge state space, solved approximately by neural networks (Tesauro's TD-Gammon, 1992, an early landmark of reinforcement learning), while endgames ("bear-offs") are solved exactly by dynamic programming. That endgame is a clean example of a Markov decision process.


## Prompt 2

**Zvi:** The game of backgammon can be divided into two main phases:
the first phase, in which players move their checkers toward their
home board, and the second phase, in which players bear off their
checkers.

I would like to understand the endgame. For simplicity, assume
that the players are completely separated and that all the
remaining checkers are located within their respective home boards.

My goal is to develop a dynamic programming algorithm that
determines the optimal action based on the current board
configuration and the outcome of the dice roll.

Since the number of turns required to bear off all the checkers
is a random variable, our objective is to minimize its expected
value.

As an initial condition, consider a single checker located at
one of the positions $`1,2,\ldots,6`$. The first nontrivial case
involves two checkers.

Can you derive the recursive formula for the expected number
of turns required to bear off two checkers?

**Claude:**

Let me set up the model and then write the recursion.

**Model.** One player, no contact. Points are numbered $`1,\dots,6`$ by distance from the edge ("off" = 0). A state is the multiset of positions of the remaining checkers; with two checkers, write $`(i,j)`$ with $`0\le i,j\le6`$ (0 meaning already borne off). Each turn the player rolls two dice $`(a,b)`$, 36 equally likely ordered outcomes, and plays them by the standard rules: a die $`d`$ moves a checker from $`p`$ to $`p-d`$ if $`p-d\ge1`$, bears it off if $`p=d`$, and bears off the checker on the **highest** occupied point if $`d`$ exceeds it; both dice must be used if possible (four moves for doubles), and if only one can be used, the larger.

**Objective.** Minimize the expected number of turns $`\mathrm{ExpVal}(s)`$ to bear off everything.

**Bellman equation.**
```math
\mathrm{ExpVal}(0,0)=0,\qquad
\mathrm{ExpVal}(s)=1+\frac1{36}\sum_{(a,b)}\ \min_{s'\in\mathrm{Plays}(s,a,b)}\mathrm{ExpVal}(s'),
```
where $`\mathrm{Plays}(s,a,b)`$ is the set of states reachable by a legal play of the roll. The "1" counts the current turn; the minimum is the player's choice after seeing the dice.

**Why the recursion is well founded.** In the bear-off every die can always be played (either moving within the home board or bearing off from the highest point), so every turn strictly reduces the pip count $`i+j`$. Hence $`\mathrm{ExpVal}(s)`$ depends only on states with smaller pip count, and we can compute in increasing order of pip count.

**One checker** (the base layer): $`\mathrm{ExpVal}(0,j)=1`$ for $`j\le3`$ (every roll bears it off), and for example $`\mathrm{ExpVal}(0,4)=1+\frac2{36}`$, since only the rolls $`(1,2)`$ and $`(2,1)`$ move it just 3 pips and leave it on point 1.

**Two checkers, small example.** $`(2,2)`$: doubles bear both off (even $`(1,1)`$ moves four pips); a non-double without a 1 bears both off; a non-double containing a 1 (10 rolls) bears off one checker and moves the other to point 1. So $`\mathrm{ExpVal}(2,2)=1+\frac{10}{36}\cdot1\approx1.27778`$.


## Prompt 3

**Zvi:** Can you implement this dynamic programming algorithm in
Python using a Jupyter notebook?

**Claude:**

Here's a notebook implementation. States are count vectors $`m=(m_1,\dots,m_6)`$, which handles any number of checkers and makes symmetry automatic.

```python
"""One-sided backgammon bear-off: minimize expected number of turns.
State: tuple of counts m[0..k-1], m[i] = checkers on point i+1. Standard dice rules:
must use both dice (four times for doubles) if possible; if only one die can be used, use the larger;
a die d moves a checker from point p to p-d, bears it off if p == d, and bears off from the highest
occupied point if d exceeds it."""
import itertools
from functools import lru_cache

def single_moves(m, d):
    """All results of playing one die d on state m (list of (new_state, frm, to))."""
    k = len(m); res = []
    hi = max((i for i in range(k) if m[i]), default=-1)   # index of highest occupied point
    for i in range(k):
        if m[i] == 0: continue
        p = i + 1
        if p - d >= 1:
            t = list(m); t[i] -= 1; t[p - d - 1] += 1; res.append((tuple(t), p, p - d))
        elif p - d == 0 or i == hi:
            t = list(m); t[i] -= 1; res.append((tuple(t), p, 0))
    return res

def plays(m, roll):
    """Set of reachable final states for a roll under the legality rules."""
    a, b = roll
    if a == b:
        frontier = {m}
        for _ in range(4):
            nxt = set()
            for s in frontier:
                for t, _, _ in single_moves(s, a): nxt.add(t)
            if not nxt: break
            frontier = nxt
        return frontier
    finals = set()
    for x, y in ((a, b), (b, a)):
        for s1, _, _ in single_moves(m, x):
            s2 = [t for t, _, _ in single_moves(s1, y)]
            finals.update(s2)
    if finals: return finals
    # only one die playable: must play the larger if possible
    big = [t for t, _, _ in single_moves(m, max(a, b))]
    if big: return set(big)
    return set(t for t, _, _ in single_moves(m, min(a, b))) or {m}

ROLLS = [(a, b) for a in range(1, 7) for b in range(1, 7)]   # 36 equally likely

def make_solver(k, rolls=ROLLS):
    @lru_cache(maxsize=None)
    def E(m):
        if sum(m) == 0: return 0.0
        tot = 0.0
        for r in rolls:
            tot += min(E(t) for t in plays(m, r))
        return 1.0 + tot / len(rolls)
    return E

if __name__ == "__main__":
    E = make_solver(6)
    def state(*pts):
        m = [0]*6
        for p in pts:
            if p: m[p-1] += 1
        return tuple(m)
    print("    " + "  ".join(f"{j:7d}" for j in range(7)))
    for i in range(7):
        print(f"{i:2d}  " + "  ".join(f"{E(state(i,j)):7.5f}" for j in range(7)))
```

Running it prints the $`7\times7`$ table of $`\mathrm{ExpVal}(i,j)`$; for example $`\mathrm{ExpVal}(2,2)=1.27778`$, $`\mathrm{ExpVal}(0,6)=1.25`$, $`\mathrm{ExpVal}(6,6)=2.10961`$. The `lru_cache` memoizes the recursion; since every turn reduces the pip count, there are no cycles.

![Scatter of expected rolls versus pip count, coloured by number of checkers, lying above a dashed straight line.](fig/graphs-backgammon-stochastic-dynamic-programming-p03-1.svg)

*Figure 1. Expected number of rolls to bear off, computed exactly by stochastic dynamic programming for every position with up to six checkers on the home points (924 positions), choosing at each roll the move that minimises the expected remaining rolls. The pip count divided by the average roll (8.17 pips) is a good guide; extra checkers add "wastage", pushing points above the line.*


## Prompt 4

**Zvi:** Can you also implement the algorithm in Wolfram Mathematica?

**Claude:**

Here's a Mathematica version with the same rules. It uses count vectors, exact rational arithmetic and memoization, and avoids protected names (in particular `E`, which is Euler's number).

```mathematica
ClearAll[singleMoves, twoDice, plays, expVal, toState];

(* all results of playing one die d on the count vector m (m[[p]] = checkers on point p) *)
singleMoves[m_List, d_Integer] := Module[{k = Length[m], hi, res = {}},
  hi = Max[Flatten[Position[m, x_ /; x > 0]], 0];      (* highest occupied point *)
  Do[
    If[m[[p]] > 0,
      Which[
        p - d >= 1, AppendTo[res, ReplacePart[m, {p -> m[[p]] - 1, p - d -> m[[p - d]] + 1}]],
        p - d == 0 || p == hi, AppendTo[res, ReplacePart[m, p -> m[[p]] - 1]]]],
    {p, 1, k}];
  res];

twoDice[m_, x_, y_] := Flatten[singleMoves[#, y] & /@ singleMoves[m, x], 1];

(* reachable final states for the roll {a, b}, with the standard legality rules *)
plays[m_List, {a_Integer, b_Integer}] := Module[{front, nxt, fin, big},
  If[a == b,
    front = {m};
    Do[
      nxt = DeleteDuplicates[Flatten[singleMoves[#, a] & /@ front, 1]];
      If[nxt === {}, Break[]];
      front = nxt,
      {4}];
    front,
    fin = DeleteDuplicates[Join[twoDice[m, a, b], twoDice[m, b, a]]];
    If[fin =!= {}, fin,
      big = singleMoves[m, Max[a, b]];
      If[big =!= {}, big, Replace[singleMoves[m, Min[a, b]], {} -> {m}]]]]];

rolls = Tuples[Range[6], 2];                              (* 36 ordered rolls *)

expVal[m_List] := expVal[m] =
  If[Total[m] == 0, 0,
    1 + Total[(Min[expVal /@ plays[m, #]] &) /@ rolls]/36];

toState[i_, j_] := Module[{m = ConstantArray[0, 6]},
  If[i > 0, m[[i]]++]; If[j > 0, m[[j]]++]; m];

TableForm[Table[N[expVal[toState[i, j]], 6], {i, 0, 6}, {j, 0, 6}],
  TableHeadings -> {Range[0, 6], Range[0, 6]}]
```

Notes:
- `expVal[m] = ...` inside the definition stores each computed value (memoization).
- The base case is the `Total[m] == 0` branch, so it's always available when the recursion reaches an empty board.
- I haven't run this Mathematica code (I ran the equivalent Python, which reproduces the table). If something misbehaves, the most likely place is `plays` for doubles; you can test it with `plays[{0,0,0,0,0,2}, {1,1}]`.


## Prompt 5

**Zvi:** I encountered the following Mathematica error:

beginverbatim
SetDelayed::write:
Tag E in E[0,0] is Protected.
endverbatim

Can you correct the implementation and avoid using protected
Mathematica symbols?

**Claude:**

That message means the code tried to define rules for the symbol `E`. In Mathematica, `E` is the built-in constant $`e=2.71828\ldots`$, and it's **Protected**, so `E[0,0] = ...` is rejected. The same happens with other single capital letters that are built in: `C`, `D`, `I`, `K`, `N`, `O`.

**The fix** is to use a name that isn't a built-in symbol, preferably starting with a lowercase letter, which can never clash with built-ins. In the code above the function is called `expVal`. If you're working with a version that uses `E[i, j]`, rename every occurrence:

```mathematica
ClearAll[expVal2];
expVal2[0, 0] = 0;                                   (* base case first *)
expVal2[i_Integer, j_Integer] /; i > j := expVal2[j, i]   (* canonical order, see below *)
expVal2[i_Integer, j_Integer] := expVal2[i, j] = expVal[toState[i, j]]
```

(`expVal` and `toState` are from the previous answer.) A quick way to check for clashes: evaluate `Attributes[name]`; if the result contains `Protected`, choose another name.


## Prompt 6

**Zvi:** I do not think that the base cases of the recursion have
been properly defined. In particular, the terminal condition
should be

```math
\operatorname{ExpVal}(\{0,0\})=0.
```

Can you ensure that all the necessary base cases are defined
before they are used?

**Claude:**

You're right that the base case must be defined before it's needed. In the count-vector version it's built into the definition (the `If[Total[m] == 0, 0, ...]` branch), so the empty board always evaluates to 0. If you prefer the pair representation $`(i,j)`$, define the terminal value **explicitly and first**, then the general rule:

```mathematica
ClearAll[expPair];
expPair[0, 0] = 0;                                    (* terminal state, defined first *)
expPair[i_Integer?NonNegative, j_Integer?NonNegative] :=
  expPair[i, j] = expVal[toState[i, j]];
```

Mathematica tries more specific definitions first, so `expPair[0, 0]` (an exact pattern) always takes precedence over the general rule. To check that everything needed exists, you can evaluate `?expPair` to see the stored definitions, or test the one-checker layer:

```mathematica
Table[expPair[0, j], {j, 0, 6}]   (* should give {0, 1, 1, 1, 19/18, 41/36, 5/4} *)
```

Those values are $`0,1,1,1,1.05556,1.13889,1.25`$, matching the first row of the table.


## Prompt 7

**Zvi:** The revised implementation still produces errors involving
the iteration limit, undefined recursive expressions, and the
summation over possible dice outcomes.

Can you identify and correct these problems?

**Claude:**

These three errors have typical causes in recursive Mathematica code, and each has a standard fix. Since I can't see the exact code that produced them, here's a diagnosis of each, with the corrected structure.

**1. Iteration limit exceeded.** Almost always caused by a definition that rewrites an expression into itself, for example a symmetry rule without a guard:
```mathematica
expPair[i_, j_] := expPair[j, i]      (* loops forever: (i,j) -> (j,i) -> (i,j) ... *)
```
Fix: add a condition so the rule fires only in one direction (`/; i > j`), or, better, canonicalize the state (sort it, or use count vectors) so the issue can't arise.

**2. Undefined (unevaluated) recursive expressions.** If the recursion produces arguments that don't match any definition, Mathematica leaves them unevaluated, like `expPair[-2, 3]` or `expPair[4.0, 1]`, and they propagate through `Min` and `Sum` as symbolic expressions. Causes: computing $`p-d`$ without handling $`p<d`$ (bear-off), or mixing integers and reals. Fix: generate successor states only through a function like `singleMoves`, which handles bearing off explicitly and always returns valid states.

**3. Summation over dice outcomes.** Two common mistakes: summing over the 21 *unordered* rolls with weight $`1/36`$ (non-doubles must count twice, or weights $`2/36`$ and $`1/36`$), and placing the minimum outside the sum (the player chooses *after* seeing each roll, so it's $`\sum_{\text{roll}}\min_{\text{play}}`$, not $`\min\sum`$). Fix: sum over all 36 ordered rolls with `Tuples[Range[6], 2]`, applying `Min` inside, as in `Total[(Min[expVal /@ plays[m, #]] &) /@ rolls]/36`.

**Checks after fixing:**
- `expVal[toState[0, 4]]` should be `19/18`.
- `expVal[toState[2, 2]]` should be `23/18` ($`\approx1.27778`$).
- `expVal[toState[6, 6]]` should be about $`2.10961`$.


## Prompt 8

**Zvi:** The code is now running, but the resulting table is not
symmetric. Since the two checkers are indistinguishable, we
should have

```math
\operatorname{ExpVal}(i,j)
=
\operatorname{ExpVal}(j,i).
```

Can you explain why this symmetry is violated and correct
the algorithm?

**Claude:**

The asymmetry means the algorithm treats the two checkers as **ordered** objects, even though the state is a multiset. Typical ways this happens:

1. **The moves considered depend on the order.** For example: "apply the first die to the first checker and the second die to the second," or "try moving checker 1 first." Then $`(i,j)`$ and $`(j,i)`$ have different move sets, and the minimum differs.
2. **The bear-off rule checks only one checker.** "Bear off with a larger die if no checker is higher" must look at *all* remaining checkers. Checking only the other checker in a fixed slot breaks the symmetry.
3. **Successor states aren't canonicalized.** If $`(3,1)`$ and $`(1,3)`$ are stored separately and one is computed with a buggy rule, the table becomes asymmetric even if the recursion is otherwise correct.

**The fix: make the state canonical and enumerate all plays.**
- Represent a state as a count vector $`(m_1,\dots,m_6)`$ or as a sorted pair; then $`(i,j)`$ and $`(j,i)`$ are literally the same key.
- For each roll, enumerate every legal play: both orders of the two dice, any checker for each die, and all four moves for doubles, then take the minimum over the resulting states.

With count vectors (as in the code above), $`\mathrm{ExpVal}(i,j)=\mathrm{ExpVal}(j,i)`$ holds automatically, because both pairs map to the same vector. In the Python version, the printed table is exactly symmetric.


## Prompt 9

**Zvi:** I think the algorithm is now correct, but I would like
to verify its results independently.

Can you develop a Monte Carlo simulation for one or two
remaining checkers and compare the empirical results with
the following table produced by dynamic programming?


```math
\begin{array}{c|ccccccc}
& 0 & 1 & 2 & 3 & 4 & 5 & 6 \\
\hline
0 & 0
& 1.00000 & 1.00000 & 1.00000
& 1.05556 & 1.13889 & 1.25000 \\
1 & 1.00000
& 1.00000 & 1.00000 & 1.05556
& 1.19444 & 1.36111 & 1.58642 \\
2 & 1.00000
& 1.00000 & 1.27778 & 1.30556
& 1.36111 & 1.47531 & 1.65123 \\
3 & 1.00000
& 1.05556 & 1.30556 & 1.52778
& 1.53086 & 1.62346 & 1.75386 \\
4 & 1.05556
& 1.19444 & 1.36111 & 1.53086
& 1.70988 & 1.76003 & 1.84971 \\
5 & 1.13889
& 1.36111 & 1.47531 & 1.62346
& 1.76003 & 1.91452 & 1.96005 \\
6 & 1.25000
& 1.58642 & 1.65123 & 1.75386
& 1.84971 & 1.96005 & 2.10961
\end{array}
```


Can you estimate the simulation error and determine whether
the experimental results support the theoretical predictions?

**Claude:**

Yes. I simulated games played with the optimal policy from the dynamic program (at each roll, choose a play minimizing ExpVal of the result) and compared the average number of turns with your table.

```python
import random, math
from bearoff import make_solver, plays          # the module from the notebook above

ExpVal = make_solver(6)

def state(*pts):
    m = [0] * 6
    for p in pts:
        if p: m[p - 1] += 1
    return tuple(m)

def simulate(m, rng):
    turns = 0
    while sum(m) > 0:
        roll = (rng.randint(1, 6), rng.randint(1, 6))
        m = min(plays(m, roll), key=ExpVal)       # optimal play
        turns += 1
    return turns

rng, N = random.Random(1), 20000
for i in range(7):
    for j in range(i, 7):
        if i == j == 0: continue
        m = state(i, j)
        xs = [simulate(m, rng) for _ in range(N)]
        mean = sum(xs) / N
        sd = math.sqrt(sum((x - mean) ** 2 for x in xs) / (N - 1))
        se = sd / math.sqrt(N)
        z = (mean - ExpVal(m)) / se if se > 0 else 0.0
        print(i, j, round(ExpVal(m), 5), round(mean, 5), round(se, 5), round(z, 2))
```

**Error estimate.** With $`N`$ games, the standard error of the mean is $`\hat\sigma/\sqrt N`$. The number of turns here is 1, 2 or 3, so $`\hat\sigma\le0.5`$ and with $`N=20{,}000`$ the standard error is at most about $`0.0035`$. The test statistic is $`z=(\bar x-\mathrm{ExpVal})/\mathrm{SE}`$.

**Results (20,000 games per cell, 27 cells).**
- Some examples: $`(0,6)`$: table $`1.25000`$, simulation $`1.25395\pm0.00308`$ ($`z=1.28`$); $`(2,2)`$: $`1.27778`$ vs $`1.27615\pm0.00316`$ ($`z=-0.51`$); $`(6,6)`$: $`2.10961`$ vs $`2.10780\pm0.00404`$ ($`z=-0.45`$).
- The largest $`|z|`$ over all 27 cells was $`2.17`$, which is what you'd expect from 27 independent tests (the expected maximum of 27 standard normal values is about 2.2).
- Five cells are deterministic ($`\mathrm{ExpVal}=1`$, zero variance), and over the 22 others, $`\sum z^2\approx13.9`$, comfortably within the range expected by chance for 22 degrees of freedom.

**Conclusion:** the simulation agrees with the dynamic-programming table within sampling error. I also recomputed the table independently with my own implementation and got exactly your values, so the DP and the simulation confirm each other.


## Prompt 10

**Zvi:** Can you extend the dynamic programming algorithm to
handle an arbitrary number of checkers in an arbitrary
configuration of the home board?

**Claude:**

Yes. The code above already works for any number of checkers, because the state is a count vector. The extension needs three ingredients:

1. **State:** $`\mathbf m=(m_1,\dots,m_6)`$, $`m_i`$ = checkers on point $`i`$. With up to $`N`$ checkers there are $`\binom{N+6}{6}`$ states; for the full 15 checkers, $`\binom{21}{6}=54{,}264`$, the standard "one-sided bear-off database."
2. **Successors:** for each of the 21 distinct rolls (15 non-doubles with probability $`2/36`$, 6 doubles with probability $`1/36`$), enumerate all legal plays: sequences of single-die moves obeying the rules, collected as the set of distinct resulting count vectors.
3. **Bellman equation:** $`\mathrm{ExpVal}(\mathbf 0)=0`$ and
   ```math
   \mathrm{ExpVal}(\mathbf m)=1+\sum_{\text{rolls }r}p_r\min_{\mathbf m'\in\mathrm{Plays}(\mathbf m,r)}\mathrm{ExpVal}(\mathbf m').
   ```

The same structure works for boards with $`k`$ points and other dice (I'll use this for the simplified models later). Memoization computes each state once.


## Prompt 11

**Zvi:** The algorithm should use an inductive construction.
First, solve the problem for a single checker, then for two
checkers, and so on.

Within each fixed number of checkers, the configurations
should also be processed in an appropriate order so that
every recursive dependency has already been computed.

Can you revise the algorithm accordingly?

**Claude:**

Here's the bottom-up version. The key ordering fact: **every turn removes at least one pip** (in the bear-off every die can be played), and bearing off never adds checkers. So it suffices to process states:
1. by **number of checkers** $`n=0,1,2,\dots`$ (bearing off moves to smaller $`n`$), and
2. within each $`n`$, by **increasing pip count** $`\pi(\mathbf m)=\sum_iim_i`$ (moves within the board keep $`n`$ and lower $`\pi`$).

When $`\mathbf m`$ is processed, every possible successor has either fewer checkers or the same number with a smaller pip count, so its value is already known.

```python
import itertools
from bearoff import plays          # legal-play generator from the notebook

ROLLS = [(a, b) for a in range(1, 7) for b in range(a, 7)]          # 21 distinct rolls
PROB = {r: (1 if r[0] == r[1] else 2) / 36 for r in ROLLS}

def states_with(n, k=6):
    """All count vectors with n checkers on k points."""
    for c in itertools.combinations_with_replacement(range(k), n):
        m = [0] * k
        for i in c: m[i] += 1
        yield tuple(m)

def bearoff_table(N, k=6):
    V = {tuple([0] * k): 0.0}
    for n in range(1, N + 1):                                   # induction on checkers
        layer = sorted(states_with(n, k),
                       key=lambda m: sum((i + 1) * x for i, x in enumerate(m)))
        for m in layer:                                         # increasing pip count
            V[m] = 1.0 + sum(PROB[r] * min(V[t] for t in plays(m, r)) for r in ROLLS)
    return V

V = bearoff_table(6)
print(len(V), V[(0, 0, 0, 0, 0, 2)])    # ExpVal(6,6) = 2.10961
```

No recursion, no memoization tricks: a single pass in a valid topological order of the dependency graph. The values agree with the recursive version.


## Prompt 12

**Zvi:** Let

```math
\mathbf{m}=(m_1,m_2,\ldots,m_k)
```

represent a generalized board configuration, where $`m_i`$
denotes the number of checkers at position $`i`$.

Can you analyze the time and space complexity of computing
the optimal strategy for this configuration?

**Claude:**

Let $`N=\sum_im_i`$ be the number of checkers and $`k`$ the number of points ($`k=6`$ in backgammon).

**Space.** To compute $`\mathrm{ExpVal}(\mathbf m)`$ you need the values of all states reachable from $`\mathbf m`$. These are dominated by $`\mathbf m`$ (checkers only move down or off), and their number is at most the number of count vectors with at most $`N`$ checkers:
```math
S(N,k)=\binom{N+k}{k}\approx\frac{N^k}{k!}.
```
For $`N=15`$, $`k=6`$: 54,264 states. So space is $`O\big(\binom{N+k}{k}\big)`$.

**Time per state.** There are 21 distinct rolls. A non-double has at most $`2k^2`$ play sequences; a double at most $`k^4`$ (each of four moves chooses a starting point). So the work per state is bounded by a constant $`c_k=O(k^4)`$ that **doesn't depend on $`N`$** (deduplicating resulting states costs a logarithmic factor at most).

**Total.**
```math
T(N,k)=O\Big(k^4\binom{N+k}{k}\Big)=O\Big(\frac{k^4}{k!}N^k\Big).
```
- For fixed $`k`$ (backgammon), this is **polynomial in $`N`$**, of degree $`k=6`$.
- For growing $`k`$, it's exponential.
- For a single configuration $`\mathbf m`$, the reachable set can be smaller than $`S(N,k)`$ (only states dominated by $`\mathbf m`$), roughly $`\prod_i(\text{options per point})`$, but in the worst case it's of the same order.

**In practice** the full 15-checker database takes seconds in a compiled language and about a minute in Python.


## Prompt 13

**Zvi:** Can you formally prove the correctness of the dynamic
programming algorithm using Lean 4?

**Claude:**

I can give you a formalization plan with precise statements and a proof skeleton. I can't compile Lean here, so treat the code as a draft; the `sorry`s mark the steps that need Mathlib's probability library or careful bookkeeping.

```lean
import Mathlib

/-- A bear-off state: number of checkers on points 1..6 (index i ↦ point i+1). -/
abbrev State := Fin 6 → ℕ

def pips (m : State) : ℕ := ∑ i, (i.val + 1) * m i

/-- Legal plays of a roll, as a finite set of successor states (to be defined from the
    single-die move rules). -/
noncomputable def plays (m : State) (r : Fin 6 × Fin 6) : Finset State := sorry

/-- Key lemma: if m ≠ 0, every roll has a play and every play lowers the pip count. -/
theorem plays_nonempty (m : State) (hm : m ≠ 0) (r) : (plays m r).Nonempty := sorry
theorem pips_lt_of_mem (m : State) (hm : m ≠ 0) (r) {m'} (h : m' ∈ plays m r) :
    pips m' < pips m := sorry

/-- The DP value, by well-founded recursion on the pip count. -/
noncomputable def expVal (m : State) : ℝ :=
  if hm : m = 0 then 0 else
    1 + (1 / 36) * ∑ r : Fin 6 × Fin 6,
      ((plays m r).image (fun m' => expVal m')).min' (by
        simpa using (plays_nonempty m hm r).image _)
termination_by pips m
decreasing_by exact pips_lt_of_mem m hm r ‹_›

/-- Bellman equation (holds by unfolding the definition). -/
theorem expVal_bellman (m : State) (hm : m ≠ 0) :
    expVal m = 1 + (1 / 36) * ∑ r, ((plays m r).image expVal).min' sorry := by
  sorry

/-- Optimality: for every (history-dependent) strategy σ, the expected number of turns
    E_σ[T] from m is at least expVal m, with equality for the greedy-in-expVal strategy. -/
theorem expVal_optimal (m : State) : True := by
  -- Statement requires defining strategies and the induced Markov chain.
  -- Proof: induction on pips m. Under any strategy, conditioning on the first roll,
  -- E_σ[T] = 1 + (1/36) Σ_r E_σ'[T | m'_r] ≥ 1 + (1/36) Σ_r min expVal = expVal m,
  -- using the induction hypothesis at the strictly smaller pip counts.
  trivial
```

**What each part needs**
- `plays_nonempty` and `pips_lt_of_mem`: finite case analysis of the move rules; tedious but elementary.
- The recursive definition: Lean accepts it once `decreasing_by` is proved; the structure of the proof is exactly the "every turn lowers the pip count" argument.
- **Optimality** is the real theorem. Because the horizon is finite (at most `pips m` turns), you can avoid general Markov-decision-process theory: define strategies as functions of the history, define $`E_\sigma[T]`$ by recursion over the finite game tree, and prove the inequality by strong induction on the pip count. That keeps the proof elementary and within reach of Mathlib's `Finset` sums.

If you'd like, I can write out the move rules and the two lemmas in full as the first step, since everything else rests on them.


## Prompt 14

**Zvi:** Is there a faster algorithm?

**Claude:**

For computing the **exact** optimal strategy over all positions, the dynamic program is essentially as fast as possible: it does constant work per state, and the answer itself is a table over all states. Improvements are about constants, or about avoiding the full table:

1. **Restrict to reachable states.** For a single starting position, compute values only for states dominated by it (depth-first with memoization). This can be much smaller than $`\binom{N+6}{6}`$.
2. **Exploit dominance.** If one play's result dominates another's (every checker at least as close to home), it's at least as good, because ExpVal is monotone in the configuration. Pruning dominated plays reduces the work per state.
3. **Precomputed databases.** The 15-checker one-sided database has 54,264 entries; backgammon programs (such as GNU Backgammon) store it, and also store the full **distribution** of the number of turns, which is needed for two-player races.
4. **Approximation formulas** for quick decisions at the table. Human players use the **effective pip count** (EPC): the pip count plus a penalty for wastage, divided by about 8.17 pips per roll. Walter Trice and others developed rules for estimating the penalty from the distribution of checkers (stacks and gaps increase it).

A deeper speedup would require structure in the optimal strategy itself, which is what your next questions explore: if the strategy becomes simple for large checker counts, decisions could be made in constant time without a table.


## Prompt 15

**Zvi:** Can we develop a greedy heuristic that significantly
reduces the computational complexity while preserving
optimality, or at least providing a good approximation?

**Claude:**

Yes. A simple greedy rule is very close to optimal. I tested several, computing their exact expected number of turns (policy evaluation by dynamic programming) and comparing with the optimum over **all** positions with a given number of checkers.

**The best rule I found:**
1. Bear off as many checkers as possible.
2. Among those plays, occupy as many **different points** as possible (fill gaps, avoid stacking).
3. Break remaining ties by minimizing $`\sum_ip^2m_p`$ (bring checkers down from the high points).

**Results (excess expected turns over the optimum):**

| checkers | positions | mean excess | max excess |
|---|---|---|---|
| 6 | 462 | 0.0039 | 0.019 |
| 10 | 3003 | 0.0071 | 0.059 |

For comparison, "bear off as many as possible, then minimize $`\sum p^2m_p`$" (without the gap rule) has mean excess 0.047 and maximum 0.20 at 10 checkers. So the **spread** of the checkers matters a lot: gaps and stacks cause wasted pips.

**Cost:** the greedy decision needs only the current position and roll, $`O(k^4)`$ work, no table. It's optimal in only about 1.5% of positions (45 of 3003 at 10 checkers), but the losses are tiny: on average less than 0.01 turns.

**Why it works:** expected turns are pips plus wastage divided by the average roll (see the next answer), and the greedy rules are proxies for minimizing future wastage: bearing off reduces the remaining work, and spreading checkers over many points makes it likely that every future die has a useful move.


## Prompt 16

**Zvi:** I believe that we might be able to simplify the problem
by considering groups of checkers rather than processing
each individual move.

Can we exploit the linearity of expectation to reduce the
computational complexity?

**Claude:**

Linearity of expectation gives an **exact identity** that separates the problem into a trivial part and a hard part.

**Wald's identity.** Let $`T`$ be the number of turns and $`S_T`$ the total number of pips rolled in those turns. Each roll gives $`\mu=\frac{49}6\approx8.17`$ pips on average (non-doubles average 7, doubles average 14 because they're played four times: $`\frac{30}{36}\cdot7+\frac6{36}\cdot14=\frac{49}6`$). Since $`T`$ is a stopping time with finite mean, Wald's identity gives
```math
\mathbb E[S_T]=\mu\,\mathbb E[T].
```
Every rolled pip is either **used** (moving a checker one point closer to off) or **wasted** (bearing off with a die larger than needed, or dice left over after the last checker is off). The used pips are exactly the initial pip count $`\pi(\mathbf m)`$, so
```math
\boxed{\ \mathbb E[T]=\frac{\pi(\mathbf m)+\mathbb E[W]}{\mu}\ }
```
where $`W`$ is the total wastage. This holds for any strategy; the optimal strategy is the one that **minimizes expected wastage**.

**Examples** (optimal values): $`\mathbf m=`$ two checkers on point 6: $`\pi=12`$, $`\mu\,\mathbb E[T]=17.23`$, so expected wastage $`5.23`$ pips. Fifteen checkers on point 6: $`\pi=90`$, $`\mu\,\mathbb E[T]=100.17`$, wastage $`10.17`$. The ratio $`\mu\,\mathbb E[T]`$ is exactly the "effective pip count" used by players.

**How grouping helps.** Pips are additive over checkers and over groups, so $`\pi(\mathbf m)`$ needs no computation. All the difficulty is in $`\mathbb E[W]`$, which depends on the end of the game, when few checkers remain and dice are too large. That suggests:
- treat the bulk of the checkers as a "fluid" that consumes pips at rate $`\mu`$ per turn, and
- compute wastage exactly only for the final configurations,

which is the idea behind the stabilization question you ask next.


## Prompt 17

**Zvi:** Suppose that the board configuration is

```math
\mathbf{m}=(m_1,m_2,\ldots,m_k),
```

and that every occupied position contains more than five
checkers.

For a given dice outcome $`(r,d)`$, does the optimal action
become independent of the precise number of checkers
at each occupied position?

**Claude:**

I tested this in simplified models (the full six-point game with more than five checkers on each occupied point has too many states to explore exhaustively in a reasonable time). The answer is: **often, but not always**, and the exceptions are structural, not finite-size accidents.

**Model: one die (faces 1–6), three points.** Here the only real decision is for a roll of 1 when point 1 is empty: move a checker $`2\to1`$ or $`3\to2`$. (With checkers on point 1, bearing off from point 1 is always optimal; rolls of 2 bear off from point 2 whenever possible; larger rolls are forced.) The dynamic program shows:
```math
\text{with }m_1=0:\quad\text{move }2\to1\ \text{ if }m_3\lesssim4.5\,m_2,\qquad\text{move }3\to2\ \text{ otherwise}
```
(switching points at $`m_3=8,18,27,37`$ for $`m_2=2,4,6,8`$).

So the optimal action depends on the **ratio** $`m_3/m_2`$, not on the exact counts. Large counts don't make the decision independent of the configuration; they make it depend only on the **proportions**. For most configurations with all counts above 5, a small change leaves the ratio on the same side of the threshold, and the decision is the same; but near the threshold line it flips.


## Prompt 18

**Zvi:** More generally, does there exist a constant $`c`$ such that,
whenever

```math
m_i>0 \implies m_i>c,
```

the optimal action remains unchanged when one checker is
removed from every occupied position?

In other words, defining

```math
m_i'=\max\{m_i-1,0\},
```

do the configurations $`\mathbf{m}`$ and $`\mathbf{m}'`$
admit a common optimal move pattern for the same dice outcome?

**Claude:**

In the models I computed, **no such constant exists**: there are counterexamples with arbitrarily large counts. But the property holds for all configurations away from finitely many boundary lines.

**Counterexample family (one die with faces 1–3, three points).** Here the decision for a roll of 1 with $`m_1=0`$ is
```math
\text{move }2\to1\ \text{ iff }\ m_3<\tfrac32\,m_2,\qquad\text{otherwise move }3\to2,
```
with switching points exactly at $`m_3=\frac32m_2`$ (computed for $`m_2`$ up to 20 and counts up to 40). Now take
```math
\mathbf m=(0,\,2j+1,\,3j+1),\qquad\mathbf m'=(0,\,2j,\,3j).
```
For $`\mathbf m`$, $`m_3/m_2=\frac{3j+1}{2j+1}<\frac32`$, so the optimal move is $`2\to1`$; for $`\mathbf m'`$, the ratio is exactly $`\frac32`$, and the optimal move is $`3\to2`$. Every occupied count of $`\mathbf m`$ exceeds $`2j`$, so for every $`c`$ there's a counterexample with all counts $`>c`$. My exhaustive check found exactly this family: $`(0,3,4),(0,5,7),(0,7,10),(0,9,13),\dots`$

**Why it happens.** Subtracting one checker from every occupied point moves the configuration in the direction $`(0,1,1)`$, while the decision boundary is the line $`m_3=\frac32m_2`$, whose direction is $`(0,2,3)`$. Since they're not parallel, every point close to the boundary can be pushed across it.

**What does hold.** The failures form a thin set: with counts up to 14, all failures with $`c\ge2`$ lie on this one line. So a corrected conjecture: **the optimal action depends asymptotically only on the direction $`\mathbf m/|\mathbf m|`$** (the decision regions are asymptotically cones), and the translation $`\mathbf m\mapsto\mathbf m-\mathbf 1`$ preserves the action except within a bounded distance of the cone boundaries. In the one-die/three-point model with faces 1–6 the same pattern appears with threshold ratio about 4.5.


## Prompt 19

**Zvi:** If this property holds, perhaps the same phenomenon
occurs for configurations containing empty positions.

Does this imply that there are only finitely many relevant
classes of board configurations, even when the total number
of checkers is unbounded?

**Claude:**

Yes, but in a modified sense: the finitely many classes are **cones** (regions of directions), not translation classes.

**What the computations show.** For each roll, the configurations where a given action is optimal approach a finite union of cones as the counts grow: in the three-point models, the boundary is a single line through the origin ($`m_3=\frac32m_2`$ for the 1–3 die). Configurations with empty points live on faces of the positive orthant, and on each face the same picture appears in lower dimension (in the example, the decision only arises on the face $`m_1=0`$; with $`m_1>0`$, the roll of 1 always bears off from point 1).

**So the classification is:**
- finitely many **faces** of the orthant (which points are occupied: $`2^k-1`$ patterns);
- on each face, finitely many **cones** (one per optimal action, for each roll);
- plus thin **boundary strips** of bounded width around the cone boundaries, where lower-order terms decide.

The number of relevant classes is therefore finite and independent of the total number of checkers, provided you accept that boundary strips need a separate rule (which, in the examples, is a simple linear inequality like $`2m_3<3m_2`$, exactly computable).

**Caveat.** I've verified this only in small models (three points, one die). Whether the full six-point game with two dice has finitely many asymptotic cones per roll is a conjecture; it's plausible because there are finitely many actions per roll, but the boundaries could in principle be curved rather than flat.


## Prompt 20

**Zvi:** Can we interpret these classes geometrically, perhaps
as a decomposition of the configuration space into regions
analogous to a Voronoi diagram, where each region corresponds
to a particular optimal action?

**Claude:**

Yes, and there's a precise version: the decision regions form a **fan** (a decomposition into cones), which is the asymptotic analogue of a Voronoi-type diagram.

**Why cones appear.** For a roll $`r`$, the player chooses the play $`a`$ minimizing $`V(\mathbf m-\boldsymbol\delta_a)`$, where $`\boldsymbol\delta_a`$ is the change in counts. For large $`\mathbf m`$,
```math
V(\mathbf m-\boldsymbol\delta_a)\approx V(\mathbf m)-\nabla V(\mathbf m)\cdot\boldsymbol\delta_a .
```
If $`V`$ is asymptotically **positively homogeneous of degree 1** ($`V(\lambda\mathbf m)\approx\lambda V(\mathbf m)`$, which fits $`V=(\pi+W)/\mu`$ with the pip count $`\pi`$ linear and the wastage $`W`$ of lower order), then $`\nabla V`$ is homogeneous of degree 0: it depends only on the direction $`\mathbf m/|\mathbf m|`$. So the decision depends only on the direction, and each decision region is a cone.

**The Voronoi connection.** Choosing $`\arg\min_a\big(-\nabla V\cdot\boldsymbol\delta_a\big)`$ is choosing the vector $`\boldsymbol\delta_a`$ with the largest projection on $`\nabla V`$: the regions are the **normal cones** of the polytope $`\mathrm{conv}\{\boldsymbol\delta_a\}`$, i.e. its normal fan. Voronoi diagrams are a special case of the same construction: they're the projections of the normal fan of a lifted paraboloid. If $`V`$ has a quadratic correction, the regions become cells of a **power diagram** (a weighted Voronoi diagram), whose boundaries are hyperplanes not necessarily through the origin; that's the second-order effect that creates the boundary strips.

**In the three-point example**, the fan is two cones in the face $`m_1=0`$, separated by the ray $`m_3=\frac32m_2`$. In general one expects, for each roll, a fan with one cone per action that's ever optimal, which is exactly the "Voronoi-like decomposition" you're describing, but in the space of directions.


## Prompt 21

**Zvi:** I think this could be a beautiful example of a more
general phenomenon in computer science: an algorithm that
is computationally expensive for arbitrary inputs may become
linear or polynomial in certain asymptotic regimes.

Can we formulate this observation as a general mathematical
principle?

**Claude:**

Yes. A good formulation: **when a dynamic program's value function becomes asymptotically linear (or homogeneous) in a large parameter, the optimal decisions stabilize into finitely many regions, and the exponential table collapses to a finite description.**

**General principle (informal theorem schema).** Consider a DP over states $`\mathbf m\in\mathbb Z_{\ge0}^k`$ with finitely many actions, transitions changing $`\mathbf m`$ by bounded vectors, and value $`V`$. Suppose
```math
V(\mathbf m)=V_\infty(\mathbf m)+o(1)\cdot\text{(gap)},
```
where $`V_\infty`$ is piecewise linear and homogeneous of degree 1. Then outside $`O(1)`$-neighborhoods of finitely many hyperplanes, the optimal action at $`\mathbf m`$ is determined by which cone of a fixed fan contains $`\mathbf m`$. Decisions then cost $`O(k\cdot\#\text{cones})`$, instead of a table of size $`\binom{N+k}{k}`$.

**Classical instances**
- **Knapsack periodicity (Gilmore and Gomory, 1966):** for the unbounded knapsack with large capacity $`C`$, optimal solutions are eventually periodic in $`C`$: fill with the best-ratio item, and solve a bounded residual problem.
- **Integer programming with large right-hand sides:** optimal values are eventually quasi-polynomial (Ehrhart-type phenomena), and optimal solutions follow finitely many patterns (parametric IP in fixed dimension).
- **Turnpike theorems** (economics and optimal control): for long horizons, optimal trajectories stay near a stationary path, so the long-horizon policy is stationary.
- **Fluid limits of queueing networks:** for large queue lengths, optimal scheduling is governed by a fluid (linear) model, and good policies are defined by cones in the space of queue lengths (Dai; Meyn).
- **Sprague–Grundy values** of many octal games are eventually periodic, so a game that requires exponential search for small heaps has a constant-time rule for large heaps.

**The refinement your backgammon example shows:** the stabilization is in **directions** (cones), not translations, and the exceptional set near cone boundaries is where the hard, lower-order information lives. A precise version of your principle should include that exceptional set: "polynomial (or linear) in the large-number regime, except on a thin set governed by second-order terms."


## Prompt 22

**Zvi:** Can you investigate the conjectured stabilization of
the optimal strategy using martingale theory?

**Claude:**

Martingale theory gives two useful tools here: one exact, one a strategy for proving stabilization.

**1. The Bellman martingale (exact).** Let $`X_t`$ be the configuration after $`t`$ turns. For any strategy,
```math
M_t=V(X_t)+t
```
is a **submartingale**, and under the optimal strategy it's a **martingale**: the Bellman equation says $`\mathbb E[V(X_{t+1})\mid X_t]=V(X_t)-1`$ under optimal play and $`\ge V(X_t)-1`$ otherwise. Optional stopping at the end of the game gives $`\mathbb E[T]=V(X_0)`$, and the size of the drift $`\mathbb E[V(X_{t+1})\mid X_t]-V(X_t)+1\ge0`$ measures exactly how much a suboptimal move costs.

**2. The pip martingale (Wald).** If $`S_t`$ is the number of pips rolled in the first $`t`$ turns, then $`S_t-\mu t`$ is a martingale, and optional stopping gives $`\mathbb E[T]=(\pi(\mathbf m)+\mathbb E[W])/\mu`$. So $`V=(\pi+w)/\mu`$, where $`w(\mathbf m)`$ is the optimal expected wastage.

**A strategy for proving stabilization.** The decision at $`\mathbf m`$ compares $`w(\mathbf m-\boldsymbol\delta_a)`$ across plays (the pips used are the same). So stabilization is a statement about **how the expected wastage depends on the configuration**:
- *Step 1 (fluid limit):* show that, under the optimal policy, the proportions $`X_t/|X_t|`$ follow a deterministic path (a fluid ODE) up to fluctuations of order $`\sqrt{|\mathbf m|}`$, using martingale concentration (Azuma–Hoeffding, since each turn changes the counts by a bounded amount).
- *Step 2 (endgame):* wastage occurs only when few checkers remain. Show that the distribution of the endgame configuration converges as the starting point is scaled along a fixed direction (a renewal/coupling argument: two games started from $`\mathbf m`$ and $`\mathbf m-\boldsymbol\delta`$ can be coupled to merge before the end).
- *Step 3 (decision):* conclude that $`w(\mathbf m-\boldsymbol\delta_a)-w(\mathbf m-\boldsymbol\delta_b)`$ converges to a function of the direction, which yields cones; strict inequalities in the limit give stable decisions away from the boundaries.

**A warning from the computations.** In the one-die, three-point model, the optimal expected wastage at $`(\lambda,\lambda,\lambda)`$ grows like $`\sqrt\lambda`$ (about $`2.30,3.17,4.38,5.30`$ for $`\lambda=5,10,20,30`$), consistent with Step 1's fluctuations. So $`w`$ doesn't converge; only its **differences** between nearby configurations can be expected to stabilize. That's what a proof would need to control.


## Prompt 23

**Zvi:** To simplify the mathematical analysis, suppose that
we have only one die and a board consisting of three
positions, with configuration

```math
\mathbf{m}=(m_1,m_2,m_3).
```


Can we solve this simplified problem and determine whether
the conjectured stabilization property holds?

**Claude:**

Yes, it's small enough to solve completely, and it answers the question: **the decisions stabilize in direction (cones), but not under translation by $`(1,1,1)`$**.

**Model.** One die, three points, configuration $`\mathbf m=(m_1,m_2,m_3)`$; each turn, roll the die and move one checker by the rolled number (bearing off from the highest point if the roll is larger). I solved two versions exactly by dynamic programming, with counts up to 30–40 on each point: a die with faces 1–3, and a standard die with faces 1–6.

**The complete optimal strategy (faces 1–3).**
- **Roll 3:** forced: bear off from point 3, or from the highest occupied point.
- **Roll 2:** bear off from point 2 if it's occupied (otherwise move $`3\to1`$, or bear off from point 1 if it's the only occupied point). In the region I computed, the alternative $`3\to1`$ was never strictly better (exact ties occur in a handful of states).
- **Roll 1:** if $`m_1>0`$, bear off from point 1. If $`m_1=0`$:
  ```math
  \text{move }2\to1\ \text{ if }\ 2m_3<3m_2,\qquad\text{move }3\to2\ \text{ if }\ 2m_3\ge3m_2 .
  ```

**With faces 1–6** the structure is the same (larger rolls are forced), and the roll-1 threshold is $`m_3\approx4.5\,m_2`$ instead of $`\frac32m_2`$.

**The stabilization question.**
- **In direction: yes.** The only non-trivial decision depends on the ratio $`m_3/m_2`$, so it's constant on cones: for every $`\lambda>0`$, $`\mathbf m`$ and $`\lambda\mathbf m`$ have the same optimal moves (up to rounding near the boundary).
- **Under translation $`\mathbf m\mapsto\mathbf m-(1,1,1)`$: no.** The family $`\mathbf m=(0,2j+1,3j+1)`$, $`\mathbf m'=(0,2j,3j)`$ has different optimal moves for every $`j`$, so there is no constant $`c`$.
- **Except on a thin set: yes.** With all occupied counts at least 3, the only failures in the computed range lie on the line $`2m_3=3m_2+O(1)`$.

**Interpretation of the threshold $`\frac32`$ (heuristic).** With $`m_1=0`$, a roll of 1 must move a checker, and moving $`2\to1`$ prepares a future 1 to bear off (no waste), while moving $`3\to2`$ keeps the configuration high. The threshold balances the supply of checkers on each point against the rate at which each die value arrives (each with probability $`\frac13`$). Deriving $`\frac32`$ exactly from a fluid model is a natural next step, and it would give the first rigorous instance of your "large numbers simplify the algorithm" principle, with the correct (conical) form of stabilization.
