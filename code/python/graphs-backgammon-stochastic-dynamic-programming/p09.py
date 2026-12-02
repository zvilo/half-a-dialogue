# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 9
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p9
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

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
