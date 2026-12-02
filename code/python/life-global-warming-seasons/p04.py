# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Global Warming and the Seasons  [life-global-warming-seasons], prompt 4
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#life-global-warming-seasons-p4
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
DAYS = 365.25

def determine_season_israel(temp):
    if temp < 15:
        return "Winter"
    elif temp < 25:
        return "Transitional Season"
    return "Summer"

def numeric(t=0.0, a=20.0, n=1_000_000):
    x = (np.arange(n) + 0.5) / n
    T = 20 + t + a * np.cos(2*np.pi*(x - 0.25))
    w = np.mean(T < 15); s = np.mean(T >= 25)
    return w*DAYS, (1-w-s)*DAYS, s*DAYS

def analytic(t=0.0, a=20.0):
    # fraction of the cycle with cos(phi) > c is arccos(c)/pi (for |c| <= 1)
    frac_above = lambda c: np.arccos(np.clip(c, -1, 1)) / np.pi
    summer = frac_above((5 - t) / a)
    winter = 1 - frac_above((-5 - t) / a)
    return winter*DAYS, (1-winter-summer)*DAYS, summer*DAYS

days = [determine_season_israel(20 + 20*np.cos(2*np.pi*((d+0.5)/365 - 0.25))) for d in range(365)]
print("day count (365 days):", {s: days.count(s) for s in set(days)})
print(" t    winter   transit.   summer   (numeric | analytic)")
for t in (0, 1, 2, 3, 5):
    nw, nt, ns = numeric(t); aw, at, as_ = analytic(t)
    print(f"{t:2d}  {nw:7.2f}  {nt:8.2f}  {ns:7.2f}  |  {aw:7.2f}  {at:8.2f}  {as_:7.2f}")
