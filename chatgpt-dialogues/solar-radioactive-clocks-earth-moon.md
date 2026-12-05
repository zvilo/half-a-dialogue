# Radioactive Clocks on the Earth and the Moon

*The Solar System — Radioactive Clocks on the Earth and the Moon*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I would like to talk about the fact that the material of the Earth and the material of the Moon look very similar.

**ChatGPT:**

Imagine removing the labels from a terrestrial basalt and a lunar basalt. A geochemist measuring oxygen isotopes might find it surprisingly difficult to assign them to different planetary bodies. Yet measuring the abundance of volatile elements could make the distinction much easier. Both observations matter for the Moon's origin.

The resemblance is particularly interesting because meteorites from different parent bodies often fall along distinguishable trends when we compare oxygen-17 and oxygen-18 with oxygen-16. Earth and Moon samples lie exceptionally close in that comparison. Titanium isotopes add another constraint. At very high precision, results depend on the rocks selected and the corrections applied, so I would avoid declaring all terrestrial and lunar material identical.

What would a collision have to accomplish? It must put enough silicate material into orbit, leave the Moon with a relatively small metallic core, and explain why several isotope systems resemble Earth's while some volatile elements differ. The combination is more informative than the similarity alone.

## Prompt 2

**Zvi:** I believe that there were several collisions. That is one thing. The second thing we need to notice is that, according to general relativity, time passed differently on the Earth and on the Moon: gravity at the surface of the Earth is much stronger, so time passes more slowly. This means that if we check radioactive isotopes, the elapsed time is not exactly the same.

**ChatGPT:**

Your two ideas meet at a particularly interesting point. Multiple collisions could change **when each rock's clock began**. Relativity changes **how much time that clock accumulates afterward**.

Rufu, Aharonson and Perets (2017) explored a sequence of impacts that produced moonlets which could later merge. Combining contributions from several sources can average some compositional differences. A successful history must also let the moonlets survive and merge while reproducing the angular momentum of the Earth–Moon system.

For the second idea, let $N$ be the number of surviving radioactive nuclei. With constant local decay rate $\lambda$,

$$
\frac{dN}{d\tau}=-\lambda N,\qquad N=N_0e^{-\lambda\tau}.
$$

Here $\tau$ is the proper time along the sample's path. Imagine splitting one homogeneous sample and giving each half a different journey. When reunited, the half that accumulated more time should have fewer surviving parents on average.

Your predicted direction is right for standard surface clocks today. The gravitational contribution depends on potential, however. A measurement of local acceleration alone cannot tell us the clock difference. We must also include motion. And for actual rocks we need to know when each mineral became closed to the parent and daughter elements.

## Prompt 3

**Zvi:** The main question is: has anyone seen a difference between the radioactive clocks of the Moon and the Earth?

**ChatGPT:**

I know of no convincing lunar–terrestrial rock comparison that isolates the relativistic difference in radioactive aging. Several experiments establish important parts of the argument, and it helps to keep their results separate.

- Bailey and colleagues (1977) measured the longer laboratory lifetime of rapidly circulating muons. Unstable particles can indeed record relativistic elapsed time.
- Chou and colleagues (2010) compared optical clocks at different heights. Bothwell and colleagues (2022) resolved a gravitational frequency gradient within a millimetre-scale atomic sample. These experiments test gravitational clock rates directly.
- Lunar and terrestrial zircon studies use radioactive systems to reconstruct geological histories. They establish dates for particular processes such as crystallization, differentiation or later disturbance.

The last comparison lacks the crucial common starting signal. If a lunar mineral closed a million years earlier than a terrestrial mineral, perfect measurements could correctly return different ages and still tell us very little about the few years contributed by relativity.

A decisive experiment would follow matched samples between specified departure and reunion events, with independent precision clocks traveling beside them. That design also exposes how difficult the decay measurement would be over a human lifetime.

## Prompt 4

**Zvi:** When you say that oxygen is stable, what do you mean?

**ChatGPT:**

A stable isotope has no observed spontaneous nuclear decay under ordinary conditions. The three naturally abundant oxygen isotopes have eight protons each. Oxygen-16 has eight neutrons, oxygen-17 has nine and oxygen-18 has ten. None gives us a useful radioactive countdown.

Stable does **not** mean the proportions stay fixed in every rock. Evaporation, condensation and chemical reactions can favor one isotope slightly over another. Imagine evaporating part of a water sample and collecting the vapor separately. The vapor and liquid can have different oxygen isotope ratios even though every oxygen nucleus survived.

This gives us two distinct uses for isotopes. A stable ratio can preserve evidence of where material came from and how it was processed. A radioactive parent can register elapsed time if we can reconstruct its initial inventory. In fact a stable isotope is often the denominator of a radioactive clock, which helps us compare samples of different masses.

## Prompt 5

**Zvi:** What about carbon-14?

**ChatGPT:**

Carbon-14 has a half-life of about 5,730 years. That makes it sensitive to a few thousand years of elapsed time, provided the sample still has carbon-14 to count. At 4.5 billion years the number of half-lives would be

$$
\frac{4.5\times10^9}{5730}\approx785{,}340.
$$

The expected surviving fraction of the original inventory is $2^{-785340}$. Even if we started with a mole of pure carbon-14, after only 80 half-lives we would already expect fewer than one original nucleus left. The Moon's age exceeds that interval by nearly four orders of magnitude.

Carbon-14 found in lunar material can still be scientifically interesting. Cosmic rays produce fresh radioactive nuclei in exposed rocks. Burial, shielding and exposure then affect the inventory. On Earth, atmospheric production and exchange with living organisms underpin familiar radiocarbon dating. These are different starting and replenishment mechanisms.

So a carbon-14 measurement could tell us about comparatively recent exposure or contamination. It has lost essentially all memory of the original Earth–Moon separation.

## Prompt 6

**Zvi:** And what is the answer in the case of the Moon versus the Earth?

**ChatGPT:**

For a pair of ideal clocks that remained at the respective surfaces, the lunar clock would accumulate more time at today's mean rate. Using a rounded difference of 56 microseconds per Earth day, the fractional excess is

$$
\epsilon=\frac{56\times10^{-6}}{86400}\approx6.48\times10^{-10}.
$$

If we deliberately hold that rate fixed for 4.5 billion years, the Moon gains about **2.92 years**. This is a scale estimate. The early lunar orbit was closer, Earth spun faster, and the samples spent time at different depths.

Now choose potassium-40, with half-life about 1.25 billion years. For identical initial parent-to-stable ratios and no chemical alteration,

$$
\frac{R_M}{R_E}=2^{-\Delta\tau/T_{1/2}}
\approx1-\frac{\ln2}{1.25\times10^9}(2.92)
\approx1-1.62\times10^{-9}.
$$

The sign is worth remembering. **More time on the Moon means less potassium-40 left.** A difference of about 1.6 parts per billion is what we would look for in this idealized comparison. It is a difference in accumulated abundance. The local half-life measured with a clock beside each rock remains the same.

## Prompt 7

**Zvi:** At this point, the conversation moved from choosing the right clock to looking for the experiment.

**ChatGPT:**

Before looking for an experiment, let's work out what a good isotope would look like. A fast decay magnifies a small time offset but leaves few survivors. A slow decay leaves a large sample with almost no change.

Suppose we start each sample with the same known number of parent nuclei and the uncertainty in a survivor count is proportional to its square root. After time $T$ the expected difference in survivors is approximately $N_0 e^{-\lambda T}\lambda\Delta\tau$. Dividing by the noise of the two counts gives, up to a constant,

$$
\mathrm{signal/noise}\ \propto\ \lambda\Delta\tau\,e^{-\lambda T/2}.
$$

The logarithmic derivative with respect to $\lambda$ is $1/\lambda-T/2$. Setting it to zero yields $T_{1/2}=T\ln2/2$, about 1.56 billion years for our example.

![Relative statistical sensitivity peaks near a 1.56 billion year half-life. Potassium-40 falls close to that peak.](figures/isotope-sensitivity.svg)

*This curve holds the initial number of parents fixed and models noisy survivor counts. Counting decays over a short observation window would give a different optimization problem.*

That makes potassium-40 a sensible candidate under these assumptions. The next question is whether the experiment actually measured that isotope relative to a suitable reference.

## Prompt 8

**Zvi:** Two remarks. First, what about molecules, and the half-life of molecules? Second, can you look for potassium? Did someone do the experiment?

**ChatGPT:**

A molecule can have a half-life against a specified process. If each molecule has a constant probability per unit time $k$ of breaking apart, its survival law is $e^{-kt}$ and its half-life is $\ln2/k$. But $k$ may change dramatically with temperature, illumination or chemical surroundings. A lunar surface molecule exposed to ultraviolet light and its terrestrial counterpart in water are very different clocks.

The distinction matters even within nuclear physics. Potassium-40 decays mainly to calcium-40 by beta decay and also to argon-40 predominantly by electron capture. The capture branch depends on electron density at the nucleus. One should characterize electronic environments before attributing tiny differences to gravity. In rock dating, loss of argon during heating can be a much larger problem.

**Potassium has been compared.** Wang and Jacobsen (2016) reported enrichment of heavy potassium in lunar material relative to terrestrial material. Their key measurement was the stable ratio $^{41}\mathrm K/{}^{39}\mathrm K$. They used it to investigate volatile loss during lunar formation. That measurement is particularly valuable for your proposal because it reveals a chemical effect that our ideal clock calculation omitted.

Potassium–argon and argon–argon dating address radioactive history, but dating unrelated rocks is still different from comparing two synchronized samples. I cannot identify a published potassium experiment that isolates the predicted Earth–Moon relativistic offset.

## Prompt 9

**Zvi:** Can you try to compute the time dilation from the data measured on the lunar samples and compare it to the data measured on the Earth?

**ChatGPT:**

We can calculate what the published potassium difference would imply under a deliberately wrong assumption. That gives us a numerical test of how badly chemical fractionation could mislead us.

Take a representative lunar excess of about $0.4$ per thousand in $^{41}\mathrm K/{}^{39}\mathrm K$, close to the contrast reported by Wang and Jacobsen. Neither isotope in that ratio supplies a decay time. Suppose, only for a sensitivity check, that the logarithmic fractionation varies linearly with mass number. The mass-40 displacement is then half the mass-41 displacement,

$$
\ln\frac{(^{40}\mathrm K/{}^{39}\mathrm K)_M}
{(^{40}\mathrm K/{}^{39}\mathrm K)_E}
\bigg|_{\rm chemical}
\approx\tfrac12\ln(1.0004)\approx0.000200.
$$

If we misread that inferred chemical contribution as pure radioactive decay, the apparent time difference would be

$$
\Delta\tau_{\rm apparent}
=-\frac{1.25\times10^9}{\ln2}\,\frac{\ln(1.0004)}{2}
\approx-361{,}000\ \mathrm{years}.
$$

The predicted physical difference was **positive 2.92 years**. The spurious result has the opposite sign and about 124,000 times the magnitude. It is not a measured age difference. We used a stable-isotope measurement and an explicit interpolation to expose a confounder.

In general $\ln(R_M/R_E)=\ln(R_{0,M}/R_{0,E})-\lambda\Delta\tau$ for closed samples. Unless the initial ratio difference is constrained independently, the equation has two unknowns. Better precision on its left side alone cannot solve it.

## Prompt 10

**Zvi:** What about the influence of the Sun?

**ChatGPT:**

Your question raises a subtlety. The Sun's gravitational potential at Earth is much larger in magnitude than Earth's own surface potential. Why did we leave it out?

Most of the solar contribution is common to Earth and Moon. Even the first spatial gradient needs care. In a reference frame falling with the Earth–Moon system, the nearly uniform acceleration toward the Sun is removed. The leading external gravitational variation in this local description is tidal. Its characteristic fractional size across separation $d$ at solar distance $R$ is

$$
\frac{GM_\odot d^2}{R^3c^2}
\approx6.5\times10^{-14}
$$

for $d=3.844\times10^8$ m and $R=1.496\times10^{11}$ m. That scale corresponds to roughly 5.6 nanoseconds per day, with geometry-dependent factors.

In a Sun-centered calculation you will see larger periodic terms. The Moon's motion adds to or subtracts from Earth's orbital velocity, producing a cross term in $v^2$. Comparing simultaneous events in the two frames also requires a time-coordinate transformation. Keeping the solar potential difference while discarding those terms would mix conventions.

For comparing clocks by signals we would additionally model light travel time and Doppler shifts. The small tidal estimate describes a local gravitational scale, not the entire raw signal observed by a receiver.

## Prompt 11

**Zvi:** Yes, let's do that. I suspect that time dilation on the Moon is in fact larger than on the Earth, because of the rotation and because the Moon is closer to the Sun.

**ChatGPT:**

Let's put the two effects you suspect into the calculation. At new moon the Moon is generally closer to the Sun than Earth is. At full moon it is farther away. The difference changes sign. The Moon's spin is also slow compared with its motion around the Earth–Moon barycenter.

Use a freely falling, nonrotating local frame centered on that barycenter and a circular-orbit approximation. For negative Newtonian potential $\Phi$ the leading rate is

$$
\frac{d\tau}{dt}\simeq1+\frac{\Phi}{c^2}-\frac{v^2}{2c^2}.
$$

Subtract Earth's rate from the Moon's. Here are approximate contributions in microseconds per day, using spherical bodies, mean radii, equatorial spin speeds and averaging away velocity cross terms.

| Contribution to Moon minus Earth | Microseconds per day |
|---|---:|
| Removing Earth's deep surface potential | +60.15 |
| Adding the Moon's own surface potential | −2.71 |
| Difference in the companion's potential at each center | −0.98 |
| Barycentric orbital speeds of about 1,012 and 12 m/s | −0.49 |
| Equatorial spin speeds of about 4.6 and 465 m/s | +0.10 |
| **Total from unrounded terms** | **+56.06** |

For example, the orbital row is $-86400(1012^2-12^2)/(2c^2)$ seconds per day. The faster lunar orbital motion does slow the lunar clock. The faster terrestrial spin slows the Earth clock. Both effects are much smaller than the difference in surface potentials.

A precision calculation would use specified reference surfaces, nonspherical gravity, lunar orbital eccentricity and the actual sites. The simplified budget already shows which contribution decides the sign.

## Prompt 12

**Zvi:** Yes, let's do that. I would really like to know where the time dilation is larger.

**ChatGPT:**

**The Earth surface clock runs more slowly. The Moon surface clock gains about 56 microseconds per day on average.** That is the sense in which the net slowing is greater here on Earth. Neither observer notices anything abnormal about a nearby clock.

Imagine setting two clocks to the same reading under an agreed synchronization convention, keeping them at their respective reference surfaces and comparing their readings through a corrected time-transfer link. After 30 Earth days the expected lunar lead is about 1.68 milliseconds. After a Julian year it is about 20.5 milliseconds. Those are the scales relevant to lunar navigation and to the relativistic framework discussed by Ashby and Patla (2024).

For your original rocks the comparison runs in the opposite direction if we count surviving nuclei. The clock with the larger elapsed time leaves fewer parents. That is why I would put two columns side by side in the experimental record, one for elapsed time and one for surviving fraction.

The clock-rate question has a definite answer under the stated conditions. The history of a particular lunar mineral requires integrating its own journey from closure onward. Bringing it to Earth changes its subsequent rate. It does not erase the time it already accumulated.

[Dialogue index](README.md)
