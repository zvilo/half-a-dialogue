# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Craters, Crusts, and Volcanoes  [solar-craters-crusts-volcanoes], prompt 18
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-craters-crusts-volcanoes-p18
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
# (1) forced damped oscillator  x'' + (w0/Q) x' + w0^2 x = (F/m) cos(w t)
T0, Q = 53.9 * 60, 500             # gravest free oscillation 0S2 and its quality factor
T = 12.42 * 3600                   # M2 tidal period
w0, w = 2*np.pi/T0, 2*np.pi/T
r = w / w0
gain = 1 / np.sqrt((1 - r**2)**2 + (r/Q)**2)      # amplitude / static response
print(r, gain, 2*Q/w0/86400)                      # ratio, gain, days to steady state

# (2) energy budget
P_body = 0.11e12           # W, body-tide dissipation (Ray et al. 2001), order of magnitude
P_heat = 47e12             # W, Earth's surface heat flow
Myr = 3.156e13             # s
V_traps = 4e6 * 1e9        # m^3, Siberian Traps magma (order 3-4 million km^3)
E_melt = V_traps * 3000 * (1.2e6 + 4e5)   # ~1000 K of heating + latent heat
mantle_volume = 9.1e20     # m^3
local = P_body * Myr * (V_traps * 10 / mantle_volume)   # source region 10x magma volume
print(P_body*Myr, E_melt, local, local/E_melt, P_body/P_heat)

# (3) GR time dilation between the Earth's centre and surface (uniform-density estimate)
G, M, R, c = 6.674e-11, 5.972e24, 6.371e6, 2.998e8
print(0.5*G*M/R/c**2)
