# Time Travel

*Dark Matter and Dark Energy — Time Travel and the Grandfather Paradox*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the Gödel universe, and how does it allow closed timelike curves?

**Claude:**

**The Gödel universe** (Kurt Gödel, 1949) is an exact solution of Einstein's field equations describing a universe filled with **rotating dust** (pressureless matter), with a negative cosmological constant tuned to balance the rotation. Its metric can be written
```math
ds^2=a^2\Big[-(dt+e^{x}dz)^2+dx^2+dy^2+\tfrac12e^{2x}dz^2\Big]
```
(one common form, with units chosen so that $`c=1`$).

**Key features:**
- **Homogeneous:** every point looks the same, and every point sees the matter rotating around it.
- **No global cosmic time:** spacetime cannot be sliced into a family of "nows" that every observer agrees on.
- **Closed timelike curves (CTCs) through every point.** In cylindrical coordinates, the light cones tilt more and more as you move away from an axis. Beyond a critical radius $`r_c`$, the circular direction $`\partial_\phi`$ becomes **timelike**. So a circle at constant $`t`$ and $`r>r_c`$ is a closed timelike curve: an observer moving around it returns to their own past. Since the universe is homogeneous, there are such curves through every event.

**Physical status.** Our universe is not rotating like this: CMB isotropy limits cosmic rotation to tiny values. The Gödel solution is important as a **proof of principle**: Einstein's equations, with reasonable matter, allow time travel. General relativity alone does not forbid closed timelike curves.


## Prompt 2

**Zvi:** What was Einstein's reaction to Gödel's solution?

**Claude:**

Gödel presented the solution in the 1949 volume celebrating Einstein's 70th birthday (*Albert Einstein: Philosopher-Scientist*). In his "Reply to Criticisms" in the same volume, Einstein responded thoughtfully:
- He called Gödel's essay "an important contribution to the general theory of relativity, especially to the analysis of the concept of time."
- He admitted that the problem had **already disturbed him when he was building general relativity**: whether a closed time-loop would mean that the distinction between "earlier" and "later" loses its objective meaning.
- He suggested that it would be interesting to weigh **whether such solutions should be excluded on physical grounds**.

Gödel's own motive was philosophical. He read the solution as support for the view (Parmenides, Kant, McTaggart) that the flow of time is not objective: if some physically possible worlds have no global time, then "time" as an objective passing may be an illusion even in ours.

Einstein and Gödel were close friends at Princeton, famously walking home together every day. The exchange shows Einstein taking the result seriously as a puzzle about the foundations of his theory, rather than dismissing it.


## Prompt 3

**Zvi:** Why is the grandfather paradox a logical contradiction rather than a physical one?

**Claude:**

Because the paradox doesn't depend on any physical law; it is a **contradiction among the facts it asks us to accept**.

**The story:** you travel back and prevent your grandfather from meeting your grandmother. Then you are never born, so you never travel back, so your grandfather does meet her, so you are born, so you travel back…

**The logical form.** Let $`P`$ = "the traveller is born". The story asserts that $`P`$ implies the time trip, which implies $`\neg P`$, and that $`\neg P`$ implies no trip, which implies $`P`$. So $`P\leftrightarrow\neg P`$, which is a contradiction in **propositional logic**. No possible history (no consistent assignment of truth values to events) satisfies all the constraints. It has the same structure as "this sentence is false".

**Why this matters.** Physics describes *which histories are possible*, and a history is a single, consistent assignment of events to spacetime. A contradictory "history" is not a history at all, so physics never has to produce it. The real physical question is therefore not "how is the contradiction resolved?" but:
- **Do CTCs exist?** (A physical question.)
- **If they do, do the laws plus the CTCs admit a consistent history for every initial condition?** (A mathematical question about the existence of solutions.)

The grandfather story simply describes a configuration with no consistent solution. Possible physical responses are: the laws forbid CTCs (chronology protection); the laws restrict initial conditions (Novikov); or we change what "history" means (many worlds).


## Prompt 4

**Zvi:** How does the Novikov self-consistency principle resolve the paradox?

**Claude:**

**The Novikov self-consistency principle** (Igor Novikov, 1980s; developed by Friedman, Morris, Novikov, Echeverria, Klinkhammer, Thorne and others around 1990–91): **the only histories that can occur, locally, are globally self-consistent ones.** The probability of any event that would create a paradox is zero.

**How it resolves the paradox.** The traveller can go back, but whatever they do was always part of history. Every attempt to kill the grandfather fails for mundane reasons (the gun jams, they slip, they mistake someone else for him) because the successful attempt is not part of any consistent solution of the equations. There is no "changing" the past, only being part of it.

**Physics evidence.** Echeverria, Klinkhammer and Thorne (1991) studied **billiard balls** passing through a wormhole time machine. A ball enters the future mouth, comes out of the past mouth and could knock its earlier self off course (a "grandfather" configuration). They found that:
- for every initial condition they examined, **at least one** self-consistent trajectory exists (typically a glancing collision that sends the ball into the wormhole on exactly the right path);
- often there are **multiple** consistent solutions, so the initial data no longer determine the future uniquely.

So the principle is consistent with classical mechanics in these models. The cost is the **loss of determinism**: initial conditions underdetermine history.

**Criticism.** Taken as a law, the principle looks like a constraint imposed by fiat, and it restricts free choices in a way some find unsatisfying. Taken as a theorem (that consistent solutions always exist for given laws), it is model-dependent.


## Prompt 5

**Zvi:** How does the many-worlds interpretation of quantum mechanics resolve the paradox?

**Claude:**

**The idea (David Deutsch, 1991).** Treat time travel quantum mechanically, in the many-worlds (Everett) picture. The traveller who goes back doesn't arrive in *their own* past, but in **another branch** of the universal wave function. They can stop the grandfather in that branch. In that branch the traveller is never born, but the traveller came from a different branch where he was. No contradiction: different worlds, different facts.

**The mathematics (Deutsch's model).** A quantum system interacts with a copy of itself on a closed timelike curve. The state $`\sigma`$ on the CTC must be self-consistent:
```math
\sigma=\mathrm{Tr}_{\mathrm{CR}}\big[U(\rho\otimes\sigma)U^\dagger\big],
```
where $`\rho`$ is the incoming chronology-respecting state and $`U`$ the interaction. Such a **fixed-point density matrix $`\sigma`$ always exists**, by Brouwer/Schauder: the map is a continuous map from the convex compact set of density matrices to itself.

For the grandfather circuit (a NOT gate on the loop), the fixed point is the **50/50 mixture**: in half of the branches the grandfather is killed, in half he isn't, and every branch is consistent.

**Consequences and controversies:**
- Deutsch CTCs are **non-linear** in $`\rho`$, which leads to surprising computational power: Aaronson and Watrous (2009) showed that computers with Deutsch CTCs could solve **PSPACE** problems efficiently, quantum or classical.
- An alternative model, "postselected" CTCs (Lloyd et al. 2011), behaves differently. The choice between models is unresolved.
- Philosophically, critics argue that the many-worlds resolution avoids the paradox by redefining "the past", so the traveller never really visits their own history.


## Prompt 6

**Zvi:** Can we model time travel as a fixed-point problem, in which the history of the universe must be a fixed point of the map that sends a history to the history it causes?

**Claude:**

Yes. This is exactly the right mathematical framing.

**The setup.** Let $`\mathcal H`$ be the set of possible histories (complete descriptions of events), and let $`\Phi:\mathcal H\to\mathcal H`$ map a history to the history it *causes*: run the laws forward, including whatever goes back in time along the CTC. A history is **self-consistent** if and only if
```math
\Phi(h)=h .
```

**What different fixed-point theorems say:**
1. **Deterministic, discrete histories** (finite states). $`\Phi`$ is just a function on a finite set. It may have **no** fixed point (the grandfather paradox, e.g. $`\Phi=`$ NOT on one bit), **one** (consistent and determined) or **several** (consistent but underdetermined: "bootstrap" or "information from nowhere" paradoxes).
2. **Continuous histories** (classical fields, billiard-ball positions). If $`\mathcal H`$ is a compact convex set and $`\Phi`$ is continuous, **Brouwer's (or Schauder's) theorem guarantees a fixed point**. That is essentially why Echeverria–Klinkhammer–Thorne always found consistent billiard-ball solutions: the continuous family of glancing collisions interpolates between "hits" and "misses", and the intermediate value theorem finds a consistent one.
3. **Probabilistic histories.** Replace histories by probability distributions, and $`\Phi`$ by a stochastic map (a Markov kernel). A **stationary distribution always exists** (Perron–Frobenius, or Brouwer on the simplex). The grandfather NOT gate gets the fixed point $`(\frac12,\frac12)`$. This is the classical analogue of Deutsch's quantum model.

**The lesson.** Paradoxes come from **discreteness plus determinism**. Smooth or probabilistic laws always admit consistent histories, at the price of losing uniqueness (several fixed points) or determinism (mixtures).

**A deep link** (next question): the non-existence of fixed points is exactly what drives diagonal arguments in logic.

![Two small plots of a map on the bits 0 and 1: on the left neither point lies on the diagonal; on the right both are circled fixed points.](fig/cosmos-time-travel-p06-1.svg)

*Figure 1. Modelling a time loop as a map F from what is sent back to what then happens. A consistent history is a fixed point F(b) = b. The grandfather paradox is a map with no fixed point (F = not), the same structure as the liar sentence; Novikov's principle says that only fixed points are physical.*


## Prompt 7

**Zvi:** Is there a connection between the grandfather paradox, the liar paradox, and Gödel's incompleteness theorems?

**Claude:**

Yes. There is a precise common structure: **Lawvere's fixed-point theorem** (1969).

**The theorem (informally).** If there is a map $`f:A\to Y^A`$ that is **surjective** (every function $`A\to Y`$ is of the form $`f(a)`$ for some $`a`$), then **every** function $`g:Y\to Y`$ has a fixed point.

**Contrapositive:** if some $`g:Y\to Y`$ has **no** fixed point, then no such surjection exists. This single statement yields:
- **Cantor's theorem** ($`Y=\{0,1\}`$, $`g=`$ negation): there is no surjection $`A\to\mathcal P(A)`$.
- **The liar paradox and Tarski's undefinability of truth:** if a language could define its own truth predicate, the negation map would need a fixed point, a sentence equivalent to its own negation. Contradiction.
- **Gödel's first incompleteness theorem:** the diagonal lemma constructs a sentence $`G`$ with $`G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)`$, a fixed point of "is not provable". Since that map *does* have a fixed point (self-reference is possible in arithmetic), the conclusion is that provability can't coincide with truth.
- **Turing's halting problem:** the same diagonal construction.

**The grandfather paradox fits the same template.** A CTC makes the future "talk to" the past: the state at the end of the loop determines the state at its start. That is the self-reference. The grandfather mechanism ("if he lives, kill him") is a **fixed-point-free map** on the possible states (it is negation). By the Lawvere/diagonal logic, no consistent history exists, exactly as no consistent truth value exists for the liar sentence.

**The parallel resolutions:**
| logic | time travel |
|---|---|
| restrict self-reference (type hierarchies, Tarski levels) | chronology protection (no CTCs) |
| truth-value gaps or paraconsistent logics | Novikov: restrict which "sentences" (initial data) are allowed |
| probabilistic or many-valued truth (fixed points always exist) | Deutsch: probabilistic, many-worlds fixed points |

So the grandfather paradox is the liar paradox written in spacetime, and Gödel's incompleteness theorem and Gödel's rotating universe are, fittingly, cousins.


## Prompt 8

**Zvi:** Write a program for a simple cellular automaton with a time loop that finds all the self-consistent histories.

**Claude:**

Here is a self-contained program. Space is a ring of $`N`$ binary cells evolving by an elementary cellular automaton rule. A **time machine** takes the value of cell $`q`$ at time $`T`$ and sends it back to cell $`p`$ at time $`0`$. For every choice of the other $`N-1`$ initial cells (the "free past"), it finds all consistent values of the bit arriving from the future.

```python
"""Self-consistent histories of a 1D cellular automaton with a time loop.

Space: N cells in a ring.  Time: steps 0..T.  A 'time machine' takes the value of
cell q at time T and sends it back to cell p at time 0 (overwriting it).
A history is self-consistent if the bit that arrives at time 0 equals the bit that
cell q actually has at time T.  For every choice of the other N-1 initial cells
(the 'free past'), we find all consistent values of the portal bit.
"""
import itertools

def step(state, rule):
    N = len(state)
    return tuple((rule >> (4*state[(i-1) % N] + 2*state[i] + state[(i+1) % N])) & 1
                 for i in range(N))

def evolve(state, rule, T):
    for _ in range(T):
        state = step(state, rule)
    return state

def consistent_histories(N, T, rule, p, q):
    table = {}
    for free in itertools.product((0, 1), repeat=N-1):
        sols = []
        for b in (0, 1):                      # bit arriving from the future at cell p
            init = free[:p] + (b,) + free[p:]
            if evolve(init, rule, T)[q] == b: # it must equal the bit sent back
                sols.append(init)
        table[free] = sols
    return table

if __name__ == "__main__":
    N, T, p, q = 8, 5, 0, 3
    for rule in (30, 90, 110, 184):
        t = consistent_histories(N, T, rule, p, q)
        counts = [len(v) for v in t.values()]
        print(f"rule {rule:3d}: pasts with 0 consistent histories (paradox) = {counts.count(0):3d}, "
              f"exactly 1 = {counts.count(1):3d}, 2 (underdetermined) = {counts.count(2):3d}  "
              f"of {len(counts)}")
```

**Output** ($`N=8`$, $`T=5`$, portal from cell 3 at time 5 to cell 0 at time 0):

| rule | pasts with 0 consistent histories (paradox) | exactly 1 | 2 (underdetermined) |
|---|---|---|---|
| 30 | 26 | 64 | 38 |
| 90 | 0 | 128 | 0 |
| 110 | 39 | 55 | 34 |
| 184 | 5 | 68 | 55 |

**Interpretation:**
- **Paradoxes (0 solutions):** for these pasts, the bit sent back always contradicts itself. That is the grandfather configuration. Novikov's principle says such pasts **cannot occur**: the "free" initial cells are not free after all.
- **Underdetermined (2 solutions):** both values are consistent. Information appears "from nowhere" (a bootstrap paradox), and the laws don't decide which history happens.
- **Rule 90** is linear (XOR). For this portal geometry, the bit returned at time 5 does not depend on the bit that arrived, so there is always exactly one consistent history. Linear dynamics turns the loop into a well-posed equation.
- **Chaotic rules** (30, 110) produce many paradoxes and many ambiguous cases. Sensitive dependence makes the loop condition behave like a random constraint.

It's easy to extend: vary the portal (several cells, a delay $`T`$), or replace consistency by Deutsch's probabilistic rule (find stationary distributions of the induced Markov chain), and check that a consistent mixture always exists.

![Left: stacked bars for four automaton rules showing counts of paradoxical, unique and double histories. Right: a black-and-white space-time grid with an orange arrow from the bottom back to the top.](fig/cosmos-time-travel-p08-1.svg)

*Figure 2. Output of the dialogue's program: a ring of 8 cells evolves for 5 steps, and the value of cell 3 at the end is sent back to cell 0 at the start. For each choice of the other 7 initial cells, the time loop may admit no consistent history (a grandfather paradox), exactly one (Novikov consistency), or two (the past is underdetermined). Right: one consistent history; the orange arrow is the loop.*


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** Mostly *possible* universes rather than ours: Gödel's rotating cosmos, wormhole time machines, toy cellular automata. The Universe vertex here is accessed through **solutions of equations** (the Gödel metric, billiard-ball trajectories) and through **computation** (the cellular-automaton program), not observation. Our actual universe appears only as a constraint (it is not rotating).

**Discourse $`\mathcal D`$.** An unusually wide canon: general relativity (Gödel, Einstein's reply), physics of time machines (Novikov, Thorne), quantum foundations (Everett, Deutsch), and **mathematical logic** (the liar paradox, Gödel's incompleteness theorems, Lawvere's fixed-point theorem). The dialogue connected two Gödels: the logician of incompleteness and the cosmologist of CTCs.

**Learner $`\mathcal L`$.** You, steering from history (Gödel–Einstein) toward structure (fixed points), and then toward computation.

**Dynamics:**
- **The decisive reframing was prompt 6:** "Can we model time travel as a fixed-point problem?" It transformed a story ("kill your grandfather") into mathematics ($`\Phi(h)=h`$). Once there, the different resolutions (Novikov, Deutsch) became different fixed-point theorems, and existence, uniqueness and determinism became precise questions.
- **Prompt 7 closed a triangle across disciplines.** The learner's intuition that the grandfather paradox resembles the liar paradox was made exact through Lawvere's theorem. This is a high point of learning: a *structural analogy* turned into a *theorem*.
- **Prompt 8 grounded the abstraction in experiment.** The cellular automaton gives counts of paradoxical, determined and underdetermined pasts. The learner can now explore the space of "laws" and see how linearity or chaos changes the answers.
- **What could be strengthened:** the physical status of CTCs (Hawking's chronology protection conjecture; quantum-field-theory instabilities at Cauchy horizons) received little attention. That is where $`\mathcal U`$ might ultimately decide, by forbidding the loops altogether.
