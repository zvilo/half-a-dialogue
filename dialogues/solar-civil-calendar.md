# The Civil Calendar

*The Solar System — The Civil Calendar and the Length of the Year*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** How long is the tropical year, and how does it differ from the sidereal year?

**Claude:**

**Tropical year.** About **365.24219 days** (365 d 5 h 48 min 45 s). This is the mean time between successive passages of the Sun through the same point of its seasonal cycle, for example from one March equinox to the next. Because it follows the seasons, it is the year a civil calendar should track.

**Sidereal year.** About **365.25636 days** (365 d 6 h 9 min 10 s). This is the time the Earth takes to go once around the Sun relative to the distant stars.

**Why they differ (about 20 min 24 s).** The Earth's rotation axis precesses like a slowly wobbling top, with a period of about 25,770 years. The equinox points therefore slide westward along the ecliptic by about 50.3″ per year, towards the oncoming Sun. The Sun reaches the next equinox slightly before it has completed a full circuit relative to the stars. The fraction of the orbit it skips is
```math
\frac{50.3''}{360^\circ}\approx3.9\times10^{-5},\qquad 3.9\times10^{-5}\times365.25\ \text{d}\approx0.0142\ \text{d}\approx20.4\ \text{min}.
```

Two smaller points are worth knowing:
- **"The" tropical year is an average.** The interval from one March equinox to the next (about 365.24237 d today) differs by a minute or so from the interval between June solstices or September equinoxes. The reason is that the Earth's elliptical orbit and the precession of the perihelion make the Sun move at different speeds in different seasons. The number 365.24219 d is the mean over all points of the cycle.
- **It changes slowly.** The mean tropical year shortens by roughly half a second per century, and the day itself lengthens by tidal friction. Any calendar rule is therefore an approximation to a moving target over tens of thousands of years.

![Orbit diagram with the Sun, the Earth at the March equinox, and the equinox point shifted backwards along the orbit.](fig/solar-civil-calendar-p01-1.svg)

*Figure 1. Why the tropical and sidereal years differ. Precession of the Earth's axis moves the equinox point slowly westward along the orbit, so the Earth returns to the equinox about 20 minutes before completing a full circuit relative to the stars. The drift is greatly exaggerated in the drawing.*


## Prompt 2

**Zvi:** How does the Julian calendar approximate the tropical year, and how large is its error per century?

**Claude:**

**The Julian rule** (Julius Caesar, 46 BCE, with the help of the astronomer Sosigenes): every year has 365 days, and every fourth year has 366. The mean year is
```math
365+\tfrac14=365.25\ \text{days}.
```

**The error** is
```math
365.25-365.24219=0.00781\ \text{d per year}\approx11\ \text{min }15\ \text{s per year}.
```
That is **0.78 days per century**, or one full day every **128 years**. The calendar year is too long, so the calendar falls behind the Sun: the equinox arrives on ever earlier calendar dates.

**Accumulated drift.** From the Council of Nicaea (325 CE), when the March equinox fell on about March 21, to 1582, the drift was
```math
(1582-325)\times0.00781\approx9.8\ \text{days}.
```
By the 16th century the equinox was falling around March 11. This mattered to the Church because the date of Easter is tied to the spring equinox.

![Line falling from about 23 March in 45 BCE to 11 March in 1582.](fig/solar-civil-calendar-p02-1.svg)

*Figure 2. The date of the March equinox in the Julian calendar (mean drift, ignoring the four-year wobble). From about 21 March at the Council of Nicaea it slid to about 11 March by 1582, which is why ten days were removed.*


## Prompt 3

**Zvi:** What did the Gregorian reform of 1582 change, and why were ten days removed from the calendar?

**Claude:**

**What the reform did.** Pope Gregory XIII's bull *Inter gravissimas* (1582), based on the proposal of Aloysius Lilius and worked out by Christopher Clavius, made two changes and a third, less famous one.

1. **It removed ten days, once.** Thursday 4 October 1582 was followed by Friday 15 October 1582. The weekday cycle was not interrupted.
2. **It changed the leap rule.** A year divisible by 4 is a leap year, *except* century years, which are leap years only if divisible by 400. So 1600 and 2000 were leap years; 1700, 1800 and 1900 were not. This gives 97 leap years in 400 years:
   ```math
   365+\frac{97}{400}=365.2425\ \text{days}.
   ```
3. **It reformed the Easter computus.** The ecclesiastical Moon tables were corrected as well, with "epacts" adjusted by solar and lunar equations.

**Why ten days and not thirteen?** The aim was to restore the equinox to where it had been at the Council of Nicaea, about March 21, not where it had been in Caesar's time (about March 23). The drift from 325 to 1582 was about 9.8 days, rounded to 10.

**Adoption was slow.** Catholic countries switched in 1582–1584. Protestant German states followed in 1700, Britain and its colonies in 1752 (by then 11 days had to be dropped: 2 September was followed by 14 September), Russia in 1918 and Greece in 1923. This is why the "October Revolution" took place in November by the Gregorian calendar.

**Residual error.** The mean Gregorian year exceeds the mean tropical year by
```math
365.2425-365.24219=0.00031\ \text{d}\approx27\ \text{s per year},
```
about one day in 3,200 years. Measured against the March-equinox year (365.24237 d), which is what the reformers actually cared about, the drift is only about one day in 8,000 years.


## Prompt 4

**Zvi:** How does the Hebrew calendar keep Passover in the spring? Explain the 19-year Metonic cycle.

**Claude:**

**The Hebrew calendar is lunisolar.** Months follow the Moon; years follow the Sun.

- **Months.** Each month begins near the new moon. The calendar uses a fixed mean lunation, the *molad* interval, of 29 days 12 hours and 793 *halakim* ("parts", 1 hour = 1080 parts):
  ```math
  29+\frac{13753}{25920}=29.5305941\ \text{days}.
  ```
- **The problem.** Twelve lunar months make about 354.37 days, 10.9 days short of a solar year. A purely lunar calendar (like the Islamic one) lets every month, including Nisan, migrate through all seasons in about 33 years. The Torah requires Passover in the spring (*hodesh ha-aviv*, Deuteronomy 16:1).
- **The fix: a 13th month.** In 7 out of every 19 years a leap month, Adar I, is inserted. These are years **3, 6, 8, 11, 14, 17 and 19** of the cycle.

**Why 19 years? The Metonic cycle.** Meton of Athens (432 BCE), and Babylonian astronomers before him, noticed that
```math
235\ \text{lunar months}\approx19\ \text{solar years}:
```
```math
235\times29.530594=6939.69\ \text{d},\qquad19\times365.24219=6939.60\ \text{d}.
```
The two agree to about 2 hours. And $`19\times12+7=235`$, so 7 leap months in 19 years make the months and years come back into step.

The fixed arithmetic calendar used today is traditionally attributed to Hillel II (about 359 CE). It also contains postponement rules (*dehiyyot*), for example that Rosh Hashanah never falls on a Sunday, Wednesday or Friday. These shift individual years by a day or two but do not change the long-run mean.

![Bar chart over 38 years: bars drift negative by about 11 days per year and jump up by about 19 days in each leap year.](fig/solar-civil-calendar-p04-1.svg)

*Figure 3. How the Hebrew calendar stays with the seasons. Twelve lunar months fall 10.9 days short of the solar year, so the calendar drifts behind; each of the seven leap years (orange: years 3, 6, 8, 11, 14, 17 and 19 of the cycle) adds a 13th month and jumps it forward. After 19 years the offset returns almost exactly to its start.*


## Prompt 5

**Zvi:** Which calendar is more accurate in the long run, the Gregorian or the Hebrew? Compute the drift of each relative to the seasons.

**Claude:**

**Gregorian.** Mean year 365.2425 d. Drift relative to the mean tropical year:
```math
+0.00031\ \text{d/yr}\ \Rightarrow\ 1\ \text{day per}\ \approx3{,}200\ \text{years}.
```

**Hebrew.** Mean year
```math
\frac{235}{19}\times29.5305941=365.24682\ \text{d}.
```
Drift relative to the mean tropical year:
```math
365.24682-365.24219=0.00463\ \text{d/yr}\ \Rightarrow\ 1\ \text{day per}\ \approx216\ \text{years}.
```
Relative to the March-equinox year (365.24237 d) the figure is about one day per 225 years.

**Conclusion for the seasons.** The Gregorian calendar is about **15 times more accurate**. Since Hillel II (about 359 CE), the Hebrew calendar has drifted roughly 7–8 days later relative to the equinox. Passover is slowly moving towards summer. Without reform it would leave spring in a few tens of thousands of years, and long before that the leap-year schedule would no longer satisfy the traditional rule tying Nisan to the equinox.

**But "accuracy" depends on the goal.** The Hebrew calendar does something the Gregorian does not: it tracks the Moon. The molad month of 29.5305941 d exceeds today's mean synodic month (29.5305889 d) by only about 0.45 s. That amounts to about one day in roughly 16,000 years, a very good lunar approximation for a rule fixed in late antiquity. The Gregorian calendar ignores the Moon completely (except in the separate Easter tables). So:

| | seasons (Sun) | months (Moon) |
|---|---|---|
| Gregorian | 1 day / ~3,200 yr | not tracked |
| Hebrew | 1 day / ~216 yr | 1 day / ~16,000 yr |

![Three straight lines rising from zero; Julian steepest, Hebrew middle, Gregorian almost flat.](fig/solar-civil-calendar-p05-1.svg)

*Figure 4. Accumulated drift against the mean tropical year for the Julian, Hebrew and Gregorian rules. After 2,000 years the Julian calendar is off by 15.6 days, the Hebrew by 9.3 and the Gregorian by 0.6.*


## Prompt 6

**Zvi:** Is January 1 related to the winter solstice? If the civil year were meant to start at the solstice, by how many days would New Year's Day have to move?

**Claude:**

**January 1 is not astronomical; it is administrative.** In 153 BCE the Roman consuls began taking office on the Kalends of January, and the civil year was counted from then. When Caesar reformed the calendar in 46 BCE he kept that date.

**Its relation to the solstice is loose.**
- The Romans placed the winter solstice (*bruma*) on 25 December, VIII Kal. Ian. A Meeus-type calculation puts the true mean solstice of 45 BCE at about **23 December (Julian)**. So in Caesar's time January 1 was about 9 days after the real solstice and a week after the official one.
- Today, in the Gregorian calendar, the December solstice falls on **20, 21 or 22 December** (very rarely the 23rd, in some years of the 2300s). January 1 is therefore **10–11 days after the solstice.**

**If the civil year began at the solstice,** New Year's Day would have to move back by about **10 or 11 days**, to 21 or 22 December, with a wobble of about a day from year to year. A fixed calendar date cannot follow the solstice exactly. The leap-year pattern makes the solstice jump by about 6 hours each year and back by a day in each leap year, and the 400-year Gregorian cycle adds a slow sawtooth of about a day and a half (see the program in the next answers).

Other calendars made different choices. The French Republican calendar (1793–1805) started the year at the autumn equinox as observed in Paris. The Iranian solar calendar starts the year (Nowruz) at the March equinox, computed astronomically for Tehran each year. Both are tied to the season by construction, at the cost of needing an astronomical calculation instead of a simple rule.


## Prompt 7

**Zvi:** Can you compute the continued fraction of the fractional part of the tropical year? Which leap-year rules do its convergents give, and how do they compare with the Gregorian rule?

**Claude:**

Yes. Take the fractional part of the mean tropical year, $`x=0.242189`$.

**Continued fraction.**
```math
0.242189=\cfrac{1}{4+\cfrac{1}{7+\cfrac{1}{1+\cfrac{1}{3+\cfrac{1}{40+\dots}}}}}=[0;4,7,1,3,40,\dots]
```

**Convergents and the leap rules they give:**

| convergent | rule | mean year | error | 1 day drift per |
|---|---|---|---|---|
| 1/4 | 1 leap year in 4 (Julian) | 365.25000 | +674.9 s/yr | 128 yr |
| 7/29 | 7 leap years in 29 | 365.24138 | −70 s/yr | 1,235 yr |
| 8/33 | 8 leap years in 33 | 365.24242 | +20.3 s/yr | 4,251 yr |
| 31/128 | 31 leap years in 128 | 365.24219 | −0.1 s/yr | ~670,000 yr |
| (Gregorian 97/400) | 97 in 400 | 365.24250 | +26.9 s/yr | 3,215 yr |

**What the table says.**
- **8/33** is the rule associated with Omar Khayyam's Jalali calendar (Persia, 1079): 8 leap years in every 33. With a 33-year cycle it is *more accurate* than the Gregorian rule with its 400-year cycle.
- **31/128** is astonishing on paper: a rule "leap every 4 years, except skip one every 128 years". It is accurate to a tenth of a second per year. But this accuracy is illusory. The tropical year itself changes by about half a second per century, and the average depends on whether you measure from the equinox or the solstice (differences of order a minute). Any rule better than about 1 day in 5,000–10,000 years is fitting noise.
- **97/400 is not a convergent.** It is a deliberately "decimal" approximation: it is easy to apply (century years divisible by 400) and close enough to 8/33 in accuracy. Its large term 40 in the continued fraction tells you that 31/128 is a very good approximation, and 97/400 sits between the convergents 8/33 and 31/128 as a compromise.

The convergents are the *best* rational approximations: no fraction with a smaller denominator approximates $`x`$ better. That is the mathematical content behind the question "what is the best leap-year cycle of length at most $`N`$?".

Here is the code I used:
```python
from fractions import Fraction
x = Fraction(242189, 1000000)        # 365.242189 - 365
a, y = [], x
for _ in range(6):
    q = int(1 / y); a.append(q); y = 1 / y - q
    if y == 0: break
print("continued fraction:", a)
h0, h1, k0, k1 = 0, 1, 1, 0
for q in a:
    h0, h1 = h1, q*h1 + h0
    k0, k1 = k1, q*k1 + k0
    err = h1/k1 - 0.242189            # days per year
    print(f"{h1}/{k1}: error {err*86400:+.1f} s/yr, one day per {abs(1/err):,.0f} yr")
```

![Log-log scatter of rule error versus cycle length, error falling from 675 to 0.1 seconds per year.](fig/solar-civil-calendar-p07-1.svg)

*Figure 5. Error of leap-year rules against the length of their cycle. The blue points are convergents of the continued fraction of 0.242189 (the best approximations for their size); the Gregorian 97/400 (orange) is a convenient compromise between 8/33 and 31/128.*


## Prompt 8

**Zvi:** Write a Python program that computes the date of the winter solstice in the Gregorian calendar for the years 2000–2400 and plots its drift.

**Claude:**

Here is a program that computes the date and time of the December solstice for every year from 2000 to 2400 and plots it.

It uses Jean Meeus' polynomial for the instant of the **mean** December solstice (*Astronomical Algorithms*, ch. 27, valid 1000–3000 CE). I omitted the periodic correction terms, which shift the instant by up to about half an hour. So the times below are good to roughly an hour, plenty to see the drift. The conversion from Julian Day to the Gregorian date is Meeus' standard algorithm.

```python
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
```

**Output** (the fraction is the time of day; .5 = noon UT):
```
earliest: 2096 Dec 20.86   latest: 2303 Dec 23.10
2000 Dec 21.56     2024 Dec 21.39     2096 Dec 20.86
2100 Dec 21.83     2200 Dec 22.11     2300 Dec 22.38
2399 Dec 22.40     2400 Dec 21.65
```
(2000 Dec 21.56 corresponds to 13:27 TT; the observed solstice was at 13:37 UT, which gives an idea of the accuracy.)

**What the plot shows: a sawtooth on a sawtooth.**
1. **The 4-year teeth.** Each common year the solstice comes about 5 h 49 min later on the calendar. Each leap year resets it by a day.
2. **The century steps.** During each century the solstice creeps *earlier* by about 0.78 day, because 365.25 > 365.2422. Then in 2100, 2200 and 2300, which are *not* leap years, it jumps later by about a day. So the earliest date comes just before 2100 (Dec 20.86 in 2096), and dates climb from 2100 to the 2300s.
3. **The 400-year reset.** 2400 *is* a leap year, so there is no jump, and the cycle repeats.

The whole pattern spans about 2.2 days. That is the price of a rule-based calendar. For a few years in the early 2300s the solstice even falls on December 23 (Dec 23.10 in 2303). With the omitted periodic terms it could shift by up to half an hour, which may move the borderline cases across midnight.

![Dot plot of solstice date between December 20.9 and 23.1, with a sawtooth pattern resetting at the century years.](fig/solar-civil-calendar-p08-1.svg)

*Figure 6. Output of the solstice program. Four-year teeth from the leap-year rule sit on a century-scale sawtooth: the date creeps earlier during each century and jumps later in 2100, 2200 and 2300, which are not leap years.*


## Prompt 9

**Zvi:** Design a calendar for Mars. Which astronomical facts do you need, and which leap rule would you choose?

**Claude:**

A good Mars calendar starts from four astronomical facts.

1. **The sol (Martian solar day):** 24 h 39 min 35.244 s = 1.0274912 Earth days. This is the day colonists will live by.
2. **The Martian tropical year:** about **668.59 sols** (686.97 Earth days) from one northern spring equinox to the next. Published values differ in the second decimal place (668.59 to 668.60), depending on which seasonal point is used. Mars' large eccentricity and fast perihelion precession make the choice matter more than on Earth.
3. **The eccentricity is large (0.093).** The seasons are very unequal. In the northern hemisphere, spring lasts about 194 sols, summer 178, autumn 142 and winter 154. Equal-length months will not align with equal arcs of solar longitude ($`L_s`$), the angle Mars scientists use to label seasons.
4. **Mars has no useful moon for months.** Phobos orbits in 7.7 h and Deimos in 30.3 h. A month will be a purely conventional unit (or tied to $`L_s`$).

**The leap rule.** The fractional part is about 0.592. Its continued fraction gives the convergents
```math
\tfrac12,\quad\tfrac35,\quad\tfrac{13}{22},\quad\tfrac{16}{27},\ \dots
```
- 3/5 (three leap sols in five years) is accurate to about one sol per 125 Mars years.
- A "decimal" rule in the Gregorian spirit: **a year has 669 sols if it is odd or divisible by 10; otherwise 668. Except: years divisible by 100 are common, unless divisible by 500.** That gives a mean of $`0.5+0.1-0.01+0.002=0.592`$, accurate to about one sol in 10,000 Mars years. This is the rule of the Darian calendar proposed by Thomas Gangale in the 1980s.

Given the uncertainty of the fourth decimal of the year length, anything finer than this is meaningless.

**Months.** Two sensible options:
- **24 months of 27–28 sols** (roughly two per Earth month), each almost one $`L_s`$ "half-sign". Easy for weekly life (four weeks of 7 sols), but the months drift relative to season boundaries because of the eccentricity.
- **12 months defined by $`L_s`$ in 30° steps**, unequal in length (46 to 67 sols). This makes "the third month" always mean the same season, which matters for dust-storm season (near perihelion, $`L_s\approx250^\circ`$). It is more natural for farming and engineering, less natural for wages and rent.

**Epoch.** Mars scientists already count Mars Years from MY 1, which began at $`L_s=0`$ on 11 April 1955. That convention is worth adopting.

My choice would be: 24 months of 28 sols, with the last month of each quarter shortened to 27 or 28 sols to fit the year, the Darian leap rule, MY numbering, and $`L_s`$ printed on every calendar page.

![Left: grouped bars of season lengths for Mars and Earth. Right: log-log points of leap rules and their accuracy.](fig/solar-civil-calendar-p09-1.svg)

*Figure 7. Designing a Mars calendar. Left: Mars' eccentric orbit makes its seasons far more unequal than the Earth's (numbers on the bars are lengths in sols or days). Right: leap-sol rules for the fractional year 0.592; the Darian rule (odd years and multiples of 10, except multiples of 100 unless divisible by 500) drifts one sol in about 10,000 Mars years.*


## Prompt 10

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** The astronomical facts:
- three incommensurable periods (day, lunation, tropical year);
- precession, which separates the sidereal and tropical years;
- the slow secular change of all of these.

The core truth is that no integer rule can match an irrational ratio exactly, so every calendar is a rational approximation, and the continued fraction is the theory of the best ones.

**Discourse $`\mathcal D`$.** Calendars are where astronomy meets institutions:
- Roman administration chose January 1;
- the Church's concern for Easter forced the Gregorian reform;
- the Torah's spring requirement forced the Metonic intercalation;
- national politics delayed adoption by up to 336 years.

The dialogue also corrected some common folk beliefs: that January 1 is astronomically meaningful, and that "ten days" came from Caesar's time (it came from Nicaea).

**Learner $`\mathcal L`$.** The questions moved from definitions (Q1–Q3) to comparison (Q4–Q5), then to mathematical structure (Q7), computation (Q8) and design (Q9). Each step required using the previous one. The comparison question, "which calendar is more accurate?", was the pivot: the answer depends on whether one tracks the Sun or the Moon, which forced the learner to ask *what a calendar is for*.

**Dynamics.** The best movement was from **verification to construction**:
- the continued fraction turned a table of historical rules into a theorem about best approximations;
- the solstice program turned an abstract drift rate into a visible sawtooth;
- the Mars design forced the learner to decide which facts matter.

A useful self-correction emerged too: precision beyond about one day in 5,000–10,000 years is meaningless, because $`\mathcal U`$ itself is changing.

**What's missing.**
- Checking the solstice program against published ephemerides, for example the U.S. Naval Observatory's tables (I checked 2000 only).
- The Islamic and Chinese calendars, which make different trade-offs.
- An analysis of Easter, the original motivation of the Gregorian reform and a fine algorithmic object (Gauss' Easter formula).
- A real attempt by the learner to *break* the 31/128 rule by including the secular change of the year length.
