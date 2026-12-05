# The Civil Calendar

*The Solar System — The Civil Calendar*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** How long is the tropical year, and how does it differ from the sidereal year?

**ChatGPT:**

Imagine two astronomers starting their stopwatches at the March equinox. One waits for the Sun to come back to the same position against distant stars. The other waits for the next March equinox. They will stop their watches at different times because the equinox itself moves.

Near the epoch J2000 the **mean tropical year** is about 365.24219 days, or 365 days, 5 hours, 48 minutes and 45 seconds. It measures a full turn of the Sun's mean longitude relative to the moving equinox. The **sidereal year** is about 365.25636 days, measured against a nearly fixed stellar reference. Subtraction gives about 20 minutes and 24 seconds.

Earth's rotation axis slowly precesses. The equinox moves westward, so the Sun meets it a little before completing its circuit against the stars. A seasonal calendar should follow the moving reference.

I used the word *mean* deliberately. Earth's orbital speed varies, and the position of perihelion relative to the seasons changes. An interval from one particular solstice to the next can differ from the mean tropical year. That detail will matter when we plot December.

## Prompt 2

**Zvi:** How does the Julian calendar approximate the tropical year, and how large is its error per century?

**ChatGPT:**

The Julian rule saves up a quarter of a day each year and spends the accumulated day every fourth year. Three years of 365 days and one of 366 give $1461/4=365.25$ days per year.

Using our modern reference, the excess is

$$
365.25-365.24219=0.00781\ \mathrm{day/year}.
$$

That is about 11 minutes 15 seconds a year, or **0.781 day per century**. A useful mental check is that 128 years accumulate almost exactly one day.

Which way does the equinox move? If the calendar takes longer than the seasons to finish a cycle, the next spring arrives before the calendar expects it. The equinox therefore tends to fall on an *earlier* Julian date. A single pair of years can hide that trend because an intervening February 29 moves the date abruptly. Compare complete four-year blocks to see the underlying error.

## Prompt 3

**Zvi:** What did the Gregorian reform of 1582 change, and why were ten days removed from the calendar?

**ChatGPT:**

The reform made two repairs. One reset the date. The other changed the rate at which the calendar would drift thereafter.

In the first adopting countries, Thursday, October 4, 1582, was followed by Friday, October 15. The week continued uninterrupted. Ten date labels were skipped to bring the March equinox back toward March 21, the conventional reference associated with the Council of Nicaea and the calculation of Easter. The choice of reference explains why the correction did not include all the drift since Julius Caesar. From 325 to 1582 our rough estimate gives $1257\times0.00781=9.82$ days. Other countries changed calendars later.

The new rule retains multiples of four as leap years, except that century years must also be divisible by 400. Thus 1900 and 2100 are ordinary years, while 2000 and 2400 are leap years. In four centuries the rule removes three of the Julian calendar's hundred leap days,

$$
365+\frac{100-3}{400}=365.2425.
$$

There is a pleasant side effect. The cycle contains 146,097 days, exactly 20,871 weeks. After 400 years the entire pattern of Gregorian dates and weekdays repeats. The sky has no obligation to repeat with it.

## Prompt 4

**Zvi:** How does the Hebrew calendar keep Passover in the spring? Explain the 19-year Metonic cycle.

**ChatGPT:**

Passover begins on 15 Nisan. A month follows the lunar phase cycle, so the middle of Nisan falls near a full moon. But twelve mean lunations take only about 354.37 days. Without a correction, Passover would move roughly eleven days earlier each solar year and eventually visit every season.

The fixed Hebrew calendar inserts an additional month in years **3, 6, 8, 11, 14, 17 and 19** of each cycle. In those years Adar I and Adar II precede Nisan. An extra month delays Nisan by about a lunation precisely when a succession of short years would otherwise carry it too far back.

Count the months. Twelve ordinary years and seven leap years give $12\times12+7\times13=235$ lunations. That is the Metonic approximation, 235 lunar months to 19 solar years. Using the traditional mean month of 29 days, 12 hours and 793 parts, with 1,080 parts per hour, gives

$$
235\left(29+\frac{12}{24}+\frac{793}{25920}\right)
=6939.6896\ \mathrm{days}\quad\text{approximately}.
$$

Nineteen mean tropical years take about 6939.6016 days. The mismatch is only a little over two hours per cycle. The actual dates also depend on the postponement rules for Rosh Hashanah and the resulting month lengths. The cycle keeps Passover in northern spring over historical timescales while allowing its civil date to vary considerably.

## Prompt 5

**Zvi:** Which calendar is more accurate in the long run, the Gregorian or the Hebrew? Compute the drift of each relative to the seasons.

**ChatGPT:**

For keeping a fixed date aligned with the **mean seasons**, the Gregorian calendar has the smaller average error. The Hebrew calendar also has to keep its months close to lunar phases. A Gregorian month can begin under any Moon.

Let's use the same 365.24219-day reference for both. The Hebrew mean follows directly from our count of lunations,

$$
Y_H=\frac{235}{19}\left(29+\frac{12}{24}+\frac{793}{25920}\right)
\approx365.2468222.
$$

| Calendar | Mean days per year | Excess days per century | Approximate time to gain one day |
|---|---:|---:|---:|
| Julian | 365.250000 | 0.781 | 128 years |
| Hebrew | 365.246822 | 0.463 | 216 years |
| Gregorian | 365.242500 | 0.031 | 3,226 years |

An excess means the festival tends to move later relative to the seasonal cycle. To predict the average motion of Passover **on the Gregorian calendar**, subtract the two calendar means directly. The difference is about 0.432 day per century, or one day in 231 years. A leap month can easily obscure that slow motion in a short sample.

These are rates calculated with a fixed astronomical reference. Projecting them thousands of years ahead assumes the length of the mean tropical year in days stays constant. Both Earth's orbit and its rotation evolve, so the last column is a comparison of rules rather than a schedule of future corrections.

## Prompt 6

**Zvi:** Is January 1 related to the winter solstice? If the civil year were meant to start at the solstice, by how many days would New Year's Day have to move?

**ChatGPT:**

January 1 is close to the northern winter solstice, but the civil convention comes from Roman political history. Roman consuls were taking office on January 1 by 153 BCE, well before the Julian reform. The Gregorian reform retained that opening of the year.

For an exact answer we have to decide whether the year begins at an astronomical instant or at midnight. If the solstice falls on December 21, move the opening midnight **11 days earlier**. December 22 gives ten days earlier. The arithmetic is easiest if you temporarily call January 1 “December 32.”

For example, the calculation below places the December 2000 solstice around 13:38 in Terrestrial Time on December 21. The interval from that instant to the following January 1 at midnight on the same time scale was about ten days, ten hours and 22 minutes. The date shift and the elapsed interval answer slightly different questions.

There is a design choice here. A fixed December 21 holiday is easy to publish indefinitely. Starting the year at the midnight containing the local solstice requires an astronomical prediction and a reference time zone. Two cities could otherwise start the same numbered year on different dates.

## Prompt 7

**Zvi:** Can you compute the continued fraction of the fractional part of the tropical year? Which leap-year rules do its convergents give, and how do they compare with the Gregorian rule?

**ChatGPT:**

Take $x=0.24219$ as an exact decimal for the calculation. Repeatedly invert the fractional remainder and record the integer part. The first reciprocal is about 4.129, so our first useful approximation is a quarter. Continuing gives

$$
x=[0;4,7,1,3,24,6,2,2].
$$

A fraction $p/q$ means adding $p$ days over $q$ years. Here are the first useful convergents alongside the Gregorian comparison.

| Leap days / years | Mean year in days | Signed error in seconds per year |
|---|---:|---:|
| $1/4$ | 365.2500000 | +674.78 |
| $7/29$ | 365.2413793 | −70.04 |
| $8/33$ | 365.2424242 | +20.24 |
| $31/128$ | 365.2421875 | −0.216 |
| Gregorian $97/400$ | 365.2425000 | +26.78 |

The 128-year rule has an unusually simple implementation. Make every fourth year leap and omit the leap day every 128th year. That leaves 31 of 32 candidates. For an arbitrary fraction we can spread corrections by making year $n$ leap whenever

$$
\left\lfloor\frac{np}{q}\right\rfloor-
\left\lfloor\frac{(n-1)p}{q}\right\rfloor=1.
$$

Summing over a cycle cancels the intermediate terms and leaves exactly $p$. Moving the starting phase changes where the corrections fall without changing their number.

Why stop at 128? The next convergent is $752/3105$. Its apparent precision depends on the last digits we fed into the algorithm. Changing the astronomical epoch or targeting December solstices instead of a mean year can change the ranking. Arithmetic can optimize a target only after we decide what we want the calendar to preserve.

## Prompt 8

**Zvi:** Write a Python program that computes the date of the winter solstice in the Gregorian calendar for the years 2000–2400 and plots its drift.

**ChatGPT:**

I would calculate each solstice independently. Simply adding 365.24219 days each year would build the very assumption we want to test into the program.

The code uses the December polynomial and periodic corrections from chapter 27 of Jean Meeus's *Astronomical Algorithms*. It expresses the resulting Julian ephemeris date as a Gregorian date in **Terrestrial Time (TT)**. The calendar labels are Gregorian throughout. The times are approximate astronomical predictions. Conversion to local civil dates centuries ahead would require assumptions about future timekeeping.

~~~python
from datetime import datetime, timedelta
from math import cos, radians
import matplotlib.pyplot as plt

# Meeus, Astronomical Algorithms, ch. 27. Angles in degrees.
terms = [
 (485,324.96,1934.136),(203,337.23,32964.467),(199,342.08,20.186),
 (182,27.85,445267.112),(156,73.14,45036.886),(136,171.52,22518.443),
 (77,222.54,65928.934),(74,296.72,3034.906),(70,243.58,9037.513),
 (58,119.81,33718.147),(52,297.17,150.678),(50,21.02,2281.226),
 (45,247.54,29929.562),(44,325.15,31555.956),(29,60.93,4443.417),
 (18,155.12,67555.328),(17,288.79,4562.452),(16,198.04,62894.029),
 (14,199.76,31436.921),(12,95.39,14577.848),(12,287.11,31931.756),
 (12,320.81,34777.259),(9,227.73,1222.114),(8,15.45,16859.074)]

def december(y):
    u = (y-2000)/1000
    j = (2451900.05952 + 365242.74049*u - 0.06223*u**2
         - 0.00823*u**3 + 0.00032*u**4)
    t = (j-2451545)/36525
    w = radians(35999.373*t-2.47)
    s = sum(A*cos(radians(B+C*t)) for A,B,C in terms)
    jde = j + 1e-5*s/(1+0.0334*cos(w)+0.0007*cos(2*w))
    return datetime(2000,1,1,12)+timedelta(days=jde-2451545)

years = list(range(2000,2401))
dates = [december(y) for y in years]
days = []
for y,d in zip(years,dates):
    print(d.strftime("%Y-%m-%d %H:%M TT"))
    days.append(21+(d-datetime(y,12,21)).total_seconds()/86400)
plt.rcParams.update({"svg.fonttype":"none","font.size":12})
fig,ax = plt.subplots(figsize=(10,4.8),layout="constrained")
ax.plot(years,days,color="#096b72",lw=1.2)
for y in (2100,2200,2300):
    ax.axvline(y,ls="--",color="#a54d21",lw=1.2)
ax.set(xlim=(2000,2400),xlabel="Gregorian year",
       ylabel="December day, including fraction (TT)",
       title="December solstice • dashed lines mark omitted leap days")
ax.grid(axis="y",alpha=.25)
fig.savefig("december-solstice.svg")
~~~

![December solstice dates oscillate in four-year groups and shift later at the three centuries that omit a leap day.](figures/december-solstice.svg)

*Read 21.5 as noon on December 21. The dashed lines mark 2100, 2200 and 2300. The leap day returns in 2400.*

I get December 21 at about 13:38 TT in 2000 and December 21 at about 15:23 TT in 2400. Across the 401 entries the earliest calendar position occurs on December 20 in 2096 and the latest on December 23 in 2303.

The endpoints move about **1 hour 45 minutes later**. Our mean-year table might have led you to expect $400\times0.00031=0.124$ day *earlier*. The discrepancy is informative. The polynomial's linear coefficient corresponds to a December-solstice year near 365.24274 days around 2000. Its higher terms and periodic corrections further change the interval. We have measured the return of one particular season, exactly the distinction we made at the start.

## Prompt 9

**Zvi:** Design a calendar for Mars. Which astronomical facts do you need, and which leap rule would you choose?

**ChatGPT:**

I would start year 1 at the prime-meridian midnight beginning the sol containing a chosen northern spring equinox. A **sol** is a Martian mean solar day, about 24 hours 39 minutes 35 seconds on Earth. For a civil calendar I would adopt a mean seasonal year of approximately 668.5921 sols. Counting Earth days instead gives the familiar orbital period of roughly 687 days, which is the wrong unit for a Martian work schedule.

Here is a workable design. Give each of 24 months 28 sols, then shorten months 6, 12, 18 and 24 to 27 sols. That makes $24\times28-4=668$ sols. In leap years restore the last sol of month 24.

I would choose 29 leap sols in 49 years. Use the floor-difference rule from question 7 with $p=29$ and $q=49$. The first five years then have 668, 669, 668, 669 and 668 sols. The mean is $668+29/49=668.5918367$ sols, short by about 0.0002633 sol per year, or roughly 23 Earth seconds. A 49-year block misses our adopted target by only 0.0129 sol.

One feature I would put on every calendar page is the Sun's areocentric longitude $L_s$. It runs through $0^\circ,90^\circ,180^\circ,270^\circ$ at the northern spring equinox, summer solstice, autumn equinox and winter solstice. Mars's eccentric orbit makes these seasons markedly unequal. Six equal-length months per quarter are useful for accounting, but a farmer would want the astronomical markers as well.

## Prompt 10

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

The most revealing pair of prompts is 5 and 8. In the fifth, we rank calendars using a mean year. In the eighth, the solstice calculation appears to contradict that ranking. I would pause there and ask the learner to defend both calculations before changing either one.

| Stage | Learner $\mathcal L$ | Universe $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| 1–3 | Chooses an astronomical reference | Rotation, orbital motion and precession | A historical correction becomes a rate calculation |
| 4–6 | Recognizes competing goals | Lunar phases, seasons and civic conventions | “Accurate” acquires a specified target |
| 7–8 | Designs a rule and tests it | A mean period and a particular returning event | A fraction makes a prediction that a plot qualifies |
| 9 | Transfers the method to Mars | A different day, year and orbital eccentricity | The learner becomes the calendar designer |

The compact knowledge worth keeping is a procedure. Choose a repeating event, choose the local unit, approximate the fractional remainder, then check the actual event dates. That procedure regenerates most of the dialogue from a few decisions.

For a final test, suppose a Martian council wants the same weekday on every New Year's Day. Does our 49-year cycle even return to the same weekday at its end? It contains $49\times668+29=32761$ sols. The first term is divisible by seven, and 29 leaves remainder one. With an uninterrupted seven-sol week the cycle ends one weekday ahead. The learner now has a new design problem and can explain exactly which requirement created it.

[Dialogue index](README.md)
