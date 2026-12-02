# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The Speed of Sound on Venus  [solar-speed-sound-venus], prompt 7
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-speed-sound-venus-p7
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
R = 8.314462
def cp_co2(T):                       # J/(mol K), NIST Shomate fit, 298-1200 K
    t = T / 1000
    return 24.99735 + 55.18696*t - 33.69137*t**2 + 7.948387*t**3 - 0.136638/t**2
for T in (300, 400, 500, 600, 733, 800, 1000):
    g = cp_co2(T) / (cp_co2(T) - R)
    print(T, round(g, 3), round(np.sqrt(g*R*T/44.0095e-3)))
