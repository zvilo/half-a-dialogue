# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Radioactive Clocks on the Earth and the Moon  [solar-radioactive-clocks-earth-moon], prompt 9
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-radioactive-clocks-earth-moon-p9
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
c = 2.99792458e8
GM_S, GM_E, GM_M = 1.32712440018e20, 3.986004418e14, 4.9048695e12
AU, D_EM = 1.495978707e11, 3.844e8
R_M = 1.7374e6
W0 = 6.26368534e7                   # Earth geoid potential (gravity + rotation), m^2/s^2
YEAR, MONTH = 365.25636 * 86400, 27.321661 * 86400

t = np.linspace(0, 19 * YEAR, 4_000_001)    # 19 years: averages the monthly terms
w_y, w_m = 2*np.pi/YEAR, 2*np.pi/MONTH
B = AU * np.stack([np.cos(w_y*t), np.sin(w_y*t)])           # barycentre
Bv = AU * w_y * np.stack([-np.sin(w_y*t), np.cos(w_y*t)])
f = GM_M / (GM_E + GM_M)
u = np.stack([np.cos(w_m*t), np.sin(w_m*t)]); uv = w_m * np.stack([-np.sin(w_m*t), np.cos(w_m*t)])
E, Ev = B - f*D_EM*u, Bv - f*D_EM*uv                          # Earth centre
M, Mv = B + (1-f)*D_EM*u, Bv + (1-f)*D_EM*uv                  # Moon centre
rE, rM = np.linalg.norm(E, axis=0), np.linalg.norm(M, axis=0)
vE2, vM2 = (Ev**2).sum(0), (Mv**2).sum(0)

LE = (GM_S/rE + GM_M/D_EM + W0 + vE2/2) / c**2     # Earth-surface clock slowing
LM = (GM_S/rM + GM_E/D_EM + GM_M/R_M + vM2/2) / c**2   # Moon-surface clock slowing
diff = LE - LM
print(diff.mean(), diff.mean()*86400*1e6, "us/day;", diff.mean()*4.5e9, "years in 4.5 Gyr")
