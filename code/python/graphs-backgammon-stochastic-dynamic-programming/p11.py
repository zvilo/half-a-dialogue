# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 11
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p11
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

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
