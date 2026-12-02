# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Regression  [approx-regression], prompt 12
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#approx-regression-p12
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np, cvxpy as cp
from scipy.stats import norm

x = np.sort(sample); n = len(x)
q = norm.ppf((np.arange(1, n + 1) - 0.5) / n)   # plotting positions, see below
mu, sigma = cp.Variable(), cp.Variable(nonneg=True)
cp.Problem(cp.Minimize(cp.sum_squares(x - mu - sigma * q))).solve()
print(mu.value, sigma.value)
