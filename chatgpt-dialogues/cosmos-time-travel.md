# Time Travel

*Dark Matter and Dark Energy — Time Travel*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is the Gödel universe, and how does it allow closed timelike curves?

**ChatGPT:**

Imagine a clock that keeps ticking forward and nevertheless returns to the very event at which it started. Returning to the same room tomorrow would be unremarkable. Returning to the same room at the same spacetime event is what makes a closed timelike curve extraordinary.

In 1949 Kurt Gödel exhibited an exact solution of Einstein’s field equations containing pressureless matter in rotation, with a negative cosmological constant. It is homogeneous and stationary. The rotation is a property of the matter flow relative to local inertial frames. There is no privileged axle somewhere in space.

Here is a way to see the closed curves in the metric itself. Use signature $(-,+,+,+)$, set $c=1$, and choose dimensionless cylindrical coordinates with positive scale $a$. One form of the metric is

$$
\frac{ds^2}{4a^2}=-dt^2+dr^2+dz^2
+2\sqrt2\sinh^2 r\,dt\,d\phi
+\sinh^2 r(1-\sinh^2 r)\,d\phi^2.
$$

Hold $t,r,z$ fixed and go once around the angular coordinate $\phi$. Only the last term survives. For $r>\ln(1+\sqrt2)$ its coefficient is negative. The circle is timelike, and one of its two orientations is future-directed throughout. Periodicity of $\phi$ closes the path.

The elapsed proper time on that circle is $4\pi a\sinh r\sqrt{\sinh^2r-1}$, strictly positive. The coordinate $t$ stayed constant. That is precisely why $t$ cannot serve as a universal clock ordering all events. These circular paths generally require acceleration. The solution establishes a possibility within the field equations, without showing that our expanding universe has this geometry.

Gödel’s original paper is [*An Example of a New Type of Cosmological Solutions of Einstein’s Field Equations of Gravitation*](https://doi.org/10.1103/RevModPhys.21.447).

## Prompt 2

**Zvi:** What was Einstein's reaction to Gödel's solution?

**ChatGPT:**

Einstein took the problem seriously. In his 1949 reply in Paul Arthur Schilpp’s *Albert Einstein: Philosopher-Scientist*, he recalled being troubled by the issue when developing general relativity. He treated Gödel’s example as a reason to investigate whether such cosmological solutions could be excluded on physical grounds.

The distinction is easier to see if we try to synchronize clocks. Locally, two events on a short stretch of a traveler’s worldline have an unambiguous order. Extend that local ordering around a closed future-directed curve and a global contradiction appears **if** we insist on assigning each event a single real number that increases strictly along every such stretch. For the starting event $p$ we would obtain $T(p)<T(p)$.

Gödel had supplied a mathematical example where the desired global ordering fails. Einstein’s response left a physical question open. Could acceptable matter, initial conditions and cosmic evolution actually produce a world of that kind? A solution that exists for all time with closed curves already present raises a different issue from creating such curves in a region that once had ordinary causality.

The historical source is Einstein’s “Remarks Concerning the Essays Brought Together in This Co-operative Volume,” pp. 665–688. I am paraphrasing his position.

## Prompt 3

**Zvi:** Why is the grandfather paradox a logical contradiction rather than a physical one?

**ChatGPT:**

A contradiction arises when we impose incompatible conditions on **one history**. A closed path by itself contains no proposition and its negation. Let’s make the extra assumptions visible.

Let $B$ mean that the traveler is born and $P$ mean that the traveler successfully prevents the ancestral event required for that birth. Suppose we stipulate that birth guarantees the trip and its success, so $B\Rightarrow P$. Success prevents the birth, so $P\Rightarrow\neg B$. If we also stipulate $B$, we derive both $B$ and $\neg B$.

There is a subtle point here. The first two implications alone admit the history $B=P=\text{false}$. To rule that out as well we would need an additional premise, such as the guarantee that absent successful intervention the birth takes place. Popular tellings often smuggle that premise into the story.

A physical theory can respond by showing that some stipulated conditions cannot be realized together. A traveler may intend an outcome without being able to guarantee it. Alternatively, a spacetime may have no route into the relevant past. The logic tells us the package of premises is inconsistent. Dynamics must tell us which packages are possible.

## Prompt 4

**Zvi:** How does the Novikov self-consistency principle resolve the paradox?

**ChatGPT:**

Novikov’s proposal is to impose agreement around the entire loop as a condition on physical solutions. The earlier event already includes the influence of the visitor from the future. There is no first version of the past waiting to be overwritten.

Consider a billiard ball entering a hypothetical wormhole and emerging earlier near its own incoming path. A head-on collision seems capable of knocking the younger ball away from the entrance. But that prediction used a path computed without the collision. Try a grazing impact instead. It can deflect the younger ball into the entrance at just the angle needed for the older ball to emerge and deliver that same grazing impact.

How would we check it? Guess the older ball’s exit position, velocity and time. Solve the ordinary collision equations for both balls, propagate the younger ball to the entrance, and apply the wormhole’s specified time and position identification. Compare the resulting exit data with the guess. Every component must match.

This is a boundary-value problem. A consistency rule can discard an impossible trajectory while leaving several possible ones. It supplies no automatic probability distribution over them, and it is no general existence theorem. The collision models studied by Echeverria, Klinkhammer and Thorne in [*Billiard Balls in Wormhole Spacetimes with Closed Timelike Curves*](https://doi.org/10.1103/PhysRevD.44.1077) give a concrete setting for exploring that distinction.

## Prompt 5

**Zvi:** How does the many-worlds interpretation of quantum mechanics resolve the paradox?

**ChatGPT:**

The familiar branching story changes which history a statement refers to. Suppose the traveler comes from branch $A$ and prevents the corresponding birth in branch $B$. Then $B_A$ and $\neg B_B$ can both hold, just as two different families can have different descendants. The traveler’s origin in $A$ is still accounted for.

The missing step is physical. Ordinary Everettian quantum mechanics describes how components of a quantum state become effectively independent through decoherence. It provides no general mechanism for moving from one component into another component’s past. The branching story needs a further rule for the time connection.

David Deutsch proposed a specific quantum consistency model in [*Quantum Mechanics near Closed Timelike Lines* (1991)](https://doi.org/10.1103/PhysRevD.44.3197). Let $\rho$ describe the ordinary input, $\sigma$ the system circulating on the loop, and $U$ their interaction. The returning loop state must satisfy

$$
\sigma=\mathrm{Tr}_{\rm ordinary}\!\left[U(\rho\otimes\sigma)U^\dagger\right].
$$

The partial trace discards the ordinary output. It is the reduced density matrix of the loop that must agree. For a bit flip $X$, the state $I/2$ satisfies $X(I/2)X^\dagger=I/2$. Neither classical bit value survives a single flip. Yet the probability distribution assigning half to each value does. Even the pure quantum state $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ is unchanged by $X$.

So there are two different ways to remove the apparent contradiction. One gives statements distinct branch labels. The other asks a different mathematical object to be consistent. The equation alone does not establish that travel between branches occurs.

## Prompt 6

**Zvi:** Can we model time travel as a fixed-point problem, in which the history of the universe must be a fixed point of the map that sends a history to the history it causes?

**ChatGPT:**

Yes. Your proposal becomes particularly useful if we **cut the loop at one place**. Instead of guessing the whole history, guess only the data $x$ crossing that cut. Hold the outside inputs $u$ fixed. Evolve once around the loop, including the identification of the two ends, and call the returning data $F_u(x)$. The condition is

$$
F_u(x)=x.
$$

If the cut data determine a unique evolution, each fixed point reconstructs one consistent history with a marked starting time. If evolution is underdetermined, use a relation $R_u$ and seek pairs $(x,x)\in R_u$. Some distinct histories may then share the same cut data.

| Return map on one classical bit | Consistent starting values | Consequence |
|---|---|---|
| $F(x)=1-x$ | None | Incompatible conditions |
| $F(x)=0$ | Only 0 | Unique history |
| $F(x)=x$ | 0 and 1 | Consistency leaves a choice |

The first row becomes especially interesting after changing the state space. Let $p$ be the probability of a one. Then $p\mapsto1-p$ has the unique fixed distribution $p=1/2$. There is still no individual classical bit that returns unchanged. A stationary ensemble and a pointwise consistent history answer different questions.

For a finite-dimensional quantum system the density matrices form a compact convex subset of a real vector space of Hermitian matrices. The Deutsch return map with fixed input is continuous and maps this set to itself. Brouwer’s fixed-point theorem gives existence. It guarantees neither uniqueness nor convergence of naive iteration. Starting the classical probability map at zero produces $0,1,0,1,\ldots$ forever despite the fixed point at one half.

## Prompt 7

**Zvi:** Is there a connection between the grandfather paradox, the liar paradox, and Gödel's incompleteness theorems?

**ChatGPT:**

The shared structure is a statement or process that refers back to itself through a transformation. The difference lies in the transformation and what its fixed point would mean.

**The time loop.** A device receives a bit, flips it and returns it to the same event. Consistency demands $x=1-x$. There is no solution in $\{0,1\}$.

**The liar.** If a sentence says of itself that it is false, unrestricted truth evaluation with two truth values gives the same impossible Boolean equation. Here the feedback comes from the truth predicate, with no physical signal traveling backward.

**Gödel’s sentence.** For a suitable effectively axiomatized arithmetic theory $T$, the diagonal lemma constructs a sentence $G$ such that

$$
T\vdash G\leftrightarrow\neg\mathrm{Prov}_T(\ulcorner G\urcorner).
$$

The expression on the right says that no code of a $T$-proof of $G$ exists. It speaks about **provability**. If a consistent $T$ proved $G$, the actual finite proof could be encoded, allowing $T$ to prove its provability as well as its negation. Thus $T$ cannot prove $G$. For the original Gödel construction, ruling out a proof of $\neg G$ uses a stronger hypothesis such as $\omega$-consistency. Rosser’s variant obtains incompleteness under consistency alone for the usual sufficiently strong theories.

Here the fixed point has been constructed successfully at the level of formulas up to provable equivalence. What fails is the theory’s ability to settle every sentence. Treating the Gödel sentence as a liar would erase the distinction that makes the proof work. Gödel’s rotating cosmology and his arithmetic theorem also stand independently. Neither theorem implies the other.

## Prompt 8

**Zvi:** Write a program for a simple cellular automaton with a time loop that finds all the self-consistent histories.

**ChatGPT:**

Let space be a ring of $n$ binary cells, with simultaneous updates. Let time be a second ring of length $T$. If $A$ is one update, the last row must update to the first, so we seek $A^T(x)=x$. A history whose smallest period divides $T$ also qualifies.

Here is a complete Python program. An elementary rule is an eight-bit lookup table. The neighborhood $abc$ selects bit $4a+2b+c$, with the least significant bit numbered zero.

~~~python
from itertools import product

def step(row, rule):
    n = len(row)
    return tuple((rule >> (4*row[j-1] + 2*row[j]
                           + row[(j+1) % n])) & 1
                 for j in range(n))

def histories(n, T, rule, *, unmarked=False):
    if n < 1 or T < 1 or not 0 <= rule <= 255:
        raise ValueError("Require n,T positive and rule in 0..255")
    for start in product((0, 1), repeat=n):
        row = start
        path = []
        for _ in range(T):
            path.append(row)
            row = step(row, rule)
        if row != start:
            continue
        if unmarked and start != min(path):
            continue
        yield tuple(path)

def show(path):
    return " → ".join("".join(map(str, row)) for row in path)

if __name__ == "__main__":
    for h in histories(6, 3, 170, unmarked=True):
        print(show(h))
    assert len(list(histories(6, 3, 170))) == 8
    assert len(list(histories(6, 3, 170, unmarked=True))) == 4
    assert not list(histories(6, 3, 51))
    assert len(list(histories(6, 2, 51))) == 64
~~~

Rule 170 copies the right neighbor. The output with no preferred starting time is

~~~text
000000 → 000000 → 000000
001001 → 010010 → 100100
011011 → 110110 → 101101
111111 → 111111 → 111111
~~~

![Four histories of the six-cell shift rule. Each panel has three time rows followed by a dashed repeat of the initial row to verify closure.](figures/time-loop-automaton.svg)

The last row in each panel is an extra check, outside the three stored rows. A dark square means one. Look at the second panel. Each one moves one place left per tick and wraps at the edge. After three ticks the two ones have exchanged places. The whole configuration has returned.

We can verify completeness without trusting the code. A shift through $T$ places partitions the $n$ positions into $\gcd(n,T)$ cycles. The initial row must be constant on each cycle. Thus $2^{\gcd(n,T)}$ marked histories exist. Here we get eight. Two constant histories contribute one starting row each, and two period-three histories contribute three each. The unmarked option keeps the smallest row of each temporal orbit. It does not identify arbitrary spatial relabelings.

Rule 51 complements each cell. An odd loop length leaves no histories and an even one admits every starting row. The algorithm examines only $2^n$ initial rows because determinism supplies all later rows. It takes $O(2^n nT)$ time and $O(nT)$ working storage when the results are streamed.

## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

Your sixth question changes the role of the learner. Until then you are comparing proposed resolutions of a paradox. By proposing a return map, you supply a mathematical language in which several resolutions can be tested against one another. In the notation $\Delta_j=(\mathcal L_j,\mathcal U_j,\mathcal D_j)$, I would trace that change as follows.

| Exchanges | Learner $\mathcal L$ | Universe represented in the inquiry $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| 1–2 | Questions whether local time gives a global order | Rotating spacetime and clocks | Tests the sign of a metric coefficient |
| 3–4 | Separates intention from guaranteed outcome | A single constrained history | Lists premises and checks trajectories |
| 5–6 | Chooses what must return unchanged | Branches, bits, probabilities and quantum states | Replaces the story with a fixed-point equation |
| 7 | Tests the reach of the analogy | Truth values and formal proofs | Distinguishes negated truth from negated provability |
| 8–9 | Builds a test and reviews its assumptions | Finite spacetime grids | Enumerates solutions and independently counts them |

The most informative result for the simplex is the change from **zero** solutions to **one** without changing the verbal instruction “flip the bit.” When $\mathcal U$ contains individual bits, an odd loop has no solution. When it contains probability distributions, one stationary distribution exists. The discourse must now specify which sort of agreement counts as success. This is an interpretation of the questions, rather than a measurement of the learner’s private state.

For a transfer exercise, give a reader a three-state device that cycles $0\to1\to2\to0$. Ask for the consistent states after one tick, after three ticks, and for the stationary distribution. The answers are none, all three, and the uniform distribution. If the reader can explain why all three answers coexist, the dialogue has produced a reusable distinction between a state, a history and an ensemble.

[Dialogue index](README.md)
