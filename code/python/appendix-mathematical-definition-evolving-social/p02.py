# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Mathematical Definition of Evolving Social Networks  [appendix-mathematical-definition-evolving-social], prompt 2
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#appendix-mathematical-definition-evolving-social-p2
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
rng = np.random.default_rng(0)
n, a, b, T = 200, 0.002, 0.02, 400
m = n * (n - 1) // 2
p = a / (a + b)
E = rng.random(m) < p                     # start in the stationary state
E0 = E.copy()
for t in range(1, T + 1):
    u = rng.random(m)
    E = np.where(E, u >= b, u < a)        # present edges survive w.p. 1-b; absent appear w.p. a
    if t in (1, 10, 50, 100):
        print(t, np.corrcoef(E0, E)[0, 1], (1 - a - b)**t)
