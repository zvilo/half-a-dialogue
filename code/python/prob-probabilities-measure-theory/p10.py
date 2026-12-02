# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Probabilities and Measure Theory  [prob-probabilities-measure-theory], prompt 10
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#prob-probabilities-measure-theory-p10
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
import matplotlib.pyplot as plt

P = np.array([[0.75, 0.25], [0.25, 0.75]])

def cdf(x, depth=45):
    if x >= 1: return 1.0
    if x <= 0: return 0.0
    F, pre, last = 0.0, 1.0, None
    for _ in range(depth):
        x *= 2; d = int(x); x -= d
        p0, p1 = (0.5, 0.5) if last is None else (P[last, 0], P[last, 1])
        if d == 1:
            F += pre * p0; pre *= p1
        else:
            pre *= p0
        last = d
    return F

xs = np.linspace(0, 1, 4001)
plt.plot(xs, [cdf(x) for x in xs], lw=0.8)
plt.plot(xs, xs, "--", lw=0.5)          # uniform CDF for comparison
plt.title("CDF of the Markov-digit distribution"); plt.show()
