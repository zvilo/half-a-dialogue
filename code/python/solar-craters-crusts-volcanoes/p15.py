# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Craters, Crusts, and Volcanoes  [solar-craters-crusts-volcanoes], prompt 15
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-craters-crusts-volcanoes-p15
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from numpy.polynomial import legendre
def degree_power(X, lmax=6):
    C = np.clip(X @ X.T, -1, 1)
    out = []
    for l in range(1, lmax + 1):
        c = np.zeros(l + 1); c[l] = 1
        out.append(legendre.legval(C, c).sum() / len(X))
    return np.array(out)
