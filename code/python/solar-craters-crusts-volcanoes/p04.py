# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Craters, Crusts, and Volcanoes  [solar-craters-crusts-volcanoes], prompt 4
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-craters-crusts-volcanoes-p4
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np

def fresh_profile(r, D=2.0):          # units: R = 1, D = 2
    return np.where(r <= 1, -0.2*D + (0.2*D + 0.036*D) * r**2,
                    0.036*D * np.maximum(r, 1e-9)**-3.0)

def depth_ratio_curve(tau_max=0.3, nr=800, rmax=6.0):
    r = np.linspace(0, rmax, nr + 1); dr = r[1] - r[0]
    h = fresh_profile(r)
    dt = 0.2 * dr**2                  # explicit scheme (stable)
    out, tau, next_rec = [], 0.0, 0.0
    rh = 0.5 * (r[1:] + r[:-1])
    while tau <= tau_max:
        if tau >= next_rec:
            rim = h[r <= 1.5].max(); floor = h.min()
            out.append((tau, (rim - floor) / 2.0))        # rim-to-floor depth / D
            next_rec += tau_max / 60
        flux = rh * np.diff(h) / dr
        lap = np.zeros_like(h)
        lap[1:-1] = (flux[1:] - flux[:-1]) / (dr * r[1:-1])
        lap[0] = 4 * (h[1] - h[0]) / dr**2                # symmetry at r = 0
        h = h + dt * lap; h[-1] = 0.0
        tau += dt
    return np.array(out)
