# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Recursive Functions and Their Sequences  [algebra-recursive-functions-sequences], prompt 7
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#algebra-recursive-functions-sequences-p7
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from fractions import Fraction

def berlekamp_massey(s):
    """Minimal connection polynomial C (list, C[0]=1) with sum_i C[i]*s[n-i] = 0."""
    s = [Fraction(x) for x in s]
    C, B, L, m, b = [Fraction(1)], [Fraction(1)], 0, 1, Fraction(1)
    for n in range(len(s)):
        d = s[n] + sum(C[i] * s[n - i] for i in range(1, L + 1))
        if d == 0:
            m += 1
            continue
        T = C[:]
        coef = d / b
        C = C + [Fraction(0)] * (len(B) + m - len(C))
        for i, Bi in enumerate(B):
            C[i + m] -= coef * Bi
        if 2 * L <= n:
            L, B, b, m = n + 1 - L, T, d, 1
        else:
            m += 1
    return C[:L + 1]          # recursion: s[n] = -sum_{i>=1} C[i] s[n-i]

fib = [1, 1, 2, 3, 5, 8, 13, 21]
alt = [1, -1, 1, -1, 1, -1, 1, -1]
print(berlekamp_massey(fib))   # expected [1, -1, -1]  (s_n = s_{n-1} + s_{n-2})
print(berlekamp_massey(alt))   # expected [1, 1]       (s_n = -s_{n-1})
