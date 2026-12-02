# The Speed of Sound on Venus

*The Solar System — The Speed of Sound on Venus*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** How did the transits of Venus in 1761 and 1769 help to measure the distance between the Earth and the Sun?

**Claude:**

**The problem.** Kepler's third law gave the *relative* sizes of all planetary orbits very accurately: Venus is at 0.723 of the Earth's distance from the Sun, Mars at 1.524, and so on. But the absolute scale, the astronomical unit (AU) in kilometres, was unknown. Measuring **any one** distance in the Solar System would fix all of them.

**Halley's idea (1716).** When Venus crosses the face of the Sun, observers at different places on the Earth see it projected onto slightly different parts of the solar disk. This is **parallax**.
- At transit, Venus is about 0.28 AU from the Earth and the Sun is 1 AU away.
- Two observers separated by a baseline $`b`$ (perpendicular to the line of sight) see Venus shifted relative to the Sun's disk by an angle
  ```math
  \Delta\theta=b\left(\frac{1}{0.277\,\text{AU}}-\frac{1}{1\,\text{AU}}\right)\approx2.6\,\frac{b}{\text{AU}}.
  ```
- The shift is tiny, tens of arcseconds, and hard to measure directly. Halley's trick was to **time** the transit. Observers at different latitudes see Venus cross the disk along different chords, and the chord lengths differ, so the **durations** of the transit differ, by minutes. Timing to a few seconds converts into a measurement of $`\Delta\theta`$. With $`b`$ known from geography, that gives the AU.

**The expeditions.** Transits come in pairs eight years apart, separated by more than a century. In 1761 and 1769 the first great international scientific collaboration sent observers around the world:
- **James Cook** to Tahiti (1769);
- **Mason and Dixon** to the Cape of Good Hope (1761), before they surveyed their famous line;
- Chappe d'Auteroche to Siberia (1761) and Baja California (1769), where he died of illness after observing;
- **Guillaume Le Gentil**, who missed both transits, one because he was at sea and one because of clouds, and returned to France after eleven years to find himself declared dead.

**The result.** The analysis was hampered by the **"black drop effect"**: at contact Venus seems to stay attached to the Sun's edge by a dark ligament, which blurred the timings by tens of seconds. Even so, the combined data gave a solar parallax of about **8.5″–8.9″**, which corresponds to an AU of **about 148–155 million km**. Encke's analysis (1824) gave 8.58″ (153 million km). The modern value is 8.794″, or **149.6 million km**. That is an accuracy of a few percent, and the first real knowledge of the scale of the Solar System.

![Earth at left with two observers whose sight lines cross at Venus and land on two parallel chords across the Sun.](fig/solar-speed-sound-venus-p01-1.svg)

*Figure 1. Halley's method (not to scale). Two observers separated by a baseline b see Venus projected on chords of the solar disc about 2.6 b/AU apart in angle. Timing the transits precisely from widely separated stations in 1761 and 1769 gave the Earth–Sun distance.*


## Prompt 2

**Zvi:** What determines the speed of sound in a gas? Can you derive the formula $`c=\sqrt{\gamma R T/M}`$ for an ideal gas?

**Claude:**

The speed of sound in a gas depends on **how stiff the gas is** (how much its pressure rises when compressed) relative to **how heavy it is** (its density):
```math
c^2=\left(\frac{\partial P}{\partial\rho}\right)_s.
```
The subscript $`s`$ means at constant entropy, which I'll explain below.

**Derivation.**
1. **The equations of a fluid**, for small disturbances $`p'`$, $`\rho'`$ and velocity $`u`$ about a gas at rest (pressure $`P_0`$, density $`\rho_0`$), in one dimension:
   - mass conservation: $`\dfrac{\partial\rho'}{\partial t}+\rho_0\dfrac{\partial u}{\partial x}=0`$;
   - Newton's law (the Euler equation): $`\rho_0\dfrac{\partial u}{\partial t}=-\dfrac{\partial p'}{\partial x}`$.
2. **The equation of state** of the disturbance: $`p'=c^2\rho'`$, with $`c^2=(\partial P/\partial\rho)_s`$.
3. **Eliminating $`u`$** (differentiate the first equation in $`t`$ and the second in $`x`$):
   ```math
   \frac{\partial^2\rho'}{\partial t^2}=c^2\frac{\partial^2\rho'}{\partial x^2}.
   ```
   This is the wave equation, with wave speed $`c`$.
4. **Why adiabatic?** Sound oscillations are fast, and a gas conducts heat poorly. In half a wavelength there is no time for heat to flow between compressed (warm) and expanded (cool) regions. So the compressions are **adiabatic**: $`P\propto\rho^\gamma`$, with $`\gamma=C_p/C_v`$. Hence
   ```math
   c^2=\gamma\frac{P}{\rho}.
   ```
5. **The ideal gas law** $`P=\rho RT/M`$, where $`M`$ is the molar mass, gives
   ```math
   \boxed{c=\sqrt{\frac{\gamma RT}{M}}.}
   ```

**A historical note.** Newton (1687) assumed isothermal compression ($`P\propto\rho`$), found $`c=\sqrt{P/\rho}`$, and got a value about 15% too low for air. He explained the discrepancy away with dubious arguments. Laplace (1816) recognised the compressions are adiabatic, which adds the factor $`\sqrt\gamma=\sqrt{1.4}\approx1.18`$.

**Check for air** at 20 °C: $`\sqrt{1.4\times8.314\times293/0.029}\approx343`$ m/s. ✓


## Prompt 3

**Zvi:** What is the adiabatic index $`\gamma`$, and why is it different for monatomic gases, diatomic gases, and triatomic gases such as carbon dioxide?

**Claude:**

$`\gamma=C_p/C_v`$ is the ratio of the heat capacity at constant pressure to that at constant volume. Heating a gas at constant pressure takes more energy, because the gas also does work as it expands. For an ideal gas $`C_p-C_v=R`$ per mole.

**Equipartition.** Each active **quadratic degree of freedom** (a "way of storing energy") holds $`\frac12RT`$ per mole. With $`f`$ active degrees of freedom, $`C_v=\frac f2R`$ and
```math
\gamma=1+\frac2f.
```

| gas | active degrees of freedom | $`f`$ | $`\gamma`$ |
|---|---|---|---|
| monatomic (He, Ar) | 3 translation | 3 | 5/3 ≈ 1.67 |
| diatomic (N₂, O₂), room temperature | 3 translation + 2 rotation | 5 | 7/5 = 1.40 |
| nonlinear triatomic (H₂O), rotation only | 3 + 3 | 6 | 4/3 ≈ 1.33 |
| CO₂ (linear), rotation only | 3 + 2 | 5 | 1.40 (never reached) |
| CO₂, all vibrations excited | 3 + 2 + 2×4 | 13 | 15/13 ≈ 1.15 |

**Why "active" matters: quantum mechanics.** A vibration stores energy only if $`kT`$ is comparable to its quantum $`h\nu`$. Below that, it is "frozen".
- **N₂ and O₂** vibrate at about 2,300 and 1,600 cm⁻¹ (characteristic temperatures above 2,000 K). They are frozen at room temperature, so $`\gamma=1.40`$.
- **CO₂** has four vibrational modes: a symmetric stretch (about 1,340 cm⁻¹), an asymmetric stretch (2,349 cm⁻¹), and a **doubly degenerate bending mode at only 667 cm⁻¹**, with a characteristic temperature of about 960 K. The bending mode is already partly excited at room temperature, so CO₂ has $`\gamma\approx1.29`$ at 300 K instead of 1.40. As the temperature rises, more vibrations wake up, $`C_v`$ grows, and **$`\gamma`$ falls toward 1.15**.

(The same 667 cm⁻¹ bending mode is the one that absorbs the Earth's infrared radiation near 15 µm. It is the heart of CO₂'s greenhouse effect, which will come up again at the end.)

![Points on a falling curve of gamma versus degrees of freedom, with an extra point for real CO2.](fig/solar-speed-sound-venus-p03-1.svg)

*Figure 2. The adiabatic index from equipartition, γ = 1 + 2/f. Monatomic gases have only translation; diatomic gases add two rotations; vibrations switch on gradually with temperature, which is why real CO₂ sits between the textbook values.*


## Prompt 4

**Zvi:** Using the hints, estimate the speed of sound at the surface of Venus.

**Claude:**

**Using the hints:** pure CO₂ ($`M=44.0`$ g/mol), $`T=460\,^\circ`$C $`=733`$ K. The pressure (90 atm) does not enter the ideal-gas formula; see the next question.

**The key choice is $`\gamma`$ at 733 K.** Using the measured heat capacity of CO₂ (the NIST tables), $`C_p(733\text{ K})\approx50.2`$ J/(mol·K), so
```math
\gamma=\frac{C_p}{C_p-R}=\frac{50.2}{41.9}\approx1.20.
```
Then
```math
c=\sqrt{\frac{1.20\times8.314\times733}{0.0440}}\approx\mathbf{407\ m/s}.
```

For the real Venusian atmosphere (96.5% CO₂, 3.5% N₂, 737 K) the same calculation gives **412 m/s**.

**Comparisons:**
- in air on the Earth at 20 °C: 343 m/s;
- in CO₂ at room temperature: about 270 m/s;
- so on Venus sound travels about **20% faster** than in air on the Earth, and about 50% faster than in cold CO₂, because of the high temperature.

If you used a "textbook" $`\gamma`$ instead:

| $`\gamma`$ | $`c`$ (733 K) |
|---|---|
| 1.40 (diatomic) | 440 m/s |
| 1.33 (triatomic, no vibrations) | 430 m/s |
| 1.30 (CO₂ at room temperature) | 424 m/s |
| **1.20 (CO₂ at 733 K)** | **407 m/s** |

The detailed calculation by Petculescu and Lueptow (2007), including real-gas effects, gives about 410 m/s at the surface. So **about 410 m/s** is the answer.

![Four horizontal bars: 270, 343, 407 and 412 metres per second.](fig/solar-speed-sound-venus-p04-1.svg)

*Figure 3. Speeds of sound from c = √(γRT/M), as computed in the dialogue. The heavy CO₂ molecules slow sound down, but the 737 K temperature more than makes up for it; the 92-bar pressure does not enter for an ideal gas.*


## Prompt 5

**Zvi:** The pressure does not appear in the formula for an ideal gas. Why? Does the high pressure on Venus change the answer?

**Claude:**

**Why pressure drops out.** For an ideal gas, $`c^2=\gamma P/\rho`$. At a fixed temperature, doubling the pressure doubles the density too, because $`P=\rho RT/M`$. The ratio $`P/\rho=RT/M`$ depends only on the temperature and the molecular mass. The gas becomes stiffer and heavier in exactly the same proportion.

The same is true on the Earth: sound travels at the same speed at the top of a mountain as at sea level, *at the same temperature*. It is slower at altitude only because the air there is colder.

**Does Venus' 92 bar change the answer?** Only through effects that the ideal gas law ignores:
1. **Non-ideal behaviour.** At high density the finite size of the molecules and their attractions matter. At Venus' surface conditions this changes the speed of sound by about a percent (see the next question).
2. **The density itself** is huge: about **65 kg/m³**, about 54 times that of air at sea level. That doesn't change $`c`$, but it changes everything else about sound:
   - the **acoustic impedance** $`\rho c`$ is about 27,000 rayl, versus 413 for air, so a given pressure amplitude carries much less particle motion, and sound couples very differently into objects;
   - sound is attenuated less per wavelength than in thin gases, so it carries farther.

So the speed is almost unchanged by the pressure, but the "feel" of sound would be very different.


## Prompt 6

**Zvi:** Is the ideal gas law valid at the surface of Venus? In what state is carbon dioxide at this temperature and pressure?

**Claude:**

**What state is the CO₂ in?** It is a **supercritical fluid.** The critical point of CO₂ is at $`T_c=304`$ K (31 °C) and $`P_c=73.8`$ bar. Venus' surface, at 737 K and 92 bar, is above both. In this state there is no distinction between liquid and gas: no boiling, no surface tension, no liquid–gas interface.

**But "supercritical" does not mean "liquid-like" here.** What matters is how far above the critical point we are:
- $`T/T_c\approx2.4`$ (far above);
- $`P/P_c\approx1.25`$ (just above).

At more than twice the critical temperature, the molecules move so fast that their attractions matter little, and the fluid behaves **almost like an ideal gas**.
- The compressibility factor $`Z=PV/(nRT)`$ is close to 1. My estimate from the second virial coefficient is $`Z\approx0.99`$.
- The density is about 65 kg/m³. That is gas-like, compared with about 470 kg/m³ for CO₂ at its critical point and about 1,000 kg/m³ for liquid CO₂.

**Is the ideal gas law valid?** Yes, to about 1%, which is good enough for the speed of sound. The real-gas correction to $`c`$ is about a percent, much smaller than the effect of choosing the right $`\gamma`$ (the next question).

**An interesting twist.** Near-critical behaviour may matter in the lowest few kilometres of Venus' atmosphere. Lebonnois and Schubert (2017) suggested that CO₂ and N₂ might partly separate by density there, which would make the near-surface atmosphere unusual. This is speculative, and it is one of the questions a future descent probe could settle.


## Prompt 7

**Zvi:** How does the adiabatic index of carbon dioxide change with temperature, and how does this affect the estimate?

**Claude:**

**$`\gamma`$ of CO₂ falls steadily with temperature**, as vibrational modes, starting with the bending mode at 667 cm⁻¹, become excited. Using the NIST heat capacities:

| $`T`$ (K) | $`\gamma`$ (CO₂) | $`c`$ (m/s) |
|---|---|---|
| 300 | 1.288 | 270 |
| 400 | 1.252 | 308 |
| 500 | 1.229 | 341 |
| 600 | 1.213 | 371 |
| **733** | **1.198** | **407** |
| 800 | 1.193 | 425 |
| 1000 | 1.181 | 472 |

The code:
```python
import numpy as np
R = 8.314462
def cp_co2(T):                       # J/(mol K), NIST Shomate fit, 298-1200 K
    t = T / 1000
    return 24.99735 + 55.18696*t - 33.69137*t**2 + 7.948387*t**3 - 0.136638/t**2
for T in (300, 400, 500, 600, 733, 800, 1000):
    g = cp_co2(T) / (cp_co2(T) - R)
    print(T, round(g, 3), round(np.sqrt(g*R*T/44.0095e-3)))
```

**How it affects the estimate.**
- Using the room-temperature value $`\gamma=1.29`$–$`1.30`$ at 733 K **overestimates** $`c`$ by about 4% (424 instead of 407 m/s).
- Using the textbook diatomic value 1.40 overestimates it by 8%.
- The temperature dependence of $`\gamma`$ partly offsets the $`\sqrt T`$ increase. From 300 K to 733 K, $`\sqrt T`$ alone would raise $`c`$ by 56%. The falling $`\gamma`$ reduces that to 51%.

**The error budget,** in order of importance:
1. the choice of $`\gamma`$ (up to 8%);
2. temperature (±10 K gives ±0.7%);
3. composition (the 3.5% N₂ adds about 1%);
4. non-ideality (about 1%).

The pressure, as expected, plays almost no role.

![Left: falling curve of gamma versus temperature. Right: rising curve of sound speed with a dashed curve slightly above it.](fig/solar-speed-sound-venus-p07-1.svg)

*Figure 4. Output of the dialogue's sound.py with NIST heat capacities. Left: γ of CO₂ drops from 1.29 at room temperature to 1.20 at Venus' surface temperature. Right: the speed of sound with the real γ (orange) versus a γ frozen at its room-temperature value (dashed): about 4% lower at 733 K.*


## Prompt 8

**Zvi:** How would a human voice sound on Venus?

**Claude:**

Of course, no one could actually speak on Venus: at 737 K and 92 bar, a human body wouldn't survive a second. But as a thought experiment, sitting in a sealed suit and listening through a microphone, it's a lovely physics question.

Two different things determine how a voice sounds.
1. **Pitch** is the vibration frequency of the vocal folds.
2. **Timbre**, the vowel quality that tells us "a" from "o" and child from adult, is the **resonances (formants) of the vocal tract**, a tube about 17 cm long.

**Effects on Venus:**
- **Formants rise by about 20%.** The resonant frequencies of a tube scale as $`c/L`$. With $`c\approx410`$ m/s instead of 343, all formants move up by a factor of about 1.2. This is the same physics as the "helium voice", but much milder. In helium, $`c\approx1000`$ m/s and the formants shift by a factor of about 3.
- **Pitch would probably drop.** The dense gas (65 kg/m³) loads the vocal folds and slows their vibration. Leighton and Petculescu (2009) estimated that voices on Venus would sound **deeper** in pitch.
- **The combination is odd.** A deep fundamental with raised formants would make the speaker sound "smaller" in body size but with a lower voice. Listeners judge body size partly from formant spacing.
- **Loudness and coupling.** The impedance of the Venusian atmosphere is about 65 times that of air. A human ear (or microphone) designed for air would couple very differently, and a loudspeaker would drive the dense gas much more efficiently.

There is a practical side to this. The Soviet Venera 13 and 14 landers (1982) carried microphones to record wind and landing noise. Future landers might use acoustics to measure winds and the properties of the atmosphere.


## Prompt 9

**Zvi:** Why is the surface of Venus hotter than that of Mercury, even though Venus is farther from the Sun?

**Claude:**

Mercury is closer to the Sun, but **Venus has a thick CO₂ atmosphere and Mercury has none**.

**The numbers.**
- **Mercury:** the dayside reaches about 700 K (430 °C) and the nightside drops to about 100 K (−170 °C). With no atmosphere, heat is not stored or transported.
- **Venus:** about **737 K (464 °C) everywhere**, day and night, pole and equator. It is hotter than the hottest point on Mercury.

**Venus absorbs *less* sunlight than the Earth does.** Its sulfuric-acid clouds reflect about 76% of the incoming sunlight (albedo 0.76, against 0.30 for the Earth). The equilibrium temperature of a planet without a greenhouse effect is
```math
T_e=\left[\frac{(1-A)S}{4\sigma}\right]^{1/4}.
```
For Venus, $`S=2{,}600`$ W/m² and $`A=0.76`$, which gives $`T_e\approx\mathbf{230\ K}`$, colder than the Earth's 255 K!

**The greenhouse effect makes the difference: about 500 K.**
- The atmosphere is 92 bar of CO₂, roughly **150,000–200,000 times** the CO₂ in the Earth's atmosphere, plus sulfuric-acid clouds and some water vapour and SO₂.
- It is almost completely opaque in the infrared. The surface cannot radiate directly to space. Energy has to diffuse upward through many optical depths, and the temperature must rise downward to drive this flux.
- In a simple grey radiative model, $`T_s^4\approx T_e^4\left(1+\frac34\tau\right)`$. Getting $`T_s=737`$ K from $`T_e=230`$ K requires an infrared optical depth of $`\tau\sim100`$. In reality, convection and the details of the spectrum matter, but the picture is right.

So Venus shows that **the atmosphere, not the distance from the Sun, controls the surface temperature**, once the atmosphere is thick enough.

![Grouped bars for Venus and Earth, Te and Ts, and a range bar for Mercury.](fig/solar-speed-sound-venus-p09-1.svg)

*Figure 5. Equilibrium versus surface temperatures. Venus reflects 76% of sunlight, so without a greenhouse it would be colder than the Earth (230 K vs 255 K); its 92-bar CO₂ atmosphere adds about 500 K. Airless Mercury swings between 100 K and 700 K.*


## Prompt 10

**Zvi:** What does the greenhouse effect on Venus teach us about global warming on the Earth?

**Claude:**

Venus teaches three lessons about the Earth's climate, and offers one reassurance. It is also important not to overstate the comparison.

**1. The physics of the greenhouse effect is confirmed on other worlds.** The same radiative-transfer calculations that predict the Earth's warming reproduce the surface temperatures of Venus (737 K), Mars (thin CO₂, a few degrees of warming) and Titan. This is strong independent support for the basic physics: CO₂ absorbs infrared, mainly through its 15-µm bending mode, the same 667 cm⁻¹ vibration we met in the speed-of-sound calculation.

**2. Climates can change dramatically.** Venus probably once had much more water. Its atmosphere's deuterium/hydrogen ratio is about 150 times the Earth's. Lighter hydrogen escapes to space faster, leaving deuterium behind, which suggests that an ocean's worth of water was lost (Donahue et al. 1982). One scenario is a **runaway greenhouse**: as the young Sun brightened, the oceans evaporated, water vapour (itself a greenhouse gas) amplified the warming, and the water was lost to space. Whether Venus ever had liquid oceans at its surface is debated.

**3. Feedbacks matter.** On Venus, water vapour and clouds amplified the greenhouse effect. On the Earth, too, most of the warming from CO₂ comes from feedbacks (water vapour, ice albedo, clouds). That is why the IPCC's best estimate of climate sensitivity is about **3 °C** per doubling of CO₂, with a likely range of 2.5–4 °C (IPCC 2021), several times the roughly 1.2 °C a doubling would cause without feedbacks.

**The reassurance, and the caution.**
- **The Earth is not on its way to becoming Venus.** Climate models indicate that a true runaway greenhouse on the Earth would require far more forcing than burning all fossil fuels could produce. It is expected about a billion years from now, as the Sun brightens (Kasting 1988; Goldblatt et al. 2013).
- **But a "Venus" is not needed for serious consequences.** Global mean temperatures have already risen substantially. The WMO reports that 2025 was about 1.44 °C above the 1850–1900 average, and that 2015–2025 were the eleven warmest years on record. Warming of a few degrees, far short of a runaway, has large effects on sea level, heat extremes, agriculture and ecosystems.

So Venus is best seen not as a forecast but as a **laboratory**. It shows that greenhouse physics is real and powerful, that climate feedbacks can be strong, and that planetary climates have more than one possible state.

![Three rising logarithmic curves of warming versus CO2, with a shaded band around the best estimate.](fig/solar-speed-sound-venus-p10-1.svg)

*Figure 6. Equilibrium warming against CO₂ concentration, using the logarithmic dependence and the sensitivities quoted in the dialogue: about 1.2 °C per doubling from CO₂ alone, and about 3 °C (likely 2.5–4 °C) once water-vapour, ice and cloud feedbacks are included. The same radiative physics explains Venus.*


## Prompt 11

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** Several layers of physics:
- celestial mechanics and parallax (the transits);
- fluid dynamics and thermodynamics (the wave equation, adiabatic compression);
- quantum mechanics (frozen vibrational modes setting $`\gamma`$);
- critical phenomena (supercritical CO₂);
- radiative transfer (the greenhouse effect).

The result is robust: about 410 m/s, with a clear error budget.

**Discourse $`\mathcal D`$.** Two pieces of discourse shaped the dialogue:
- the historical narrative of the transits, the 18th-century "big science";
- the public debate on global warming, where Venus is often invoked rhetorically ("the Earth will become Venus").

The answers separated what Venus does teach (the greenhouse physics is real, climates have multiple states) from what it doesn't (the Earth is not headed for a runaway).

**Learner $`\mathcal L`$.** The questions were well sequenced:
- derive the formula (Q2);
- understand its parameter (Q3);
- apply it (Q4);
- question its assumptions (Q5–Q7: pressure, ideality, temperature dependence of $`\gamma`$).

That is exactly the cycle of a careful estimate. The question "why doesn't pressure appear?" is the kind of question that reveals understanding.

**Dynamics.** The central insight came from Q7. **The choice of $`\gamma`$ matters more than the exotic conditions.** The naive guess was that 90 atmospheres and a supercritical fluid would make the problem hard. Actually the dominant correction is quantum: the excitation of CO₂'s bending vibration. That same vibration, at 667 cm⁻¹, is what makes CO₂ a greenhouse gas. So Q3 and Q10 are connected by a single molecular fact, which closes the circle from the title's two themes: the speed of sound and global warming.

**What's missing.**
- A measurement: no direct measurement of the speed of sound at Venus' surface exists yet.
- The learner could have computed the transit parallax from real 1769 timings.
- A discussion of how sound speed varies with altitude, where Venus' atmosphere has a "sound channel" structure.
