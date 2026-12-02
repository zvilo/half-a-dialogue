# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Permutation Matrix  [geometry-permutation-matrix], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#geometry-permutation-matrix-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from math import gcd

EXP = {1: 0, 1j: 1, -1: 2, -1j: 3}     # z = i**k  ->  k

def smallest_power_to_identity(P):
    """P: square matrix (list of lists or numpy array) with exactly one nonzero
    entry per row and column, each nonzero entry in {1, i, -1, -i}.
    Returns the smallest n > 0 with P^n = I."""
    m = len(P)
    target, phase = [None] * m, [None] * m          # column j  ->  row target[j], entry i**phase[j]
    for j in range(m):
        nz = [r for r in range(m) if P[r][j] != 0]
        if len(nz) != 1:
            raise ValueError(f"column {j} must have exactly one nonzero entry")
        z = complex(P[nz[0]][j])
        if z not in EXP:
            raise ValueError(f"entry {z} is not in {{1, i, -1, -i}}")
        target[j], phase[j] = nz[0], EXP[z]
    if sorted(target) != list(range(m)):
        raise ValueError("not a (generalized) permutation matrix")

    n, seen = 1, [False] * m
    for start in range(m):
        if seen[start]:
            continue
        length, e, j = 0, 0, start
        while not seen[j]:                           # walk the cycle containing `start`
            seen[j] = True
            e = (e + phase[j]) % 4                   # product of entries = i**e
            j = target[j]
            length += 1
        order_of_product = 4 // gcd(e, 4)            # order of i**e: 1, 2 or 4
        k = length * order_of_product
        n = n * k // gcd(n, k)                       # lcm
    return n
