# Beyond the Horizon

*Dark Matter and Dark Energy — Beyond the Horizon*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is the difference between the age of the universe and the radius of the observable universe? Why is the radius larger than 13.8 billion light-years?

**ChatGPT:**

Imagine placing a marker in the gas that scattered a microwave photon toward us. The photon arrives here today. Where is the marker now, assuming it followed the cosmic expansion? About **45 billion light-years away**. When the photon set out, the marker was only about 41 million light-years from the matter that would become our neighborhood. Both numbers refer to the same pair of places at different cosmic times.

The age, about 13.8 billion years, is the elapsed cosmic time in the standard hot Big Bang model. The conventional observable radius, about 46 billion light-years, measures today's separation from the most distant comoving locations that could have sent a light signal to us since the beginning of that model. The microwave marker falls slightly inside this limit because the photon began its free journey later.

Set today's scale factor $a(t_0)=1$. A photon covers local distance $c\,dt$, which corresponds to a distance $c\,dt/a(t)$ on today's comoving map. Thus

$$
t_0=\int_0^1\frac{da}{aH(a)},\qquad
R_{\rm particle}=c\int_0^1\frac{da}{a^2H(a)}.
$$

That extra factor $1/a$ gives the early part of the journey more weight. Try a toy universe with $a(t)=(t/t_0)^{2/3}$. Integrating $c/a(t)$ gives $3ct_0$ exactly. Every local observer still measures the photon passing at $c$.

## Prompt 2

**Zvi:** What is the Hubble volume, and how is it different from the observable universe?

**ChatGPT:**

The Hubble sphere is the sphere on which the recession rate $HD$ of comoving objects equals $c$. Its radius is $R_H=c/H$, and in flat space its volume is $4\pi R_H^3/3$. With $H_0=67.4$ km/s/Mpc the radius today is about 14.5 billion light-years. A sphere of radius 46.1 billion light-years has roughly **32 times** that volume.

Why can we see anything outside the Hubble sphere? Follow the photon from our marker. Its proper distance from us at time $t$ is $D=a\chi$, where its comoving coordinate obeys $\dot\chi=-c/a$. Differentiating gives

$$
\dot D=HD-c.
$$

The photon always moves toward us in comoving coordinates. Early on, the intervening space expands so rapidly that the distance to us grows anyway. At $D=c/H$ the distance reaches a turning point in this example.

![The incoming photon reaches its greatest proper distance at cosmic age 4.05 billion years, where its path crosses the growing Hubble radius.](figures/incoming-photon.svg)

*The photon was about 5.85 billion light-years away at its most distant point. The far larger distance in the first answer belongs to the marker left behind.*

I calculated the curves using $H(a)/H_0=\sqrt{0.000092/a^4+0.315/a^3+0.684908}$, a flat model with radiation, matter and a cosmological constant. The intersection is an ordinary event on the photon's path. Nothing locally dramatic happens there.

## Prompt 3

**Zvi:** What is the cosmic microwave background, and why is it the oldest light we can see?

**ChatGPT:**

The cosmic microwave background is thermal radiation left over from the hot early universe. Think of looking into fog. You see the last place where light scattered toward you. You cannot trace a straight line through the fog back to the original source.

Early in cosmic history free electrons scattered photons frequently. As the universe cooled, electrons combined with nuclei to form neutral atoms. The free-electron density fell sharply and photons could travel enormous distances between scatterings. The probability of last scattering peaks around 380,000 years after the hot Big Bang. The transition took time, so the visible layer has a finite thickness.

Expansion stretched the wavelengths by roughly a factor of 1,090. A thermal spectrum keeps its shape under this stretching, with $T_0=T_{\rm then}/(1+z)$. Multiplying today's roughly 2.725 K by 1,090 gives about 2,970 K, a useful check.

“Oldest light” refers to the oldest detailed electromagnetic image we can obtain by looking straight back through the expanding plasma. The photons already existed before their last scattering. Their pattern even carries traces of earlier sound waves. The date of an image and the age of the processes recorded in it can differ.

## Prompt 4

**Zvi:** Can gravitational waves or neutrinos let us see further back in time than light?

**ChatGPT:**

Yes. Change the messenger and the fog changes.

**Neutrinos** interacted frequently with the primordial plasma until the universe was roughly a second old. As expansion lowered the density and temperature, weak interactions could no longer keep them in equilibrium. These relic neutrinos retain information from that much earlier era. Their gravitational influence can be inferred from the microwave background and primordial element abundances. That indirect inference is different from making a sky map by capturing individual relic neutrinos.

**Gravitational waves** travel through ordinary plasma with very little scattering. A primordial background could carry information from inflation or an early phase transition. One proposed measurement uses a curl-like pattern called B-mode polarization in the microwave sky. To attribute it to primordial waves we must account for polarized Galactic dust and the bending of light by intervening matter. Detecting waves from a recent black-hole merger would answer a different question.

Neither messenger gets around the causal limit. Indeed, a massive relic neutrino can have traveled a *shorter* comoving distance than a microwave photon despite starting earlier, because it can slow substantially as its momentum redshifts. An earlier departure and a more distant origin are separate claims.

## Prompt 5

**Zvi:** If the universe is homogeneous and isotropic, as the cosmological principle assumes, what can we infer about the regions beyond the horizon?

**ChatGPT:**

We can predict **statistics at a specified cosmic time**. Homogeneity means that moving an experiment to another location leaves the statistical laws unchanged. Isotropy means that rotating it does the same. Neither requires a particular galaxy to have a twin on the other side of the horizon.

Here is one way to turn your question into an inference problem. Let $X$ and $Y$ be the density contrasts averaged over two equal spheres at the same epoch, one accessible and one just outside our observational reach. Suppose our model makes them jointly Gaussian with mean zero, variance $\sigma^2$ and correlation $\rho$ at their separation. Then

$$
\mathbb E[Y\mid X=x]=\rho x,\qquad
\mathrm{Var}(Y\mid X=x)=\sigma^2(1-\rho^2).
$$

If $x=2\sigma$ and $\rho=0.6$, our prediction is $1.2\sigma$ with standard deviation $0.8\sigma$. If $\rho=0$, measuring $X$ buys us no improvement in this Gaussian example.

Those numbers are illustrative. Homogeneity and isotropy alone tell us neither the correlation's value nor that the distribution is Gaussian. We could estimate the correlation from many accessible pairs, test the prediction on regions withheld from the fit, and then state explicitly where extrapolation begins. The uncertainty is part of the answer to your riddle.

## Prompt 6

**Zvi:** Is the claim that the universe looks the same beyond the horizon a scientific claim? Can it be falsified?

**ChatGPT:**

The claim becomes testable when it belongs to a model that also makes predictions inside our observable region. Suppose we fit a model of statistical isotropy to part of a galaxy survey. It predicts a distribution for how strongly galaxy pairs cluster along different directions in the rest of the survey. A reproducible preferred axis inconsistent with that distribution would count against the model after accounting for survey coverage, velocities, foregrounds and the number of directions searched.

There is a limit even with perfect instruments. We have one sky. At the largest angular scales there are few independent patterns to average over. This sampling uncertainty is called **cosmic variance**. A surprising pattern needs to be evaluated against the distribution of possible skies.

Now imagine two theories that assign exactly the same probabilities to every observation we can ever make but disagree about remote regions. For any accessible data $D$ with nonzero likelihood, their likelihood ratio is one. No amount of those data can change their relative odds.

Thus we can reject a global model through a failed local prediction. Even a long series of successes cannot uniquely select its unseen continuation if another continuation predicts precisely the same observations.

## Prompt 7

**Zvi:** Could the universe beyond the horizon be very different from what we see, for example, in the multiverse scenario of eternal inflation?

**ChatGPT:**

Yes, although there is no physical reason for a change to occur exactly at **our** horizon. An observer in a distant galaxy has a differently centered observable sphere. A boundary that followed every observer's horizon would be hard to interpret as an ordinary material boundary.

In one version of eternal inflation, a high-energy vacuum expands while bubbles of a lower-energy phase nucleate within it. Inside a bubble inflation can end and a hot universe can develop. If the expansion of the surviving high-energy regions outpaces their loss to decay, the total inflating volume can keep growing even though individual regions leave that phase.

Different bubbles could end up with different low-energy physics if the underlying theory admits several possible vacuum states. Eternal expansion alone does not guarantee that diversity. And a place just beyond our particle horizon could easily belong to our own bubble.

A possible observational test would look for a collision early enough to affect our last-scattering surface. Some models predict a disk-like temperature pattern with associated polarization. One must compare that specific prediction with ordinary fluctuations and foregrounds. A null result limits models predicting detectable collisions at an appreciable rate. It leaves causally disconnected bubbles largely unconstrained.

## Prompt 8

**Zvi:** Is the question “What lies beyond the horizon?” a question of physics or of metaphysics?

**ChatGPT:**

I would start with a question of physics. **Which events could ever send us evidence?** Today's particle horizon concerns signals that could have arrived by now. The cosmic event horizon concerns signals emitted now that could ever arrive. In an indefinitely expanding model its present radius is

$$
R_{\rm event}(t_0)=c\int_{t_0}^{\infty}\frac{dt}{a(t)}
$$

when the integral converges and $a(t_0)=1$. Continuing the model from our figure into the future gives about 16.7 billion light-years. This estimate depends on what dark energy does in the future.

Imagine a comoving galaxy now 20 billion light-years away. We can receive its ancient light today, yet a message it sends today will never arrive in this model. So even a galaxy already in our catalog can have a present that is permanently inaccessible to us.

The philosophical question is what we are justified in believing about such a present. We routinely infer unobserved events using tested laws. The harder case comes when several possible histories fit every conceivable observation equally well. Choosing among them then requires additional commitments, perhaps about simplicity or uniformity. Physics can show us exactly where that choice enters.

## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

The turning point is your fifth question. Up to that point we keep changing the detector. Then you ask what can be learned **without receiving a new signal**. That changes all three coordinates of the learning state.

| Prompts | Learner $\mathcal L$ | Universe $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| 1–2 | Separates the photon from its source | Expanding space with time-dependent distances | A marker, a trajectory and its turning point |
| 3–4 | Identifies what limits a measurement | A plasma with several kinds of messenger | Last scattering and decoupling |
| 5–6 | Quantifies what a sample can predict | Correlated regions and rival probability models | Conditional variance and a falsification test |
| 7–8 | Distinguishes possible histories from distinguishable ones | Alternative global geometries and futures | Bubble collisions and an undeliverable message |

In your terms, a compact way to preserve the potential knowledge of the dialogue is to ask three questions of any claimed boundary. What travels? When was it sent? Which assumptions connect what arrives to what we want to know?

I would test that compression by proposing a relay. A galaxy near our horizon has its own horizon extending beyond ours. Could it photograph a region outside our present particle horizon and send us the image **by today**? No. Join the path from the original event to the relay to the path from the relay to Earth. The joined path is causal, so the original event was already in our causal past. The relay might improve a blurry image or supply a different viewing angle. It cannot enlarge our past light cone. That short proof is a new prediction the learner can make from the dialogue.

[Dialogue index](README.md)
