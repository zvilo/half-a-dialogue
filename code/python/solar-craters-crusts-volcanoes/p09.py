# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Craters, Crusts, and Volcanoes  [solar-craters-crusts-volcanoes], prompt 9
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-craters-crusts-volcanoes-p9
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
e, a_AU, S0 = 0.2056, 0.3871, 1361.0
P_orb = 87.969                      # days
n = 2 * np.pi / P_orb
spin = 1.5 * n                      # 3:2 resonance
t = np.linspace(0, 2 * P_orb, 400001)[:-1]
M = n * t
E = M.copy()
for _ in range(50):                 # solve Kepler's equation
    E = E - (E - e*np.sin(E) - M) / (1 - e*np.cos(E))
nu = 2 * np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
r = a_AU * (1 - e*np.cos(E))
for L in range(0, 360, 45):
    h = np.radians(L) + spin * t - nu   # angle between local meridian and the Sun
    I = np.mean(S0 / r**2 * np.clip(np.cos(h), 0, None))
    print(L, round(I))
