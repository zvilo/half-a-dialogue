# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Discrete Calculus  [recursion-discrete-calculus], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-discrete-calculus-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from fractions import Fraction
from math import comb

def bernoulli_plus(n):
    """B_0..B_n with the convention B_1 = +1/2."""
    B = [Fraction(0)] * (n + 1)
    B[0] = Fraction(1)
    for m in range(1, n + 1):
        B[m] = -sum(comb(m + 1, k) * B[k] for k in range(m)) / (m + 1)
    if n >= 1:
        B[1] = Fraction(1, 2)          # switch from B_1 = -1/2 to +1/2
    return B

def sum_poly_bernoulli(alpha):
    """alpha[j] = coefficient of x^j in p. Returns beta with a_m = sum beta[k] m^k."""
    n = len(alpha) - 1
    B = bernoulli_plus(n)
    beta = [Fraction(0)] * (n + 2)
    for j, a in enumerate(alpha):
        for k in range(j + 1):          # Faulhaber: S_j = 1/(j+1) sum C(j+1,k) B_k m^(j+1-k)
            beta[j + 1 - k] += Fraction(a) * comb(j + 1, k) * B[k] / (j + 1)
    return beta

def sum_poly_differences(alpha):
    """Same result via forward differences and C(m+1, k+1)."""
    n = len(alpha) - 1
    p = lambda x: sum(Fraction(a) * x**j for j, a in enumerate(alpha))
    vals = [p(i) for i in range(n + 1)]
    c = []
    while vals:                          # c_k = Delta^k p(0)
        c.append(vals[0])
        vals = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    beta = [Fraction(0)] * (n + 2)
    for k, ck in enumerate(c):
        # expand C(m+1, k+1) = prod_{t=0}^{k} (m + 1 - t) / (k+1)!
        poly = [Fraction(1)]
        for t in range(k + 1):           # multiply by (m + 1 - t)
            new = [Fraction(0)] * (len(poly) + 1)
            for d, coef in enumerate(poly):
                new[d] += coef * (1 - t)
                new[d + 1] += coef
            poly = new
        fact = 1
        for t in range(1, k + 2): fact *= t
        for d, coef in enumerate(poly):
            beta[d] += ck * coef / fact
    return beta

def evaluate(beta, m):
    return sum(b * m**k for k, b in enumerate(beta))

# --- tests against direct summation ---
import random
for trial in range(200):
    n = random.randint(0, 6)
    alpha = [Fraction(random.randint(-5, 5)) for _ in range(n + 1)]   # alpha_0 may be nonzero
    b1, b2 = sum_poly_bernoulli(alpha), sum_poly_differences(alpha)
    assert b1 == b2, (alpha, b1, b2)
    for m in range(0, 12):
        direct = sum(sum(a * Fraction(i)**j for j, a in enumerate(alpha)) for i in range(1, m + 1))
        assert evaluate(b1, m) == direct, (alpha, m)
print("both algorithms agree with direct summation")
