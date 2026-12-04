# Double-Slit Experiment

*Probability — Double-Slit Experiment*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain the double-slit experiment?

**ChatGPT:**

Imagine watching a screen in a dark room. A source sends one photon at a time toward a barrier with two narrow openings. Each detection lights up one small spot. At first the spots look scattered. After many repetitions you see bright and dark bands. Now comes the surprising experiment. Pick a point in a dark band and **close one slit**. The count rate there can go up.

How can blocking some light make that part of the screen brighter? Let $a(x)$ and $b(x)$ be the complex amplitudes for a detection at position $x$ through the two openings, including the illumination of each slit. Assume the source maintains a stable relative phase and opening the second slit leaves the first contribution effectively unchanged. With both paths indistinguishable, the detection density is

$$
p(x)=|a(x)+b(x)|^2
=|a(x)|^2+|b(x)|^2+2|a(x)||b(x)|\cos\phi(x),
$$

where $\phi(x)$ is their phase difference. At the chosen point the amplitudes might be $a$ and $-a$. Together they give zero. Close the second slit and the density becomes $|a|^2$. Elsewhere the same two contributions reinforce one another.

For a screen a distance $L$ away, slit separation $d$, and wavelength $\lambda$, the path difference near the center is approximately $dx/L$. Every increase of one wavelength adds a full turn of phase, so adjacent bright fringes are about $\lambda L/d$ apart. With $\lambda=600$ nm, $L=2$ m and $d=0.30$ mm, that is 4 mm. The finite slit width sets the broader envelope of brightness.

Suppose a device leaves a perfectly distinguishable record of the slit used. We must now add amplitudes for the joint system of photon and recorder. The two record states are orthogonal, so the interference term vanishes when we look at the screen alone. This happens even if nobody reads the record. Your mirror experiment gives us a way to ask how much of that information the surroundings acquire during storage.

## Prompt 2

**Zvi:** I'd like to add mirrors to the experiment so that the photon may be trapped in an infinite loop. Can you suggest such an experiment?

**ChatGPT:**

I would put a pair of matched optical loops **between the slits and the screen**. That placement matters. Storing a photon before the barrier tests whether a delayed photon can later produce interference. Storing the two emerging components tests whether their relative phase survives repeated trips.

Imagine a lens imaging the two openings into separate optical channels, retaining their coherence. Each channel feeds a ring of mirrors through a switch. The switches admit the incoming pulse, close for $N$ complete trips, then release both components together. The controls follow the source timing, with no measurement of which channel contains the photon. Relay optics recreate the two openings at the output, and a lens overlaps their light on a position-sensitive detector. A controllable phase shift in one channel lets us sweep a bright fringe through a fixed detector pixel.

For a concrete timing example, a 3 m optical path in vacuum takes about 10 ns per trip. A hundred trips give about one microsecond of storage. Both components must arrive in overlapping temporal modes, with matched polarization and spatial profiles. A difference in arrival time large enough to identify the channel can wash out the fringes.

What does “infinite” mean here? With ideal lossless loops and permanently closed switches the state can circulate indefinitely. There is then no outgoing photon to detect. For an observable experiment, choose a finite release time on each trial and increase it across trials. Alternatively, use identical weak output couplers. If the escape probability per trip is $q$ and there are no other losses, the probability of first escaping on trip $n$ is

$$
P(T=n)=(1-q)^{n-1}q,\qquad n=1,2,\ldots.
$$

The mean is $1/q$ trips. For $q=0.01$, the probability of still circulating after 100 trips is $0.99^{100}\approx0.366$. There is no upper bound on the possible release time, yet for $q>0$ the probability of remaining forever is zero. By sorting detections by trip number, one can compare interference after short and long storage times in the same experiment.

## Prompt 3

**Zvi:** Does the wave–particle duality of photons disappear slowly over time when the photons are trapped between the mirrors?

**ChatGPT:**

**There is no universal time at which a trapped photon gradually becomes a classical particle.** In the ideal experiment, a photon released after a million round trips can still produce a localized click on each trial and high-contrast fringes over many trials. The two observations answer different questions. Where did a particular detection occur? How do the probabilities of those detections depend on phase?

Let us turn your proposal into a measurement. For each storage length $N$, record the fraction of input photons retrieved, correcting for detector efficiency. Then scan the relative phase and measure the highest and lowest count rates at the same pixel under equal exposure. Define the visibility

$$
V_N=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}.
$$

If both loops have the same survival probability $\eta$ per trip, the retrieved fraction is $\eta^N$. Multiplying both count rates by that factor cancels out of $V_N$. For example, 90 and 10 counts per unit exposure give visibility 0.8. Rates of 9 and 1 give exactly the same visibility, though estimating it accurately now takes more trials.

Suppose instead that each reflection sequence leaves the surroundings in a slightly different state depending on the path. For equal path strengths, write the joint state of the surviving photon and its environment as

$$
\frac{|A\rangle|E_A\rangle+e^{i\phi}|B\rangle|E_B\rangle}{\sqrt2}.
$$

Projecting the path onto $(|A\rangle+|B\rangle)/\sqrt2$ gives probability

$$
P_+(\phi)=\frac{1+\mathrm{Re}\big(e^{i\phi}\langle E_A|E_B\rangle\big)}{2}.
$$

The visibility is therefore $|\langle E_A|E_B\rangle|$. If every trip interacts with a fresh independent part of the environment and each pair of records has overlap magnitude $g$, the overlaps multiply, giving $V_N=g^N$ for initially perfect visibility.

![Illustrative survival and fringe visibility over 100 round trips, with phase scans for the surviving photons](figures/double-slit-storage.svg)

*The left panel assumes 98% survival per trip. The right panel conditions on successful retrieval after 100 trips. With equal losses alone, the surviving photons give a full phase swing. With independent record overlap 0.99 per trip, the swing shrinks to about 36.6% of its original size. These are model predictions.*

| Trips | Fraction retrieved, $\eta=0.98$ | Visibility with equal loss alone | Visibility with $g=0.99$ |
|---:|---:|---:|---:|
| 0 | 1.000 | 1.000 | 1.000 |
| 50 | 0.364 | 1.000 | 0.605 |
| 100 | 0.133 | 1.000 | 0.366 |

A further check is essential before attributing a fading pattern to environmental records. A fixed phase offset per trip simply moves the fringes. If that offset varies across trials, averaging can blur them. Record a phase reference and repeat the analysis after aligning the fringes. Also measure each arm's transmission separately. Even fully coherent beams with unequal intensities $I_A,I_B$ have maximum visibility $2\sqrt{I_AI_B}/(I_A+I_B)$.

I would finish by holding the total storage time fixed while changing the loop length. Shorter loops produce more reflections in the same time. If the loss of contrast follows the number of reflections, the mirrors or switching optics deserve attention. If it follows elapsed time, look for a source of phase noise acting throughout storage. That comparison gives your question about time a direct experimental test.

[Dialogue index](README.md)
