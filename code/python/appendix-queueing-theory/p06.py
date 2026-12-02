# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Queueing Theory  [appendix-queueing-theory], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#appendix-queueing-theory-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
gamma = np.array([10.0, 0.0, 0.0])            # external arrivals per hour
mu = np.array([15.0, 14.0, 9.0])              # service rates per hour
P = np.array([[0.0, 1.0, 0.0],                # routing matrix P[i, j] = P(i -> j)
              [0.2, 0.0, 0.5],
              [0.0, 0.1, 0.0]])
lam = np.linalg.solve(np.eye(3) - P.T, gamma) # traffic equations: lam = gamma + P^T lam
rho = lam / mu
L = rho / (1 - rho); W = L / lam; Lq = rho**2 / (1 - rho); Wq = Lq / lam
