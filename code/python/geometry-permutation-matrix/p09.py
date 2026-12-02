# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Permutation Matrix  [geometry-permutation-matrix], prompt 9
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#geometry-permutation-matrix-p9
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
from fractions import Fraction
from math import gcd, pi

def lcm(a, b): return a * b // gcd(a, b)

def root_of_unity_order(z, tol=1e-10, max_den=10**4):
    """Order of a complex number z on the unit circle if it is a root of unity, else None."""
    if abs(abs(z) - 1) > tol: return None
    frac = Fraction(np.angle(z) / (2*pi)).limit_denominator(max_den)
    if abs(np.exp(2j*pi*float(frac)) - z) > tol: return None
    return frac.denominator

def matrix_order(W, tol=1e-10, max_den=10**4):
    """Order of a unitary matrix W (diagonalizable): lcm of eigenvalue orders, inf if any is not a root of unity."""
    n = 1
    for lam in np.linalg.eigvals(W):
        k = root_of_unity_order(lam, tol, max_den)
        if k is None: return float('inf')
        n = lcm(n, k)
    return n

def block_monomial_order(M, d, tol=1e-10):
    """Smallest n>0 with M^n = I for a block-monomial unitary M with d x d unitary blocks."""
    M = np.asarray(M, dtype=complex); m = M.shape[0] // d
    blk = lambda r, c: M[r*d:(r+1)*d, c*d:(c+1)*d]
    perm, block = [None]*m, [None]*m
    for c in range(m):
        rows = [r for r in range(m) if np.abs(blk(r, c)).max() > tol]
        if len(rows) != 1: raise ValueError("not block-monomial")
        perm[c], block[c] = rows[0], blk(rows[0], c)
    seen, n = [False]*m, 1
    for s in range(m):
        if seen[s]: continue
        length, W, j = 0, np.eye(d, dtype=complex), s
        while not seen[j]:
            seen[j] = True; W = block[j] @ W; j = perm[j]; length += 1
        k = matrix_order(W, tol)
        if k == float('inf'): return k
        n = lcm(n, length * k)
    return n


