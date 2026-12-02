# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The Civil Calendar  [solar-civil-calendar], prompt 8
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-civil-calendar-p8
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""December (winter) solstice dates in the Gregorian calendar, 2000-2400.
Uses Meeus' polynomial for the mean December solstice (Astronomical Algorithms,
ch. 27, valid for years 1000-3000, accuracy of order an hour); the periodic
corrections are omitted.  Times are in TT, which is ~1 minute ahead of UTC."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def dec_solstice_jde(year):
    Y = (year - 2000) / 1000.0
    return 2451900.05952 + 365242.74049*Y - 0.06223*Y**2 - 0.00823*Y**3 + 0.00032*Y**4

def jd_to_gregorian(jd):
    """Meeus' algorithm: Julian Day -> (year, month, day with fraction)."""
    jd = jd + 0.5
    Z = int(jd); F = jd - Z
    alpha = int((Z - 1867216.25) / 36524.25)
    A = Z + 1 + alpha - alpha // 4
    B = A + 1524; C = int((B - 122.1) / 365.25)
    D = int(365.25 * C); E = int((B - D) / 30.6001)
    day = B - D - int(30.6001 * E) + F
    month = E - 1 if E < 14 else E - 13
    year = C - 4716 if month > 2 else C - 4715
    return year, month, day

years = np.arange(2000, 2401)
days = []
for y in years:
    yy, m, d = jd_to_gregorian(dec_solstice_jde(y))
    assert m == 12
    days.append(d)
days = np.array(days)
print("earliest:", years[days.argmin()], f"Dec {days.min():.2f}",
      "  latest:", years[days.argmax()], f"Dec {days.max():.2f}")
for y in (2000, 2024, 2096, 2100, 2200, 2300, 2399, 2400):
    print(y, f"Dec {days[y-2000]:.2f}")
plt.figure(figsize=(8, 3.5))
plt.plot(years, days, ".", ms=3)
plt.xlabel("year"); plt.ylabel("December day (fractional)")
plt.title("Date of the December solstice in the Gregorian calendar")
plt.tight_layout(); plt.savefig("solstice_drift.png", dpi=130)
