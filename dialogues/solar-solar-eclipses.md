# Solar Eclipses

*The Solar System — Solar Eclipses and the Hebrew Calendar*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Is it true that a total solar eclipse can only happen on the first day of a Hebrew month?

**Claude:**

**Almost, but not exactly.** A solar eclipse happens when the Moon passes between the Earth and the Sun, which is possible only at **new moon** (conjunction). The Hebrew month is designed to begin at the new moon, so solar eclipses fall **near Rosh Chodesh**. In practice, though, they usually fall on the **28th or 29th of the month**, sometimes the 1st, rarely the 30th. Usually *not* the 1st.

**Why not exactly the 1st?**
1. **The calendar uses a mean new moon, not the true one.** The month begins after the *molad*, the mean conjunction, computed with a fixed month length of 29.5306 d. The Moon's true conjunction can differ from the molad by up to about ±14 hours, because the Moon's orbit is elliptical and so is the Earth's.
2. **Postponements.** The rules of the fixed calendar can delay the start of the year (and hence of the months) by a day or two after the molad.
3. **Visibility tradition.** In the ancient calendar the month started when the thin crescent was first *seen*, about one to two days after conjunction. The fixed calendar keeps a similar offset, so the conjunction tends to fall on the last day or two of the old month.

**Recent and upcoming eclipses.** I computed the Hebrew dates with the arithmetic Hebrew calendar (the algorithms of Reingold and Dershowitz), for the UT date of greatest eclipse:

| date | type | Hebrew date |
|---|---|---|
| 1999 Aug 11 | total | 29 Av 5759 |
| 2006 Mar 29 | total | 29 Adar 5766 |
| 2009 Jul 22 | total | 1 Av 5769 |
| 2012 Nov 13 (14 local) | total | 29 Marheshvan 5773 (local) |
| 2015 Mar 20 | total | 29 Adar 5775 |
| 2016 Mar 9 | total | 29 Adar I 5776 |
| 2017 Aug 21 | total | 29 Av 5777 |
| 2019 Jul 2 | total | 29 Sivan 5779 |
| 2020 Dec 14 | total | 28 Kislev 5781 (during Hanukkah) |
| 2023 Oct 14 | annular | 29 Tishrei 5784 |
| 2024 Apr 8 | total | 29 Adar II 5784 |
| 2026 Aug 12 | total | 29 Av 5786 |
| 2027 Aug 2 | total | 28 Tammuz 5787 |

Of these 13 eclipses, only one fell on the 1st.

A caveat: the Hebrew day begins at sunset. For an eclipse seen in the afternoon or morning, the civil date and the Hebrew date match as in the table. Near the date line the local date can differ from UT, as in 2012, when the eclipse was seen at dawn on 14 November in Australia.

![Dot plot: orange dots grouped at days 28, 29 and 1; blue dots grouped at days 14 to 16.](fig/solar-solar-eclipses-p01-1.svg)

*Figure 1. Hebrew dates of 15 solar eclipses (1999–2028) and 9 total lunar eclipses (2018–2026), computed with the dialogue's calendar program. Solar eclipses fall on the 28th–29th or the 1st (the calendar follows the mean, not the true, new moon); lunar eclipses fall on the 14th–16th.*


## Prompt 2

**Zvi:** Is it true that a total solar eclipse can only happen in the middle of a Hebrew month?

**Claude:**

**No. That would be a *lunar* eclipse.** In the middle of the Hebrew month, on the 14th or 15th, the Moon is **full**: it is on the opposite side of the Earth from the Sun. It cannot then pass in front of the Sun. What *can* happen at full moon is that the Moon passes through the **Earth's shadow**, which is a lunar eclipse.

My calendar calculation confirms this for recent total lunar eclipses:

| date | Hebrew date |
|---|---|
| 2018 Jan 31 | 15 Shevat 5778 (Tu BiShvat) |
| 2018 Jul 27 | 15 Av 5778 (Tu B'Av) |
| 2021 May 26 | 15 Sivan 5781 |
| 2022 Nov 8 | 14 Marheshvan 5783 |
| 2025 Mar 14 | 14 Adar 5785 (Purim) |
| 2025 Sep 7 | 14 Elul 5785 |
| 2026 Mar 3 | 14 Adar 5786 (Purim) |

**The rule:**
- **solar eclipse ⇒ new moon ⇒ end or start of the month** (28th–1st);
- **lunar eclipse ⇒ full moon ⇒ middle of the month** (14th–15th).

This is a strong consistency check on any claim about eclipses in historical sources. An eclipse on Passover (15 Nisan), for example, can only be a lunar eclipse.


## Prompt 3

**Zvi:** Why is there not a solar eclipse every month?

**Claude:**

Because the Moon's orbit is **tilted by about 5.1°** relative to the Earth's orbit, the plane of the ecliptic.

**The geometry.**
- At most new moons, the Moon passes a little **above or below** the Sun as seen from the Earth. The Sun's diameter is only 0.5°, and 5° is ten times that. So there is no eclipse.
- The Moon's orbit crosses the ecliptic at two points, the **nodes**. An eclipse can occur only if the new moon (for a solar eclipse) or the full moon (for a lunar one) happens **close to a node**.

**Eclipse seasons.**
- The Sun passes each node once a year, so there are **two eclipse seasons per year**, each about 31–38 days long. A partial solar eclipse is possible if the new moon falls within about 15–18° of a node, and every eclipse season contains at least one new moon. So there are **at least two solar eclipses every year**, and at most five.
- The nodes are not fixed. They regress westward around the ecliptic with an **18.6-year** period. The eclipse seasons therefore come about 19 days earlier each year. The "eclipse year", between returns of the Sun to the same node, is 346.62 days.

**The Saros.** Three lunar periods nearly coincide after 18 years 11 days 8 hours:
```math
223\ \text{synodic months}\approx242\ \text{draconic months}\approx239\ \text{anomalistic months}\approx6585.3\ \text{days}.
```
- *Synodic*: new moon to new moon.
- *Draconic*: node to node.
- *Anomalistic*: perigee to perigee.

After one Saros the Sun, the Moon and the node return to nearly the same geometry, so a nearly identical eclipse recurs, shifted about 120° in longitude by the extra 8 hours. The Babylonians used such cycles to predict eclipses.

**Total solar eclipses are rare at any given place.** Somewhere on the Earth there is one about every 18 months. The path of totality is narrow, usually under 250 km, so any particular location sees one on average once in roughly 375 years.

![Dots oscillating between plus and minus 5 degrees; groups of dots inside a narrow shaded band near zero roughly every six months.](fig/solar-solar-eclipses-p03-1.svg)

*Figure 2. How far the new Moon passes above or below the Sun, month by month. Because the Moon's orbit is tilted 5.1° and the node cycle (27.21 d) is shorter than the month (29.53 d), the latitude at new moon drifts slowly; it is small enough for an eclipse only in two "seasons" about six months apart.*


## Prompt 4

**Zvi:** In the distant future, if the Moon appears smaller and the Sun appears bigger, will there no longer be total solar eclipses?

**Claude:**

**Yes. Eventually there will be only annular eclipses.**

**Today's balance is a coincidence.** The Sun is about 400 times wider than the Moon and about 400 times farther away, so their angular sizes are nearly equal:

| | smallest | largest |
|---|---|---|
| Sun | 31.5′ (aphelion, July) | 32.5′ (perihelion, January) |
| Moon (from the Earth's centre) | 29.4′ (far apogee) | 33.5′ (close perigee) |

Seen from the surface, with the Moon overhead, the observer is about 6,400 km closer, and the Moon can reach about 34.1′.

- A **total** eclipse needs the Moon to look larger than the Sun.
- If the Moon looks smaller, a ring of Sun remains: an **annular** eclipse.

Because the Moon's average apparent size (about 31.1′ geocentric) is slightly *smaller* than the Sun's, annular eclipses are already somewhat more common than total ones. In the Five Millennium Canon (−1999 to +3000), about 33% of solar eclipses are annular and 27% total, with the rest partial or hybrid (Espenak and Meeus 2006).

**The future.**
- **The Moon is receding** by about **3.8 cm per year**, measured by laser ranging to the retroreflectors left by Apollo and Lunokhod. The cause is tidal friction: the Earth's tidal bulge transfers angular momentum from the Earth's rotation to the Moon's orbit.
- **The Sun is slowly growing** as it ages.

**Estimate.** Total eclipses end when even the largest possible Moon (perigee, overhead) is smaller than the smallest Sun (aphelion), 31.48′. That requires a topocentric distance of
```math
d=\frac{3475\ \text{km}}{\tan31.48'}\approx379{,}500\ \text{km},
```
which corresponds to a closest perigee of about 385,800 km instead of today's 356,400 km. That is about **29,000 km more**.
- At 3.8 cm/yr, this takes about **770 million years**.
- If the Sun grows by about 5% in radius meanwhile, it takes only about 300 million years.

The commonly quoted figure is **about 600 million years**. The uncertainty comes from the Sun's growth and from the recession rate, which depends on the shapes of the ocean basins and has varied a lot in the past.

So the period in which human beings can watch total eclipses is a passing phase in the history of the Earth.

![Two horizontal range bars: Sun 31.5 to 32.5 arcminutes inside the wider Moon range 29.4 to 33.5.](fig/solar-solar-eclipses-p04-1.svg)

*Figure 3. Apparent diameters of the Sun and the Moon over their orbits. A total eclipse needs the Moon's disc to exceed the Sun's. As the Moon recedes (3.8 cm/yr) its range slides left; when even its largest size falls below 31.48′, in very roughly 600 million years, only annular eclipses remain.*


## Prompt 5

**Zvi:** In the distant past, if the Moon appeared smaller and the Sun appeared bigger, were there no total solar eclipses?

**Claude:**

**The premise is reversed. In the distant past the Moon appeared *larger*, not smaller,** and the Sun appeared slightly *smaller*. So total eclipses were **more** common and longer than today.

1. **The Moon was closer.** Because of the tidal recession described above, the Moon was nearer in the past. Tidal rhythmites (sediments recording the tides) from about 620 million years ago indicate a day of about 22 hours, about 13 lunar months per year, and an Earth–Moon distance of about **96.5% of today's** (Williams 2000). Earlier still it was much closer. Just after the giant impact it was perhaps only 3–5 Earth radii away, though nobody was there to watch.
2. **The young Sun was smaller.** A star like the Sun expands slowly during its life on the main sequence. Standard solar models give a radius of roughly **0.9 of the present value** 4.5 billion years ago.

Both effects made the Moon cover the Sun more easily. In the past:
- total eclipses were more frequent and lasted longer;
- annular eclipses were rarer, and early in the Earth's history impossible, because even the Moon at apogee looked larger than the Sun.

So the conditional "if the Moon appeared smaller and the Sun bigger" describes the **future**, not the past. If it *had* been true in the past, there would indeed have been no total eclipses then. But it was the other way round.


## Prompt 6

**Zvi:** When the Sun and the Moon rise at the same time, what does that tell us about the date according to the Hebrew calendar?

**Claude:**

That the Moon and the Sun are in the **same direction** in the sky. So it is **new moon**, the end or beginning of the Hebrew month: around the 29th, 30th or 1st.

**How the rising times work.**
- Relative to the Sun, the Moon moves eastward by about 12° per day ($`360^\circ`$ in 29.5 days). So it rises on average about **50 minutes later** each day.
- At new moon it rises with the Sun, at first quarter about six hours later (around noon), at full moon about twelve hours later (at sunset), and at last quarter around midnight.

**Practical remarks.**
- At new moon you **cannot see** the Moon rise: it is lost in the Sun's glare, and its lit side faces away from us. The first visible crescent appears one or two days later, low in the west after sunset. That was the traditional sign of the new month.
- "Same time" is approximate. Depending on the latitude and the Moon's position north or south of the ecliptic, the rising times at new moon can differ by an hour or more, and much more at high latitudes.
- Rising together does **not** mean a solar eclipse. That requires the new moon to fall near a node (see Q3), and the observer to be inside the narrow eclipse path.

![Straight line rising from 0 to 24 hours over the month with four phase points labelled.](fig/solar-solar-eclipses-p06-1.svg)

*Figure 4. Mean delay of moonrise after sunrise through the month. Sun and Moon rise together at new moon (29th–1st); the Moon sets as the Sun rises, and rises as the Sun sets, near full moon (14th–15th). Real times scatter around this line with latitude and season.*


## Prompt 7

**Zvi:** When the Sun rises and the Moon sets, what does that tell us about the date according to the Hebrew calendar?

**Claude:**

That the Moon is **opposite the Sun**. It is **full moon**: the **middle of the Hebrew month**, the 14th or 15th.

When the Sun rises in the east, a full moon sets in the west at about the same time. The Moon has been visible all night, rising at sunset, highest around midnight, and setting at dawn.

This is why the great pilgrimage festivals that begin on the 15th fall at full moon:
- **Passover**, 15 Nisan;
- **Sukkot**, 15 Tishrei;
- **Purim**, 14–15 Adar;
- the minor festivals Tu BiShvat and Tu B'Av.

On the night of the Seder the Moon is full and lights the night.

A small refinement: the exact moment of full moon can fall on the 13th–16th, for the same reasons as in Q1 (mean versus true Moon, calendar postponements). Rising and setting times also depend on latitude. So "the Moon sets as the Sun rises" means "within about a day of the 14th–15th".


## Prompt 8

**Zvi:** When the Sun sets and the Moon rises, what does that tell us about the date according to the Hebrew calendar?

**Claude:**

**Also full moon: again the 14th or 15th of the month.** It is the same configuration as in the previous question, seen at the other end of the night.
- At **sunset**, the full moon rises in the east (the evening).
- At **sunrise**, it sets in the west (the following morning).

**Telling the days around full moon apart.**
- A day or two **before** full moon (the 12th–13th), the Moon rises in the late afternoon, *before* sunset, and sets before sunrise.
- A day or two **after** full moon (the 16th–17th), it rises *after* sunset (about 50 minutes later each night) and sets after sunrise, so it is still visible in the morning sky.

Rising **with** the sunset and setting **with** the sunrise pins the date to the full moon.

Here is a summary of the whole month:

| Hebrew date (approx.) | phase | Moon rises | Moon sets |
|---|---|---|---|
| 29–1 | new | with the Sun | with the Sun |
| 7–8 | first quarter | about noon | about midnight |
| 14–15 | full | at sunset | at sunrise |
| 22–23 | last quarter | about midnight | about noon |


## Prompt 9

**Zvi:** Does the far side of the Moon have more craters?

**Claude:**

**Yes, it looks much more cratered, but mainly because it lacks the dark *maria*, not because more objects hit it.**

**The asymmetry.** The near side, which always faces the Earth, is about **31% maria**: the dark, smooth plains of basaltic lava that the eye sees as the "man in the Moon". The far side is only about **1–2% maria**.
- The maria are young, 3.1–3.9 billion years old. When the lava flooded the large impact basins, it **buried the older craters** inside them. Since then they have accumulated far fewer craters.
- The **highlands**, which cover almost all of the far side, are about 4.4 billion years old and are saturated with craters.

So the far side looks like one continuous, ancient, cratered highland, while the near side has large smooth patches.

**Why so few maria on the far side?**
- **Thicker crust.** The GRAIL gravity mission found that the crust is thicker on average on the far side (Wieczorek et al. 2013). Magma could not rise through it as easily.
- **Heat-producing elements** (potassium, rare-earth elements, phosphorus: "KREEP") are concentrated in a near-side region, the Procellarum KREEP Terrane. This kept the near-side mantle hotter and more volcanically active.
- Why the crust ended up asymmetric is still debated. Proposals include heating by the young, hot Earth during crystallisation, or a giant impact. The far side also hosts the largest basin, **South Pole–Aitken** (about 2,500 km across), which is surprisingly little filled with lava.

**Is the impact rate different?** Only slightly. The Earth does *not* meaningfully shield the near side. The Moon's motion around the Earth makes its **leading hemisphere** (centred at 90° W) receive somewhat more impacts than the trailing one, and gravitational focusing by the Earth causes small additional effects (Le Feuvre and Wieczorek 2011). These differences are small compared with the effect of the maria.

China's Chang'e 4 landed on the far side in 2019, and Chang'e 6 returned the first far-side samples in 2024. These make it possible to study the asymmetry directly.

![Bar chart: near side 31 percent maria, far side 1 to 2 percent.](fig/solar-solar-eclipses-p09-1.svg)

*Figure 5. The near side is about 31% maria, young basalt plains (3.1–3.9 billion years) that buried older craters; the far side is only 1–2% maria, so its 4.4-billion-year-old highlands look saturated with craters.*


## Prompt 10

**Zvi:** Can you see moonrise and moonset somewhere on the Earth at any given moment?

**Claude:**

**Yes, always.** At every moment there are places on the Earth where the Moon is rising and places where it is setting.

**Why.** At any instant the Moon is above the horizon for (almost exactly) a **hemisphere** of the Earth, the one facing the Moon. The boundary of this hemisphere is a circle on the Earth's surface. On this circle the Moon is exactly on the horizon.

The Earth rotates eastward, so places on the circle are either entering the Moon-facing hemisphere or leaving it:
- On the **western half** of the circle, places are rotating *into* the hemisphere. They see **moonrise**.
- On the **eastern half**, places are rotating *out*. They see **moonset**.
- At the two points where the circle reaches its northernmost and southernmost latitudes, the Moon only grazes the horizon.

This is exactly the same picture as the morning and evening terminator for the Sun: at every moment, sunrise is happening along one half-circle and sunset along the other.

**Small corrections.**
- The Moon is close, about 60 Earth radii away. So the region where it is above the horizon is slightly *less* than a hemisphere: a cap of angular radius about 89°.
- Atmospheric refraction lifts the Moon by about half a degree at the horizon, working in the opposite direction.

These shift the circle but do not remove it. Much of it runs over the oceans, of course, so "somewhere" may mean a ship.

![Circle split into a blue half facing the Moon and a grey half; rotation arrow; the dividing line is labelled moonrise at one end and moonset at the other.](fig/solar-solar-eclipses-p10-1.svg)

*Figure 6. Seen from above the North Pole, the half of the Earth facing the Moon has it above the horizon. The boundary (black line, really a circle on the globe) always exists: places carried into the lit half by the rotation see moonrise, places carried out see moonset, at every moment.*


## Prompt 11

**Zvi:** How long is a lunar day?

**Claude:**

**About 29.5 Earth days: from one sunrise to the next on the Moon.**

**Tidal locking.** The Moon rotates on its axis once per orbit, so it always shows the same face to the Earth.
- **Relative to the stars**, the Moon rotates once every **27.32 days**, the sidereal month.
- **Relative to the Sun**, which defines a solar day, a full cycle takes **29.53 days**, the synodic month. The reason is that the Earth–Moon system moves along its orbit around the Sun during the month, exactly like the difference between the Earth's sidereal day (23 h 56 min) and solar day (24 h).

So a place on the Moon has about **two weeks of daylight followed by two weeks of night**. The temperature swings from about +120 °C at noon to about −170 °C before dawn.

**Why it's locked.** The Earth raises tides in the solid body of the Moon. As long as the Moon rotated at a different rate from its orbital motion, the tidal bulge was dragged out of alignment, and the resulting torque slowed the rotation. This continued until the rotation became synchronous, very early in the Moon's history. The same process is slowing the Earth's rotation today, by about 2 milliseconds per century in day length, and pushing the Moon away (Q4). Eventually, in many billions of years, if the Sun did not intervene, the Earth would become tidally locked to the Moon too.

**Two side remarks.**
- **Libration.** Because the Moon's orbit is elliptical and tilted, and its rotation is uniform, we see slightly around the edges over a month. In total about **59%** of the surface can be seen from the Earth.
- **Another "lunar day".** On the Earth, the time between successive moonrises (or between two passages of the Moon across the meridian) is about **24 h 50 min**. Tide tables also call this the "lunar day".

From the Moon's near side, the Earth hangs nearly fixed in the sky, going through phases opposite to the Moon's: "full Earth" at new moon.

![Sun at lower left; the Earth at two positions along its orbit with the Moon beside it pointing the same direction both times, while the direction to the Sun has turned.](fig/solar-solar-eclipses-p11-1.svg)

*Figure 7. Sidereal versus synodic month (not to scale). The Moon must turn a little more than once to face the Sun the same way again, so a lunar "day" (sunrise to sunrise on the Moon) lasts 29.53 Earth days, just as the Earth's solar day exceeds its 23 h 56 min sidereal day.*


## Prompt 12

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** The geometry of the Sun–Earth–Moon system:
- the phases and their link to rising and setting times;
- the 5° tilt and the nodes;
- the near-equality of angular sizes and its slow change through tidal recession;
- tidal locking.

The calendar side is the arithmetic of the Hebrew calendar (molad, postponements). The computed table of eclipse dates is the part of $`\mathcal U`$ the learner can check directly.

**Discourse $`\mathcal D`$.** Two traditional claims were tested:
- that solar eclipses happen only on the 1st of the month; they mostly fall on the 28th–29th;
- that eclipses happen mid-month; this confuses solar and lunar eclipses.

Q5 contained a reversed premise (that the Moon looked *smaller* in the past). The answer had to correct it rather than reason from it. Popular discourse also often says the far side of the Moon is "dark". It is not: it receives as much sunlight as the near side.

**Learner $`\mathcal L`$.** The questions were arranged as **pairs of opposite claims**: Q1 versus Q2, Q4 versus Q5, Q7 versus Q8. This is an effective strategy. It forces the learner (and the AI) to give answers that distinguish cases rather than agree with whatever is asked. It also tests whether the respondent will accept a false premise just because it is phrased as a question.

**Dynamics.** The key synthesis is a single map: **phase ⇔ angle Sun–Earth–Moon ⇔ rising time ⇔ Hebrew date ⇔ eclipse type**. Once this map is in place, Q1–Q2 and Q6–Q8 are all the same question. The computed eclipse table turned the claim "near Rosh Chodesh" into data showing that the precise answer is "usually the 29th".

**What's missing.**
- A historical test: dated eclipses in ancient Babylonian or Jewish sources, and what they imply about the calendar of the time.
- The learner did not ask why the conjunction tends to fall *before* the 1st. That leads to the history of the transition from observation to calculation in the Hebrew calendar.
- Computing an eclipse prediction with the Saros would complete the circle from observation to prediction.
