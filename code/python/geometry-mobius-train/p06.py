# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Riding the M\"obius Train  [geometry-mobius-train], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#geometry-mobius-train-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np

L, A, B, n = 3.0, 1.6, 1.6, 2000   # half-length of the line, size of the loops, points per piece

def teardrop(sign_x, upper_first):
    """Balloon loop at x = sign_x * L. Upper branch first = clockwise at the east end."""
    t = np.linspace(0, 2 * np.pi, n)
    if not upper_first:
        t = t[::-1]
    return np.c_[sign_x * (L + A * (1 - np.cos(t))), B * np.sin(t) * (1 - np.cos(t)) / 2]

def segment(p, q):
    s = np.linspace(0, 1, n)[:, None]
    return p + s * (q - p)

def run(cycles=2, sE=1, sW=0):
    """sE, sW: switch positions (0 = upper branch, 1 = lower branch).
    A switch flips when the train leaves its loop."""
    pts, passes, states = [], [], [("east", sE, sW)]
    def add(piece):
        pts.extend(piece if not pts else piece[1:])
    O, E, W = np.array([0., 0.]), np.array([L, 0.]), np.array([-L, 0.])
    for _ in range(cycles):
        add(segment(O, E)); add(teardrop(+1, sE == 0)); sE ^= 1
        add(segment(E, O)); passes.append(len(pts) - 1); states.append(("west", sE, sW))
        add(segment(O, W)); add(teardrop(-1, sW == 0)); sW ^= 1
        add(segment(W, O)); passes.append(len(pts) - 1); states.append(("east", sE, sW))
    P = np.array(pts)
    d = np.diff(P, axis=0)
    keep = np.hypot(*d.T) > 1e-12
    heading = np.degrees(np.unwrap(np.arctan2(d[keep, 1], d[keep, 0])))   # total turning
    idx = np.r_[0, np.cumsum(keep)]
    heading = np.r_[heading[0], heading]
    return heading, [idx[p] for p in passes], states

heading, passes, states = run()
for k, p in enumerate(passes, 1):
    print(k, round(heading[p]), *states[k])
