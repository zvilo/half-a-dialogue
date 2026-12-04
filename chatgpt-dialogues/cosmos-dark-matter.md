# Dark Matter

*Dark Matter and Dark Energy — Dark Matter*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is the evidence for dark matter? Can you explain galaxy rotation curves and gravitational lensing?

**ChatGPT:**

Imagine measuring the speed of gas orbiting a galaxy, first at 10 kiloparsecs and then at 40. Suppose both measurements give 200 km/s. What would Newton infer?

For a circular orbit in a spherical mass distribution, the acceleration required to turn the velocity vector is $v^2/r$. Equating it to the gravitational acceleration gives

$$
M(<r)=\frac{rv^2}{G}.
$$

The inner orbit requires about $9.3\times10^{10}$ solar masses. The outer one requires $3.7\times10^{11}$. If essentially all the mass had already been enclosed at the first radius, the speed at the second would have fallen to 100 km/s. Many observed galaxies have approximately flat outer rotation curves extending well beyond most of their starlight. The numbers here illustrate the inference. Actual disk models must account for the geometry of the stars and gas, since the spherical shell theorem does not apply to a disk.

![Two predictions normalized to 200 km/s at 10 kiloparsecs. At 40 kiloparsecs a fixed enclosed mass gives 100 km/s while a linearly growing mass gives 200 km/s.](figures/dark-matter-orbits.svg)

**Gravitational lensing** lets us ask about the same gravity without assuming anything is on a circular orbit. A foreground mass bends light from more distant sources. Strong lensing can produce multiple images or arcs. Weak lensing produces small, correlated changes in the shapes of many background galaxies. For an isolated, circularly symmetric thin lens in general relativity, the physical deflection angle at impact parameter $b$ is approximately

$$
\widehat\alpha(b)=\frac{4G M_{\rm projected}(<b)}{c^2b}.
$$

Here the mass is inside a cylinder along the line of sight. In the orbital estimate it was inside a sphere. Comparing those masses requires projecting the proposed three-dimensional model.

Why take dark matter seriously? The same idea of extra gravitating matter helps explain motions, lensing, the pattern of acoustic peaks in the cosmic microwave background and the growth of cosmic structure. The observations constrain gravity and the distribution of its sources. They have yet to tell us the microscopic identity of the extra component.

## Prompt 2

**Zvi:** According to current measurements, what fractions of the energy of the universe are baryonic matter, dark matter, and dark energy?

**ChatGPT:**

A useful benchmark for the **present-day cosmic mean**, under the spatially flat six-parameter $\Lambda$CDM model, is the Planck 2018 analysis published in 2020. Rounded to avoid suggesting more precision than the model warrants, it gives

| Component | Share of total mass–energy today |
|---|---:|
| Ordinary baryonic matter, including gas and stars | About 5% |
| Dark matter | About 26–27% |
| Dark energy represented by $\Lambda$ | About 68–69% |

The denominator matters. If I ask what fraction of **matter** is dark, I get roughly $26.5/(26.5+4.9)\simeq84\%$. If I ask what fraction of **everything** is dark matter, the answer is about 26.5%. Radiation is small today, and precise bookkeeping also distinguishes massive neutrinos from cold dark matter.

Here is how the numbers arise. With $h=H_0/(100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})\simeq0.674$, the fitted physical densities $\Omega_bh^2\simeq0.0224$ and $\Omega_ch^2\simeq0.120$ give $\Omega_b\simeq0.049$ and $\Omega_c\simeq0.264$. The fitted total matter fraction is about 0.315. Flatness then leaves about 0.685 for $\Lambda$ after neglecting radiation.

These are model-dependent estimates. The manuscript also cites the [DESI DR2 analysis (2025)](https://arxiv.org/abs/2503.14738), which examines how distance measurements constrain alternatives to constant dark energy. I use the dated [Planck reference fit](https://arxiv.org/abs/1807.06209) here because it specifies a single reproducible model. I could not verify a newer combined fit for this exchange.

## Prompt 3

**Zvi:** If dark matter interacts only through gravity, how is it distributed in a galaxy compared with ordinary matter?

**ChatGPT:**

Gravity accelerates gas and dark matter alike. The difference becomes obvious when two streams cross. Gas can shock, heat up and radiate energy. After losing orbital energy while retaining angular momentum it can settle into a rotating disk. Stars born from that gas inherit much of its organized motion. Collisionless dark matter streams pass through one another and can occupy the same place with different velocities. Their random orbital motion supports an extended, roughly spheroidal halo.

We can use your flat rotation curve to infer an approximate density law. Where the halo dominates and spherical symmetry is adequate, $M(<r)=v_0^2r/G$. Differentiate with respect to radius and divide by the area of the shell.

$$
\rho(r)=\frac{1}{4\pi r^2}\frac{dM}{dr}
=\frac{v_0^2}{4\pi G r^2}.
$$

At twice the radius the density is a quarter as large, yet a shell of the same thickness has four times the area. Each additional kiloparsec adds the same mass. That is how a declining density can produce a flat speed curve.

Extending this approximation to infinity would give infinite mass. A widely used simulation-based alternative, the Navarro–Frenk–White profile, has $\rho=\rho_s/[x(1+x)^2]$ with $x=r/r_s$. Its slope changes from roughly $-1$ to $-3$, and halo masses are quoted within a specified radius. Galaxies also have bulges, hot gas and stellar halos. Both components overlap where we live. The word “halo” should not suggest an empty shell surrounding the visible galaxy.

## Prompt 4

**Zvi:** Suppose that, like Newton, we do not know that dark matter exists. Assume that the ratio of dark matter to dark energy is $\alpha$ in general and $\alpha_l$ in our solar system. Which law of gravity would we infer from observations, and how would it depend on $\alpha$ and $\alpha_l$?

**ChatGPT:**

Newton could infer an acceleration field from trajectories. **The two ratios alone cannot determine a force law.** Let’s see what extra information he needs.

Interpret your $\alpha$ as the ratio of cosmic mean dark-matter density to the mass-equivalent density of a cosmological constant, $\rho_\Lambda=\Lambda c^2/(8\pi G)$. Interpret $\alpha_l$ as the corresponding local density ratio. The benchmark above gives $\alpha\simeq0.264/0.685\simeq0.39$. Because matter clusters, this tells us little about $\alpha_l$.

Take a controlled example. Put a central mass $M$ in a spherical, locally uniform dark component centered on it, with density $\alpha_l\rho_\Lambda$. In the weak-field limit, with outward acceleration positive,

$$
a_r=-\frac{GM}{r^2}
-\frac{4\pi G}{3}\rho_\Lambda(\alpha_l-2)r.
$$

The dark mass enclosed grows as $r^3$. Dividing by $r^2$ gives the linear inward term. The cosmological constant contributes $+\Lambda c^2r/3$, explaining the factor two and its sign. At $\alpha_l=2$ these two background contributions cancel in this idealization. At any fixed density the central mass still dominates sufficiently close to the origin.

A numerical scale check helps. Choose an illustrative density $5\times10^{-22}\,\mathrm{kg/m^3}$. Inside a sphere of radius one astronomical unit this gives about $7\times10^{12}$ kg, only $3.5\times10^{-18}$ of the Sun’s mass. A huge ratio to the cosmic vacuum density can coexist with a negligible correction to a planetary orbit. In the real Solar System the Galactic halo is centered elsewhere. A common Galactic acceleration largely cancels in Sun–planet relative motion, leaving a tidal field.

Your manuscript discussion suggests a second experiment. Define $f(r)=M_{\rm dark}(<r)/M_{\rm visible}(<r)$ in a spherical galaxy. Ignoring $\Lambda$ on these scales, an observer attributing all acceleration to visible matter would infer

$$
G_{\rm app}(r)=G[1+f(r)],\qquad
\frac{G_{\rm app}(r)}{G_{\rm app}(r_l)}
=\frac{1+f(r)}{1+f(r_l)}.
$$

A constant hidden fraction merely rescales the calibration. A varying fraction changes the apparent radial law. With nearly constant enclosed visible mass and dark mass growing linearly, an inverse-square interaction can look like an inverse-distance acceleration. This is why the denominator in your ratio is so consequential.

## Prompt 5

**Zvi:** How does modified Newtonian dynamics (MOND) try to explain the same observations without dark matter?

**ChatGPT:**

Milgrom’s MOND starts with the acceleration predicted from the observed baryons, $g_N$, and introduces an acceleration scale $a_0$ of order $1.2\times10^{-10}\,\mathrm{m/s^2}$. In an isolated spherical system its familiar relation is

$$
g\,\mu(g/a_0)=g_N,
$$

where $\mu(x)$ tends to one at large $x$ and behaves like $x$ near zero. At high acceleration Newton’s result returns. Deep in the low-acceleration regime $g^2/a_0\simeq g_N$.

Outside a nearly isolated baryonic mass $M_b$, substitute $g_N=GM_b/r^2$ and $g=v^2/r$. The two factors of radius cancel when we square the orbital acceleration.

$$
v_\infty^4=GM_ba_0.
$$

That gives both a flat asymptotic curve and a relation between a galaxy’s baryonic mass and its speed. For $M_b=10^{11}$ solar masses the predicted speed is about 200 km/s. Multiplying the mass by 16 doubles the speed. The transition scale $\sqrt{GM_b/a_0}$ is about 10.8 kiloparsecs for this mass. The same acceleration threshold occurs at different radii in different galaxies.

This explains why a flat curve alone cannot decide the issue. A suitably distributed halo reproduces that curve too. The more demanding question is how well a theory predicts detailed velocities from independently measured baryons across many galaxies. For disks and external gravitational fields the simple spherical relation can be inadequate. A field equation and a relativistic prescription are also needed to predict lensing and cosmology.

## Prompt 6

**Zvi:** Is there an observation that can distinguish between dark matter and a modification of the law of gravity?

**ChatGPT:**

A particularly revealing experiment is to let two clusters collide. In a relaxed cluster, hot gas, galaxies and the inferred gravitational mass roughly overlap. The collision can separate them, giving rival explanations different locations at which to predict the strongest lensing.

In the Bullet Cluster, X-ray observations locate the hot plasma, which contains most of the observed baryonic mass. Gas from the two clusters interacts and slows. The galaxies pass through more freely. The lensing reconstruction places the main projected mass concentrations closer to the galaxies than to the displaced gas. This is the key observation in Clowe and colleagues’ [2006 study](https://arxiv.org/abs/astro-ph/0608407).

Why is position so informative? Increasing a constant multiplying the gravity of the gas could increase its predicted deflection, but it would not move the gas peak across the sky. A collisionless massive component can travel with the galaxies and naturally produce the offset. A competing theory must calculate that displacement using its own relativistic field equations, including any extra fields or unseen mass it invokes.

I would compare predictions for the measured background-galaxy shears, using the same gas map, stellar estimates and source distances. Then test the fitted theories on other mergers at different orientations and stages. A single observation can disfavor a specified model. It cannot eliminate every imaginable modification of gravity, particularly one with additional degrees of freedom that themselves cluster.

## Prompt 7

**Zvi:** How does the balance between matter and dark energy determine the geometry and the fate of the universe?

**ChatGPT:**

Three questions often get folded into one. What is the curvature of space? Is expansion accelerating today? Will expansion ever stop? They involve different combinations of the same ingredients.

Normalize the scale factor to $a=1$ today. In a homogeneous, isotropic universe with radiation, pressureless matter and a cosmological constant,

$$
\frac{H^2(a)}{H_0^2}
=\Omega_r a^{-4}+\Omega_m a^{-3}+\Omega_k a^{-2}+\Omega_\Lambda.
$$

At $a=1$, $\Omega_k=1-\Omega_r-\Omega_m-\Omega_\Lambda$. Positive $\Omega_k$ corresponds to negative spatial curvature, zero to flat space and negative to positive curvature. This describes the spatial slices. It does not alone specify their global topology.

Pressure enters the acceleration equation. Neglecting radiation at late times gives

$$
\frac{\ddot a}{aH_0^2}=-\frac12\Omega_m a^{-3}+\Omega_\Lambda.
$$

With 0.315 and 0.685, acceleration begins at $a=(0.315/1.37)^{1/3}\simeq0.613$, or redshift $z=1/a-1\simeq0.63$. Equality of matter and vacuum densities comes later, at $a\simeq0.772$, or $z\simeq0.30$. The universe started accelerating while matter still outweighed vacuum energy. The same factor of two appeared in your Newton experiment.

For the flat, positive-$\Lambda$ model, the expanding solution has no future zero of $H^2$, and $H$ approaches $H_0\sqrt{\Omega_\Lambda}$. Expansion becomes approximately exponential. If instead dark energy evolves, its future density requires additional physics. For constant pressure ratio $w=p/(\rho c^2)$ it scales as $a^{-3(1+w)}$. A component with $w<-1$ persisting indefinitely can drive divergence in finite time, while a negative vacuum term can permit recollapse. These are conditional forecasts. Measuring spatial curvature today cannot by itself decide among them.

## Prompt 8

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would place the main learning transition at your fourth question. In the first three exchanges you ask what evidence supports an explanation. Then you remove that explanation from Newton’s vocabulary and ask what law he would discover. That change makes the observer’s assumptions part of the mathematical problem.

Let $\Delta_i=(\mathcal L_i,\mathcal U_i,\mathcal D_i)$. I’ll treat $\mathcal U_i$ as the part of the universe represented in the inquiry. Nature does not change when we change our description. The learner’s state below is an interpretation of the questions, not a claim about private beliefs.

| Turns | Learner $\mathcal L$ | Universe $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| 1–3 | Relates motion and light to mass | Galaxies, halos and cosmic densities | Separates a measured speed from an inferred mass profile |
| 4 | Takes the role of an observer missing a variable | Adds the calibration system and hidden sources | Tests which law the same trajectories would suggest |
| 5–6 | Builds and challenges a rival explanation | Adds an acceleration scale and colliding clusters | Moves from fitting a speed to predicting a spatial offset |
| 7 | Checks whether the local explanation transfers | Introduces pressure, curvature and cosmic expansion | Distinguishes acceleration from density equality |
| 8 | Examines the reasoning process | Includes the previous dialogue as an object of inquiry | Identifies the assumption that changed the inference |

Your two ratios expose a particularly productive moment. Had I silently substituted invisible-to-visible mass for dark-matter-to-dark-energy density, I could have produced an elegant answer to a different question. Preserving both definitions revealed two mechanisms, an apparent change of gravitational calibration and a pressure-dependent background term. That is a synthesis in your model. The learner changes the question, the represented universe gains a distinction, and the discourse acquires two equations with different predictions.

A transfer test would be to give a student a flat rotation curve with no legend and ask for two compatible explanations, followed by one measurement on which their specified models disagree. The revealing part is whether the student can explain why more points on that same flat curve may add precision without resolving the ambiguity.

[Dialogue index](README.md)
