# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Craters, Crusts, and Volcanoes  [solar-craters-crusts-volcanoes], prompt 3
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-craters-crusts-volcanoes-p3
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import pandas as pd
df = pd.read_csv("lunar_crater_database_robbins_2018.csv")
D = df["DIAM_CIRC_IMG"].to_numpy() * 1e3
L, E = zip(*(energy(d) for d in D))
df["impactor_km"] = np.array(L) / 1e3
df["energy_J"] = E
