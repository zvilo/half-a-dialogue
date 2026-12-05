# The Highest Mountain and the Shape of Asteroids

*The Solar System — The Highest Mountain and the Shape of Asteroids*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is the highest mountain in the solar system?

**ChatGPT:**

Olympus Mons on Mars is the usual answer. Its summit stands about **22 km above the Martian reference surface**. Everest stands about 8.85 km above mean sea level. On those terms the ratio is roughly 2.5.

What plays the role of sea level on a dry planet? Imagine an ocean at rest, extending under the continents. Its surface would follow a level of the combined gravitational and rotational potential. Mars has a conventional surface of this kind, the *areoid*. A spacecraft can measure the distance to the ground and scientists can then report elevations relative to that surface.

A climber might ask a different question. How far vertically must I rise from the foot of the mountain? Even on Olympus Mons that depends on which side you approach from. The surrounding plains slope, so a single summit has several plausible base-to-summit heights. I would put the reference surface alongside the number whenever we compare planets.

## Prompt 2

**Zvi:** How was Olympus Mons formed? Could it be the result of an asteroid striking Mars?

**ChatGPT:**

An asteroid could conceivably have helped initiate an episode of melting. The mountain itself records **repeated eruptions**. Lava spread away from vents, cooled and solidified, and later flows covered parts of earlier ones. The resulting broad, gently sloping pile is a shield volcano. At its summit, overlapping collapse depressions record successive changes in support as magma moved underground.

Imagine cutting through a central peak inside an impact crater. You would expect to find older rock lifted from depth during rebound, surrounded by an excavated basin. On Olympus Mons we can instead follow flow fronts down the flanks. That is direct evidence about how material got there.

Why could so much accumulate in one place? Mars lacks an Earth-like conveyor of moving plates that carries a growing volcano away from its magma supply. Lower gravity also helps. The weight per unit area of a rock column of height $h$ is approximately $\rho gh$. At equal density and allowable stress, reducing $g$ from 9.81 to 3.71 metres per second squared allows a column about 2.64 times as tall. The closeness to our earlier ratio is intriguing, though crustal flexure, temperature and magma supply also matter.

## Prompt 3

**Zvi:** I think Everest is taller than Olympus Mons. The question is where you start measuring from. If you start measuring from the Japan Trench, Mount Everest is taller.

**ChatGPT:**

Let's keep your proposed starting point and calculate exactly how deep it would have to be. If the trench floor is $d$ kilometres below sea level, the elevation difference is $8.849+d$ kilometres. To exceed 22 km we need

$$
d>22-8.849=13.151\ \mathrm{km}.
$$

The Japan Trench is roughly 8 km deep at its deepest, so we get about **16.85 km**. Even granting Everest the deepest ocean floor on Earth, about 11 km down in the Mariana Trench, gives only about 19.85 km.

Your choice of starting point has produced a useful new question. What is the largest elevation range anywhere on a planet? Take the maximum elevation minus the minimum, and any constant shift in the adopted zero cancels. On Earth that range is already smaller than the elevation of Olympus Mons above the Martian zero. Mars also has terrain below zero, so extending the same privilege to Mars increases its lead.

A traveller from the Japan Trench would of course cover far more than 17 km. Here we have measured the difference between endpoint elevations, ignoring every descent and subsequent climb along the way.

## Prompt 4

**Zvi:** Are there other examples where a volcano is located at the antipodal point of a crater formed by an asteroid impact?

**ChatGPT:**

One candidate worth plotting is **Hellas and Alba Mons on Mars**. Take the centre of Hellas near $42^\circ$ south, $70^\circ$ east. Reverse the latitude and add half a turn in longitude. You land near $42^\circ$ north, $250^\circ$ east. Alba Mons lies near $40^\circ$ north, $250^\circ$ east. Two degrees on Mars is about 120 km. That's close on the scale of these enormous features, and it also tells us which volcano to investigate. Olympus Mons lies considerably farther away.

Mercury supplies a useful comparison. Opposite the Caloris basin lies a region of deeply disrupted terrain. It is tempting to picture seismic waves travelling around the planet and converging there. Fracturing, loss of subsurface volatiles and later collapse can also leave disturbed ground. The terrain alone does not establish an eruption at the instant of impact.

I'd test the hypothesis by fixing the basin list and angular tolerance before looking at the volcanoes. Rotate the volcanic map as a whole many times, preserving clusters, and count how often the rotated maps give as many close pairs as the real one. Then check the ages independently. A volcano whose earliest known flows are much younger than the basin needs a mechanism for the delay. Geometry gives us a place to look, while chronology tests the proposed trigger.

## Prompt 5

**Zvi:** What is the ratio between the electric force and the gravitational force?

**ChatGPT:**

For two protons in vacuum the electrical repulsion is about **$1.24\times10^{36}$ times** the gravitational attraction. For your asteroid argument we need to keep track of exactly which particles we compare. At separation $s$, the ratio of magnitudes for point particles is

$$
\frac{F_e}{F_g}
=\frac{k_e |q_1q_2|/s^2}{Gm_1m_2/s^2}
=\frac{k_e |q_1q_2|}{Gm_1m_2}.
$$

The distance cancels. Replace each proton by a singly charged ion of mass $28u$, where $u$ is the atomic mass unit. The charge magnitude stays the same while the mass product increases by almost 800. The result is about $1.60\times10^{33}$.

Now imagine adding an electron to each positive ion. Their net charges vanish and so does that long-range Coulomb term. The resulting neutral atoms can still form a strong solid through interactions involving their electrons. Gravity adds across the entire asteroid, while much of the resistance to deformation comes from interactions among neighbours. That's precisely why the size of the asteroid can enter your argument even though $s$ disappeared from the two-particle formula.

## Prompt 6

**Zvi:** I would like to find this number from the following facts. First, assume that each asteroid has a radius of 300 km. Second, we can count the number of atoms and compute the gravitational force $F_g$. Third, we can say that the shape of an asteroid is determined by the dominant force: if $R<200$ km, the dominant force is the electric force; if $R>300$ km, the force that determines the shape is gravity, and the asteroid is a ball.

**ChatGPT:**

Let's build your 300 km asteroid. Use a bulk density of $3{,}000\ \mathrm{kg/m^3}$ and a representative atomic mass $m=28u$. Then

$$
M=\frac{4\pi}{3}\rho R^3=3.39\times10^{20}\ \mathrm{kg},
\qquad N=M/m\simeq7.30\times10^{45}.
$$

There is a small trap in computing *the* gravitational force. All the internal forces sum to zero as vectors. They can still squeeze the body. Imagine slicing it through the equator and asking how hard the two halves pull on each other.

For a uniform sphere the mass inside radius $r$ gives $g(r)=4\pi G\rho r/3$. Integrating the weight of successive layers from the free surface inward gives the hydrostatic pressure

$$
P(r)=\int_r^R \rho g(x)\,dx
=\frac{2\pi}{3}G\rho^2(R^2-r^2).
$$

At the centre this is 113 MPa. Across the cut the average pressure is half the central value, so the mutual pull is $\pi R^2P(0)/2$, about $1.60\times10^{19}$ newtons.

How do we get from that to your atomic ratio? Let $a=R/N^{1/3}$ represent a microscopic length. The gravitational binding energy of the uniform sphere has magnitude

$$
\frac{3GM^2}{5R}=\frac{3}{5}\frac{Gm^2}{a}N^{5/3}.
$$

Only a fraction $f$ of this energy is released as an irregular body rounds out. Suppose the work of deformation is $N\epsilon k_e e^2/a$, where $\epsilon$ measures work per atom in electrical units. Balancing the two gives

$$
\epsilon\frac{k_e e^2}{Gm^2}\simeq\frac{3f}{5}N^{2/3}.
$$

Here is the part of your idea that survives uncertainty about rock mechanics. Doubling the radius at fixed density multiplies the gravitational energy available per atom by four for similar shapes. The raw multiplier $N^{2/3}$ at 300 km is **$3.76\times10^{30}$**. The actual force ratio still depends on the unknown factor $3f/(5\epsilon)$. A fractured pile can rearrange by sliding blocks past one another while breaking very few atomic bonds.

## Prompt 7

**Zvi:** So what is $F_e/F_g$ under the assumption that if $R>400$ km, the shape of the asteroid is a ball?

**ChatGPT:**

If we treat 400 km as the transition itself and keep the same density and atomic mass, your estimate becomes

$$
N^{2/3}=3.76\times10^{30}
\left(\frac{400}{300}\right)^2
\simeq 6.69\times10^{30}.
$$

That is the answer with the unknown prefactor set to one. The independently calculated ion ratio is about 239 times larger. Matching it requires $\epsilon/f\simeq0.0025$. We have just **inferred** that quantity from the known answer. To predict the ratio independently we would have to measure the deformation work and estimate the change in binding energy from the initial shape.

There is a second subtlety in your word *if*. Suppose every body above 400 km is round. A population that already becomes round at 250 km satisfies that statement too. In a model with one sharp threshold, 400 km gives an upper bound on the transition radius.

![Central pressure in a uniform sphere at density 3000 kilograms per cubic metre rises from 50 MPa at 200 km to 113 at 300 and 201 at 400.](figures/asteroid-pressure.svg)

*The curve shows the gravitational pressure scale. The three points are calculated examples. No observed threshold has been fitted.*

For an observational test I would compare bodies of similar composition and spin, measure their departures from the expected rotating equilibrium shape, and plot those departures against $G\rho^2R^2$. A fast rotator can be flattened even when perfectly relaxed. Also, uniform compression alone cannot shear rock. For relief of height $h$, the stress driving flow is of order $\rho gh$, which depends on the relief itself. We have come back to the mountain question. How much of a mountain can the material support, and for how long?

For further reading, the manuscript cites Lineweaver and Norman on the “potato radius” and Weisskopf on relating mountain heights to atomic physics.

[Dialogue index](README.md)
