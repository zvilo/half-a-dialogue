# The Creation of Black Holes

*Dark Matter and Dark Energy — The Creation of Black Holes*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What did John Michell compute in 1783? How did he use Newtonian mechanics to predict “dark stars”?

**ChatGPT:**

John Michell asked an astronomer’s question. Could a star escape detection by its own light and still betray its presence through the motion of a companion? His argument was presented to the Royal Society in 1783 and appeared in print in 1784. That accounts for the two dates you may encounter.

In the corpuscular picture of light, imagine a tiny particle launched from a spherical star of radius $R$ and mass $M$ at speed $c$. Newtonian conservation of energy per unit mass gives

$$
\frac{v_\infty^2}{2}=\frac{c^2}{2}-\frac{GM}{R}.
$$

At $R=2GM/c^2$ the particle just escapes with zero limiting speed. At smaller radii the right side is negative, so it cannot reach infinity. It turns back.

Michell’s striking estimate concerned a star with **the Sun’s mean density**. At fixed density $M$ grows as $R^3$, so escape speed grows as $R$. The Sun’s surface escape speed is about 618 km/s. Divide 299,792 by 618 and you get about 485. A star roughly 500 times the Sun’s diameter at the same density would pass his threshold. It would also have about $500^3=125$ million solar masses. Holding mass fixed instead would require squeezing one solar mass inside a radius of about 2.95 km.

The same length $2GM/c^2$ reappears in relativity, but the mechanism changes. A local observer always measures light moving at $c$ in vacuum. A relativistic horizon concerns which events light can reach. Michell’s observational insight survives the change of theory. An invisible companion can still be weighed by its gravitational influence.

## Prompt 2

**Zvi:** What did Oppenheimer and Snyder show in 1939 about the gravitational collapse of a massive star?

**ChatGPT:**

Michell specified a compact object and asked what could escape. Oppenheimer and Snyder asked whether an initially much larger body could **evolve through that critical radius** under Einstein’s equations.

In [*On Continued Gravitational Contraction* (1939)](https://doi.org/10.1103/PhysRev.56.455) they considered a homogeneous sphere of pressureless matter, with no rotation, matched to a Schwarzschild vacuum exterior. Each shell falls with the matter. In a clock carried by the surface, the surface passes $r_s=2GM/c^2$ after finite elapsed time and reaches zero radius later in the classical model.

Why, then, do we hear that collapse takes forever? Have the falling surface transmit successive outward flashes. As the surface approaches the horizon, a distant receiver gets increasingly delayed and redshifted light. No flash sent from inside reaches that receiver. The divergence of exterior Schwarzschild coordinate time does not imply that the falling clock stops.

A compact way to see the causal change uses advanced time $v$ in ingoing Eddington–Finkelstein coordinates. For the outgoing family of radial light rays in the Schwarzschild vacuum,

$$
\frac{dr}{dv}=\frac c2\left(1-\frac{r_s}{r}\right).
$$

The derivative is positive outside, zero on the horizon and negative inside. Even the outward-directed light ray goes toward smaller areal radius inside. This is a coordinate derivative, so it can vanish without violating the local speed of light.

The model establishes that collapse can form a black hole. Since pressure was set to zero, the model cannot decide which real stellar cores can resist collapse. That is exactly the missing physics in your next question.

## Prompt 3

**Zvi:** What is the minimal mass of a star that ends its life as a black hole?

**ChatGPT:**

There is no universal cutoff in the star’s **birth mass**. For an isolated star of roughly solar composition, a birth mass of order 20 to 25 solar masses is a useful orientation for where black-hole formation becomes an important possibility. It is a poor rule for predicting the fate of an individual star. Some stars above that range explode successfully, and some less massive progenitors can leave black holes.

Three different masses enter the question.

| Mass | What determines it |
|---|---|
| Mass when hydrogen burning begins | The material assembled during star formation |
| Core mass and structure at collapse | Nuclear burning, winds, mixing, rotation and binary interaction |
| Final gravitational mass of the remnant | Ejection, neutrino losses, fallback and subsequent accretion |

What matters during collapse is whether the remnant can settle into a stable compact configuration. For cold, nonrotating neutron stars, a specified equation of state gives a maximum gravitational mass through the Tolman–Oppenheimer–Volkoff equations. The existence of neutron stars near two solar masses puts a lower bound on that maximum. It does not say that every remnant just above two solar masses must collapse. Heat and rotation can temporarily change the support available.

Imagine two initially identical massive stars. A companion strips the envelope from one. The other retains material that later falls back after a weak explosion. Their cores can evolve differently, and the second remnant may cross its stability limit after the first has settled. To predict the outcome I would ask for the final density profile and accretion history before asking for another decimal place in the birth mass.

## Prompt 4

**Zvi:** Besides the collapse of a star, which other mechanisms can create black holes?

**ChatGPT:**

There are several routes, and it helps to ask whether we are creating the **first horizon** in a system or growing one that is already there.

* **Two neutron stars can merge.** Two individually stable stars can form a remnant too massive for pressure and rotation to support. A horizon may appear promptly, or only after the remnant loses angular momentum and cools. Some mergers instead leave a stable neutron star.
* **An existing neutron star can gain mass.** Accretion from a companion can push it beyond the stability limit. The original supernova and the formation of the horizon can be widely separated in time.
* **A massive gas cloud can collapse into a heavy seed.** If gas loses angular momentum and avoids breaking into many ordinary stars, it can build a very massive central object. Some versions pass through a short-lived supermassive star. Calling this “direct collapse” does not guarantee that every stellar phase is absent.
* **An early-universe overdensity may collapse.** A sufficiently dense region can overcome pressure and local expansion before stars exist. This is the primordial route.

Two existing black holes also form a common horizon in a merger. The final mass is smaller than the system’s initial total energy divided by $c^2$ when gravitational waves carry energy away. Such mergers help build a mass distribution, but tracing the merger tree backward still leaves the question of where its first black holes came from.

## Prompt 5

**Zvi:** What are primordial black holes, and could they be part of the dark matter?

**ChatGPT:**

A primordial black hole would be a fossil of conditions before stars formed. One proposed mechanism begins with an unusually large density fluctuation in a radiation-dominated universe. When its scale becomes comparable to the Hubble radius, pressure gradients can disperse it. If gravity wins, part of the region can collapse.

There is a useful estimate for the mass available. For a spatially flat radiation-dominated background, $H\simeq1/(2t)$ and the mass-equivalent density is $\rho=3H^2/(8\pi G)$. The mass inside a sphere of radius $c/H$ is

$$
M_H=\frac{4\pi}{3}\rho\left(\frac cH\right)^3
=\frac{c^3}{2GH}\simeq\frac{c^3t}{G}.
$$

At $t=10^{-5}$ seconds this is about two solar masses. The hole might capture only a fraction of that mass. This estimate is a scale, not a prediction that any holes actually formed.

Could they contribute to dark matter? Yes, in principle. A population of long-lived, slowly moving black holes gravitates and dilutes as $a^{-3}$ as the scale factor $a$ grows. A primordial origin also avoids having to turn the observed supply of ordinary stars into the entire dark component.

To test the idea, specify both a mass distribution and its abundance. Light holes can contribute evaporation radiation. Intermediate masses can magnify background stars as they pass across the line of sight. More massive populations can affect dynamics, accretion signals and merger rates. Each observation samples a different range and depends on modeling assumptions. A limit derived for a population all at one mass needs to be recomputed for a broad spectrum. Even finding a black hole would leave its formation history to be established.

## Prompt 6

**Zvi:** Could particle accelerators such as the Large Hadron Collider create microscopic black holes? Why was this considered safe?

**ChatGPT:**

In conventional four-dimensional gravity, the energy scale at which quantum gravity is expected to become strong is roughly $10^{19}$ GeV. A 14 TeV proton collision corresponds to $1.4\times10^4$ GeV in the center of mass, and the colliding constituents ordinarily carry only part of that. The gap is about fifteen orders of magnitude. Ordinary gravity gives no reason to expect microscopic black holes at the LHC.

The question arose because some speculative extra-dimensional models lower the effective gravity scale. The safety analysis therefore asked a deliberately harder question. Suppose production were possible, and even suppose the objects failed to evaporate. Would that imply dangerous growth?

The important evidence comes from natural high-energy collisions. Cosmic rays have struck astronomical bodies over very long periods. There is a real objection to a simple comparison with Earth. A collision with a stationary target can produce a rapidly moving object that escapes, while a collider can produce something slower. The analysis therefore also considered dense astronomical bodies such as white dwarfs and neutron stars, where capture can be more efficient. A hypothetical object capable of being produced, stopped and growing destructively under the relevant conditions would have consequences for the survival of those bodies.

The manuscript cites Giddings and Mangano’s [2008 astrophysical analysis](https://doi.org/10.1103/PhysRevD.78.035009). Its reasoning addresses the hypothetical stable case as well as the usual expectation of rapid decay. The distinction is important because the safety conclusion would be much weaker if it depended entirely on trusting an extrapolation of Hawking’s formula into an unknown quantum regime.

## Prompt 7

**Zvi:** What is the smallest possible black hole, and how quickly would it evaporate through Hawking radiation?

**ChatGPT:**

Classical general relativity allows a Schwarzschild solution for every positive mass. The existence of a mathematical solution does not establish a formation mechanism for that mass. At very small scales even the classical description becomes questionable.

Compare $r_s=2GM/c^2$ with the reduced Compton wavelength $\hbar/(Mc)$. Equating them gives $M=\sqrt{\hbar c/(2G)}$, of order the Planck mass $m_P\simeq2.18\times10^{-8}$ kg. The factor of $\sqrt2$ depends on which lengths we compare. This is a warning that quantum gravity matters, not a measured minimum mass.

For an isolated, neutral, nonrotating hole well above that scale, the Hawking temperature and a simplified blackbody lifetime estimate are

$$
T_H=\frac{\hbar c^3}{8\pi G k_B M},\qquad
\tau_{\rm ideal}=\frac{5120\pi G^2M^3}{\hbar c^4}.
$$

Why the cube? The effective radiating area scales as $M^2$ and $T_H^4$ as $M^{-4}$. The power therefore scales as $M^{-2}$. Integrating $dM/dt\propto-M^{-2}$ gives a lifetime proportional to the cube of the initial mass.

| Initial mass | Idealized lifetime |
|---|---:|
| $10^5$ kg | 0.084 seconds |
| $10^9$ kg | About 2,665 years |
| $10^{12}$ kg | About 2.67 trillion years |
| One solar mass | About $2.1\times10^{67}$ years |

These are benchmarks from the displayed formula. Actual emission depends on the transmission probabilities through the curved spacetime around the hole and which particle species are energetically accessible. A hotter hole opens more emission channels. Accretion and ambient radiation also matter. In particular, the idealized table cannot establish the exact survival threshold for primordial black holes or the fate of the final Planck-scale remnant, if any.

## Prompt 8

**Zvi:** How did the supermassive black holes at the centers of galaxies grow so large so early in the history of the universe?

**ChatGPT:**

The challenge is the number of times the mass must double before the observed light was emitted. Take the example in your bibliography, the quasar at redshift about 7.5 reported by Bañados and colleagues in [*Nature* (2018)](https://doi.org/10.1038/nature25180). Its black hole was estimated at roughly $8\times10^8$ solar masses when the universe was only about 690 million years old.

Let $\epsilon$ be the fraction of infalling rest energy emitted as radiation, and let $\lambda=L/L_{\rm Edd}$. The Eddington luminosity for ionized hydrogen follows by balancing radiation force on an electron with gravitational attraction on the associated proton. It is proportional to $M$. With a constant duty fraction $f$ of active time,

$$
\frac{dM}{dt}=\frac{1-\epsilon}{\epsilon}
\frac{f\lambda L_{\rm Edd}}{c^2},\qquad
t_e=\frac{\epsilon}{1-\epsilon}
\frac{\sigma_T c}{4\pi Gm_p f\lambda}.
$$

Here $\sigma_T$ is the Thomson cross section. Taking $\epsilon=0.1$ and $f=\lambda=1$ gives an e-folding time of about 50 million years. Growing from $M_0$ to $M$ takes $t_e\ln(M/M_0)$.

![Logarithmic mass growth at a 50-million-year e-folding time. The heavy seed reaches 800 million solar masses in 449 million years. The light seed needs 795 million years.](figures/black-hole-seeds.svg)

Suppose the seed appeared 150 million years after the Big Bang. There would be about 540 million years available. A $100$-solar-mass seed needs about 795 million years at this rate. A $10^5$-solar-mass seed needs about 449 million years. Even that heavier seed must stay active roughly $449/540\simeq83\%$ of the available time if it radiates at the Eddington luminosity when active.

This is why researchers consider heavy initial seeds, episodes of faster mass inflow, lower radiative efficiency and mergers. The Eddington balance assumes a particular radiation geometry and coupling to gas. Rapid inflow can trap radiation, changing the relation between luminosity and mass growth. Mergers add mass but require other seeds to form and reach the center. One observed final mass constrains a combination of all these histories. It does not identify which path was taken.

## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would follow one symbol through your simplex, $\Delta_i=(\mathcal L_i,\mathcal U_i,\mathcal D_i)$. That symbol is $M$. It first appears in an escape-speed calculation. By the last physical question it has become a function $M(t)$ whose past we are trying to reconstruct. Several apparent contradictions in the dialogue arise because the meaning of “mass” changes along the way.

| Turns | Learner $\mathcal L$ | Universe under study $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| 1–2 | Asks what an observer could detect | Newtonian particles, then relativistic collapse | Separates an escape threshold from a causal horizon |
| 3–4 | Looks for a minimum and tests alternative origins | Stellar cores, mergers and gas clouds | Distinguishes birth mass, core mass and remnant mass |
| 5–7 | Tests whether the stellar story is necessary | Early-universe fluctuations and quantum radiation | Separates possible formation, survival and observational evidence |
| 8 | Works backward from an observed object | A growing seed in a universe of finite age | Replaces an origin story with a quantitative time budget |
| 9 | Reviews the questions themselves | The preceding sequence of models and observations | Identifies what was held fixed in each inference |

The most revealing comparison is between questions 3 and 7. They sound almost identical. Yet a minimum **stellar birth mass** is a problem in stellar evolution, while a minimum **black-hole mass** asks where our theory of spacetime ceases to apply. The intervening questions about primordial and microscopic holes make that distinction possible. This reading of the learner is an inference from the sequence of prompts.

A useful test of synthesis is to reverse the eighth calculation. Give the learner 540 million years, a 50-million-year e-folding time and the target mass. The smallest seed in that particular uninterrupted model is

$$
M_0=8\times10^8 e^{-540/50}M_\odot\approx1.63\times10^4 M_\odot.
$$

Now ask which of the earlier “minimum masses” this number answers. Neither. It is a conditional lower bound from a clock and a growth law. Recognizing that third meaning is a concrete way to assess what the dialogue has taught.

[Dialogue index](README.md)
