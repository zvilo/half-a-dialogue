# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The Highest Mountain and the Shape of Asteroids  [solar-highest-mountain-shape-asteroids], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-highest-mountain-shape-asteroids-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
G, mp, e, eps0 = 6.674e-11, 1.6726e-27, 1.602e-19, 8.854e-12
k = e**2 / (4*np.pi*eps0)
A, rho = 20.0, 3000.0
a = (A*mp/rho)**(1/3)                     # 2.23 Angstrom
for R_km in (200, 300, 400):
    R = R_km*1e3
    print(R_km, 2*np.pi/3 * A**2 * R**2 / a**2)
print(k/(G*mp**2))                        # the true value
