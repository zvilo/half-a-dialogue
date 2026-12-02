# Double-Slit Experiment

*Probability — Double-Slit Experiment*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the double-slit experiment?

**Claude:**

The double-slit experiment is the cleanest demonstration that quantum objects behave neither like classical particles nor like classical waves. Feynman called it the phenomenon that "has in it the heart of quantum mechanics".

**Setup.** A source sends light (or electrons, neutrons, atoms, even large molecules) toward a barrier with two narrow, closely spaced slits. A screen behind the barrier records where things arrive.

**What you see:**
1. **One slit open:** a single broad bump behind the slit.
2. **Both slits open, with waves (Young, 1801–1804):** an **interference pattern** of bright and dark fringes. Bright fringes appear where the path difference is a whole number of wavelengths, $`d\sin\theta=n\lambda`$; dark fringes where it is a half-integer number.
3. **Both slits open, one quantum at a time:** each photon or electron arrives at a **single point**, like a particle. But after many arrivals the dots build up the **same interference pattern** (Tonomura et al. 1989 did this with single electrons). Each quantum interferes with itself.
4. **Find out which slit it went through:** put a detector at the slits, or mark the paths, for example with orthogonal polarisations. **The interference disappears**, and you get the sum of two single-slit bumps.

**Quantum description.** The state after the slits is a superposition $`|\psi\rangle=\frac{1}{\sqrt2}(|1\rangle+|2\rangle)`$, so the arrival probability is
```math
P(x)=\tfrac12|\psi_1(x)+\psi_2(x)|^2=\tfrac12|\psi_1|^2+\tfrac12|\psi_2|^2+\mathrm{Re}\big(\psi_1^*\psi_2\big).
```
The last term is the interference term. Probability amplitudes add, not probabilities. If the paths become entangled with a detector, $`|1\rangle|D_1\rangle+|2\rangle|D_2\rangle`$ with $`\langle D_1|D_2\rangle=0`$, the cross term is multiplied by $`\langle D_1|D_2\rangle`$ and vanishes.

**Complementarity, quantified.** Fringe visibility $`V`$ and which-path distinguishability $`D`$ obey $`V^2+D^2\le1`$ (Englert 1996). This is Bohr's complementarity made precise: partial path information gives partial fringes. Delayed-choice and quantum-eraser experiments (Wheeler; Kim et al. 2000; Jacques et al. 2007) show that what matters is whether the information is *available*, not when you decide to look.

![Three intensity curves: full-contrast fringes, half-contrast fringes, and a smooth envelope without fringes.](fig/prob-double-slit-experiment-p01-1.svg)

*Figure 1. Two-slit intensity in the far field: fringes cos²(πdy/λL) under the single-slit envelope. Any record of which slit the photon used, by a detector or by entanglement with the environment, mixes in the fringe-free sum of the two single-slit patterns and lowers the visibility.*


## Prompt 2

**Zvi:** I'd like to add mirrors to the experiment so that the photon may be trapped in an infinite loop. Can you suggest such an experiment?

**Claude:**

Here is a concrete proposal, plus two realistic variants. First, the main constraint: **no mirror is perfect**. With reflectivity $`R`$ the photon survives $`n`$ bounces with probability $`R^n`$. The best dielectric mirrors have losses of a few parts per million, which allows roughly $`10^5`$–$`10^6`$ bounces. "Infinite" means "as long as the photon survives", and the interesting question is what happens to interference as storage time grows.

**Proposal A: a self-imaging cavity around the double slit (optical).**
1. **Source:** heralded single photons from spontaneous parametric down-conversion. Detecting the twin photon tells you a single photon is on its way.
2. **Slits:** an ordinary double slit (or two apertures) in the photon's path.
3. **Storage:** a **degenerate, self-imaging cavity**, such as a confocal or 4f imaging ring, that re-images the slit plane onto itself after each round trip. The *two-slit spatial superposition* is preserved bounce after bounce. Both "slits" share the same mirrors, so mirror vibrations act almost identically on both paths, and common-mode phase noise cancels.
4. **Switching:** a Pockels cell plus a polarising beam splitter switches the photon *into* the cavity, keeps it for $`N`$ round trips (by rotating its polarisation), and then switches it *out*. The heralding signal tells you when to trigger.
5. **Detection:** let the released photon propagate to a camera in the far field and accumulate many runs for each $`N`$.
6. **Measurement:** plot fringe visibility $`V(N)`$ and survival probability against storage time.

**Proposal B: Mach–Zehnder with two storage loops.** Replace the slits by a beam splitter (BS1). Each arm contains its own fibre loop or free-space ring with a Pockels-cell switch, and both are released after the same $`N`$ round trips into BS2. This is simpler to analyse, but the two loops must be phase-stabilised against each other: their *relative* path length must stay stable to a fraction of a wavelength for the whole storage time.

**Proposal C: microwave photon boxes (already realised in spirit).**
- Haroche's group stored microwave photons in superconducting cavities with lifetimes of about $`0.13`$ s. That is over a billion bounces, roughly the distance around the Earth's equator.
- In circuit QED, Wang et al. (2016) prepared a field "living in two boxes", a superposition shared between two long-lived cavities, and verified its coherence over time.

This is the closest existing experiment to a photon "trapped in a loop" while staying in a superposition.

**What to measure.** Survival probability $`P_s(N)\approx(R\,T_{\text{PC}})^{N}`$, where $`T_{\text{PC}}`$ is the Pockels-cell transmission, and visibility $`V(N)`$ of the surviving photons. Separating these two is the whole point: *losing photons* is not the same as *losing interference*.


## Prompt 3

**Zvi:** Does the wave–particle duality of photons disappear slowly over time when the photons are trapped between the mirrors?

**Claude:**

In standard quantum mechanics, **no: wave–particle duality is not a property that wears out**. A photon that survives storage in a perfect, isolated cavity for any length of time still interferes perfectly. Free evolution is unitary, and unitary evolution preserves superpositions; it only shifts phases in a known way.

**What does fade in a real experiment, and why:**
1. **Photon loss.** Each bounce absorbs or transmits the photon with probability $`1-R`$. The *number* of surviving photons decays like $`R^N`$. This is the photon disappearing, not its wave nature: the survivors still interfere. Visibility is computed on the photons you detect.
2. **Dephasing (phase noise).** If the relative phase $`\phi`$ between the two paths drifts randomly (mirror vibrations, thermal path-length changes), the fringes wash out:
   ```math
   V(t)=\big|\mathbb E\,e^{i\phi(t)}\big|,\qquad\text{e.g. } V(t)=e^{-Dt}\ \text{for phase diffusion with rate }D .
   ```
   This looks like "duality fading slowly". But it is the *averaging over many runs* that destroys the fringes; each photon still interferes, only with a different phase. Proposal A was designed to cancel most of this.
3. **Decoherence (which-path information leaking out).** Every reflection gives the mirror a momentum kick of about $`2\hbar k`$. If the mirrors in the two paths are different objects, their recoil states become entangled with the path. The fringes are multiplied by the overlap $`\langle M_1|M_2\rangle`$, which shrinks with the number of bounces. This is genuine loss of coherence. For macroscopic mirrors the overlap per kick is extremely close to 1, but it accumulates. Marshall, Simon, Penrose and Bouwmeester (2003) proposed using this to put a *mirror* in a superposition.

**Progressive decoherence has been watched.** Brune et al. (1996) prepared a superposition of two coherent field states in a cavity and watched the coherence decay at a rate proportional to the "distance" between the components. A small superposition lives long; a "large" one decoheres fast. For a single photon split between two modes, the decoherence rate is set by the photon loss rate, because a lost photon carries away the which-path information.

**Beyond standard quantum mechanics.** Objective-collapse models (GRW/CSL; the Diósi–Penrose gravitational collapse) predict a spontaneous loss of superposition. But the rate depends on the *mass* displaced between the branches. For a photon the predicted collapse time is astronomically long. So a photon-storage experiment is a test of decoherence engineering, not of collapse models. Collapse models are tested with massive molecules, nanoparticles and mirrors.

**Summary.** Over time you lose photons and you lose phase stability. Wave–particle duality, the ability of each surviving photon to interfere, does not decay on its own. If you see fringes fade, the right question is where the which-path information or phase noise came from. That is exactly what such an experiment would let you measure.
