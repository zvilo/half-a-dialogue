# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Entropy  [prob-entropy], prompt 2
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#prob-entropy-p2
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np

def markov_entropy_rate(P, base=2):
    P = np.asarray(P, float); m = len(P)
    # stationary distribution: solve pi (P - I) = 0 with sum(pi) = 1
    A = np.vstack([(P - np.eye(m)).T, np.ones(m)])
    b = np.zeros(m + 1); b[-1] = 1
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    with np.errstate(divide='ignore', invalid='ignore'):
        logs = np.where(P > 0, np.log(P), 0.0)
    H_rows = -(P * logs).sum(axis=1)
    return pi @ H_rows / np.log(base)

print(markov_entropy_rate([[3/4, 1/4], [1/4, 3/4]]))   # 0.8113 bits
