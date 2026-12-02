# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The Universal Collection  [architecture-universal-collection], prompt 16
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#architecture-universal-collection-p16
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from math import comb, factorial
for k in [2, 3, 5, 8]:
    for n in [10, 100, 1000, 10000]:
        ratio = comb(n + k - 1, k) / (n**k / factorial(k))
        print(k, n, round(ratio, 6))
