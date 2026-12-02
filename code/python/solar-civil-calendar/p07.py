# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The Civil Calendar  [solar-civil-calendar], prompt 7
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-civil-calendar-p7
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

from fractions import Fraction
x = Fraction(242189, 1000000)        # 365.242189 - 365
a, y = [], x
for _ in range(6):
    q = int(1 / y); a.append(q); y = 1 / y - q
    if y == 0: break
print("continued fraction:", a)
h0, h1, k0, k1 = 0, 1, 1, 0
for q in a:
    h0, h1 = h1, q*h1 + h0
    k0, k1 = k1, q*k1 + k0
    err = h1/k1 - 0.242189            # days per year
    print(f"{h1}/{k1}: error {err*86400:+.1f} s/yr, one day per {abs(1/err):,.0f} yr")
