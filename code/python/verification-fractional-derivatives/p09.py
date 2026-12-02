# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Fractional Derivatives  [verification-fractional-derivatives], prompt 9
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-fractional-derivatives-p9
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from math import gamma, isclose

def frac_d_power(alpha, beta, x):
    """Riemann-Liouville D^alpha of x^beta (base point 0), beta > -1, x > 0."""
    c = beta + 1 - alpha
    if c <= 0 and float(c).is_integer():
        return 0.0                      # 1/Gamma has a zero here
    return gamma(beta + 1) / gamma(c) * x ** (beta - alpha)

assert isclose(frac_d_power(1, 3, 2.0), 3 * 2.0**2)
assert isclose(frac_d_power(0.5, 1, 4.0), 2 / 3.141592653589793**0.5 * 2.0)
