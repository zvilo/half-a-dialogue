# Experiments and Access to the Universe

*The Simplex Model of Learning — The Universe*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Where should the observation mechanism belong: inside the universe, inside the learner, or in the interaction between them?

**Claude:**

I'd put it in the interaction, on the edge $`(\mathcal{L},\mathcal{U})`$, with parts anchored at both ends.

**Why not purely inside the universe.** If observation were entirely part of $`\mathcal{U}`$, the learner would be a passive recipient, and we couldn't explain why different learners, with different instruments and questions, extract different information from the same universe. Observation depends on choices: what to measure, with what resolution, in which basis.

**Why not purely inside the learner.** If observation were entirely internal, it would be disconnected from reality, indistinguishable from imagination. An observation is constrained by the universe: you can't measure whatever you like.

**Why the interaction.** An observation is a *joint* event: the universe provides the physical process (photons hitting a detector), and the learner provides the setup and the interpretation (where the detector is, what counts as a click, how it's recorded). Formally, one can model an observation as a morphism that starts in $`\mathcal{U}`$ and ends in the learner's representation:
```math
\mathrm{obs}:\ \text{state of }\mathcal{U}\ \longrightarrow\ \text{record in }\mathcal{L},
```
which is not a morphism *within* either vertex but one that crosses the edge.

**Physics agrees.** In quantum mechanics, the "measurement problem" is precisely the difficulty of placing observation: the apparatus is physical (part of the universe) but defines which property is measured (a choice by the experimenter). Bohr insisted that the experimental arrangement is part of the description of the phenomenon, which is a statement that observation lives in the interaction.

**A refinement.** Parts of the mechanism do live at the ends: the sensor's physics belongs to $`\mathcal{U}`$; the recording and interpretation belong to $`\mathcal{L}`$; and the *design* of the apparatus usually comes from the discourse $`\mathcal{D}`$, from the accumulated knowledge of how to build instruments. So observation is best seen as a structure that touches all three vertices but is centered on the edge $`(\mathcal{L},\mathcal{U})`$.


## Prompt 2

**Zvi:** I'd like you to provide a running example with Thomas Young's double-slit experiment. First, I'd like you to explain where the experimental apparatus comes from: the universe, the learner, or the discourse.

**Claude:**

Good choice: the double-slit experiment touches all three vertices, so it makes a good running example.

**The experiment.** Thomas Young, in work presented around 1801–1803, passed light through two narrow slits and observed alternating bright and dark bands on a screen. He explained them as interference of waves, strong evidence against the then-dominant corpuscular theory of light associated with Newton. In the twentieth century, the same experiment with single electrons (Tonomura and colleagues, 1989) showed the interference pattern building up dot by dot, one particle at a time.

**Where the apparatus comes from**

*From the universe $`\mathcal{U}`$:* the physical components, the light source, the opaque card with slits and the screen, are material objects obeying physical laws. The phenomenon itself (diffraction and interference) belongs to the universe.

*From the discourse $`\mathcal{D}`$:* the *idea* of the apparatus. Young's design came from a theoretical question in the discourse of his time: is light a wave or a particle? His analogy with water waves, his knowledge of earlier work by Grimaldi and Huygens, and the conceptual framework of interference all come from the discourse. Without it, two slits in a card are just holes.

*From the learner $`\mathcal{L}`$:* the choices: slit width, separation, distance to the screen, what to observe. And the skill to build and align the setup. Young chose a geometry that made the fringes visible, with slit separation small enough relative to the wavelength.

**So the apparatus is a meeting point:** its matter is from $`\mathcal{U}`$, its design from $`\mathcal{D}`$, and its construction and adjustment from $`\mathcal{L}`$. In the model, this suggests an experimental apparatus is a structure that maps a question from the discourse, through a learner's construction, onto a physical arrangement in the universe. That's a 2-dimensional configuration, involving all three edges, which I'd say is exactly why experiments are so powerful for learning: they close the triangle.

![Pipeline of boxes: source, double slit, screen, learner sensing, with the first three marked as part of the universe.](fig/simplex-experiments-access-universe-p02-1.svg)

*Figure 1. Young's double-slit experiment in the book's model: the source, the apparatus and the detector belong to the universe, and the experiment acts as a morphism from a state to an observable record; only the record reaches the learner's sensing. Repetition turns single clicks into the interference pattern.*


## Prompt 3

**Zvi:** Should the experimental apparatus itself be modeled as an object, a morphism, or a larger diagram?

**Claude:**

It depends on the level of description, and all three are useful.

**As an object.** When we study the apparatus itself (design it, calibrate it, compare apparatuses), it's an object in $`X_0`$. *Double slit with separation $`d`$ and width $`a`$* is an object; changing $`d`$ is a morphism between apparatus objects. Engineering of instruments happens at this level.

**As a morphism.** When we use the apparatus, it acts as a transformation: from an input state (incoming light with wavelength $`\lambda`$) to an output (an intensity pattern on the screen):
```math
\mathcal{E}_{d,a}:\ \text{incoming wave}\ \longrightarrow\ \text{intensity pattern }I(x).
```
For small angles, the familiar result is
```math
I(x)\propto \cos^2\!\Big(\frac{\pi d x}{\lambda L}\Big)\,\mathrm{sinc}^2\!\Big(\frac{\pi a x}{\lambda L}\Big),
```
with $`L`$ the distance to the screen. This is the apparatus as a 1-simplex.

**As a larger diagram.** The interesting content of the double-slit experiment lies in comparisons:
- *Slit A only*, *slit B only* and *both slits*. The result with both slits is *not* the sum of the single-slit results; it contains an interference term. The experiment is a diagram comparing three morphisms, and its lesson is that a certain square does *not* commute: "open A" + "open B" ≠ "open both".
- *With and without which-path detection.* Adding a detector at the slits destroys the interference pattern. Again a comparison of two morphisms.

So the full experiment, as a source of knowledge, is a diagram (at least 2-dimensional) whose failure to commute is the discovery.

**Rule of thumb:** the apparatus is an object when you build it, a morphism when you use it, and a diagram when you learn from it.


## Prompt 4

**Zvi:** How can repeated experiments reveal composition or higher coherence?

**Claude:**

In two ways: repetition establishes that a morphism is well defined, and varied repetition tests whether diagrams commute.

**1. Repetition establishes the morphism.** A single run of an experiment produces one outcome, which could be noise. Repeating it under identical conditions shows whether the transformation is reproducible, a well-defined 1-simplex, or a distribution of outcomes (a stochastic morphism). In the single-electron double slit, one run gives one dot; thousands of runs reveal the pattern. The morphism "electron source → screen" is only visible through repetition.

**2. Varied repetition tests composition.** Suppose we can perform transformations $`f:A\to B`$ and $`g:B\to C`$ separately and also the direct process $`h:A\to C`$. Running $`f`$ then $`g`$ many times, and $`h`$ many times, and comparing the statistics tests whether $`h\simeq g\circ f`$, whether the triangle fills. In optics: passing light through two polarizers in sequence and comparing with a single polarizer at the combined angle tests composition. (It fails in an interesting way: two polarizers at $`0^\circ`$ and $`45^\circ`$ do not equal one polarizer at $`45^\circ`$, because intensities multiply by $`\cos^2`$ at each step: Malus's law.)

**3. Repetition in different orders tests commutativity.** Doing $`f`$ then $`g`$ versus $`g`$ then $`f`$ reveals whether operations commute. In quantum mechanics, measuring position then momentum differs from momentum then position: non-commutativity is discovered by repeated experiments in both orders.

**4. Higher coherence.** If several ways of combining three or more operations are tested, consistency among the comparisons is a higher-dimensional property. For example, path independence in a conservative force field: work around *any* closed loop is zero, which requires checking many loops. Consistency across many such checks is a coherence condition.

**5. Revealing hidden variables.** Sometimes repeated experiments show that composition depends on something not modeled, which tells the learner that the objects were described incompletely.

So repetition is how a learner moves from isolated observations (points) to transformations (edges) to composition laws (triangles) and beyond.


## Prompt 5

**Zvi:** Does the ergodic theorem allow us to overcome Heisenberg's uncertainty principle? Is this an illusion, or does this suggest that the ergodic theorem is wrong? How does the tension between these two principles manifest in the learning model?

**Claude:**

No, the ergodic theorem doesn't let us overcome the uncertainty principle, and there's no contradiction between them. They're statements about different things. Let me explain why, and then where a genuine tension does appear in the learning model.

**The ergodic theorem.** Birkhoff's ergodic theorem says that for a measure-preserving dynamical system that is ergodic, the time average of an observable along almost every trajectory equals its average over the whole phase space:
```math
\lim_{T\to\infty}\frac1T\int_0^T f(\phi_t x)\,dt=\int f\,d\mu .
```
It's about *averages over long times* in classical (or suitably defined) dynamics.

**The uncertainty principle.** For any quantum state, the standard deviations of position and momentum satisfy
```math
\sigma_x\,\sigma_p\ \ge\ \frac{\hbar}{2}.
```
This isn't a limit on measurement precision in general; it's a property of quantum states: there's no state in which both position and momentum are sharply defined.

**Why the ergodic theorem doesn't circumvent it**
1. **Averages aren't simultaneous values.** By repeating experiments or averaging over time, you can estimate the *mean* position and the *mean* momentum of an ensemble to any precision. That's allowed, and the uncertainty principle doesn't forbid it. What's forbidden is a single state with sharp values of both. Averaging improves your knowledge of the distribution, not the sharpness of the state.
2. **The quantum ergodic theorem exists and respects uncertainty.** Quantum ergodicity (Shnirelman, Colin de Verdière, Zelditch) concerns how eigenfunctions of chaotic systems spread uniformly in phase space. It's fully consistent with the uncertainty principle: phase space is effectively coarse-grained into cells of size about $`\hbar`$.
3. **Measurements disturb.** In the classical ergodic setting, observation doesn't change the trajectory. In quantum mechanics, measuring position along the way changes the subsequent momentum distribution, so you can't follow a single trajectory to compute its time average.

So it's not an illusion that averaging helps, but it helps with a different question.

**The tension in the learning model.** The real tension is between two kinds of access to the universe:
- *Ergodic access:* the learner learns the structure from long-run statistics, repeating experiments and averaging. This works when observation doesn't disturb the system.
- *Quantum access:* every observation is an intervention that changes what can be observed next. The order of observations matters, and some pairs of properties can't be jointly known.

In the model, the first corresponds to observations that are morphisms commuting with the system's dynamics; the second to observations that don't commute with one another. The learning model has to allow for non-commuting observations, which means the learner's reconstruction must include the *order* of experiments, not just their results.


## Prompt 6

**Zvi:** When we do a weak measurement and apply the result to the ergodic theorem, can it generate the illusion that the photon or the electron is a particle before reaching the photographic plate and maintaining the wave phenomena in the outcome of the experiment?

**Claude:**

Weak measurements are a real and interesting tool, but they don't show that the photon or electron is a particle with a definite path before reaching the plate. They can produce something that looks like particle trajectories, and the interpretation is debated.

**What a weak measurement is.** In a weak measurement (introduced by Aharonov, Albert and Vaidman in 1988), the coupling between the system and the measuring device is very weak, so each individual measurement disturbs the system very little, but also gives very little information. Averaging over many repetitions gives a "weak value". If one also post-selects, keeping only runs that end with a particular outcome, the weak values can be strange, even outside the range of normal eigenvalues.

**The experiment.** In 2011, Kocsis and colleagues (Steinberg's group in Toronto) measured the average momentum of single photons weakly at many positions in a two-slit interferometer, then post-selected on the final position. From these weak values they reconstructed "average trajectories" of photons. The trajectories looked smooth, didn't cross, and resembled the trajectories predicted by Bohmian mechanics. And the interference pattern remained, because the weak measurement didn't destroy it.

**What this shows and doesn't show**
- It shows that a well-defined average velocity field can be measured in the interferometer, consistent with quantum mechanics.
- It does **not** show that each individual photon follows one of those trajectories. The trajectories are averages over many photons, constructed from weak values. Individual photons aren't tracked.
- Whether these average trajectories are "real" depends on interpretation. Bohmians see support for actual trajectories; others see them as a statistical property of the quantum state (the probability current).

**The role of ergodicity.** If you assumed that each photon follows a trajectory and that the ensemble average equals a time average along one trajectory, you might read the reconstructed paths as individual particle paths. That would be an extra assumption, and in the quantum setting it's not justified by the ergodic theorem, which concerns classical measure-preserving dynamics.

So yes, weak measurement plus averaging can *generate the impression* of particle-like trajectories while preserving the wave pattern, but the impression is a statement about averages, not a proof of particle paths.


## Prompt 7

**Zvi:** According to the Feynman path integral, before measurement the trajectory of the particle is the average of all possible trajectories. But if we measure the particle before it reaches the photographic plate at the end of the experiment, we collapse its trajectory. If we repeat this many times in many places, can we use our measurement to reconstruct the path of the wave particle from the source to a photographic plate?

**Claude:**

There are two points in the premise I'd adjust, and then the answer becomes clearer, and quite interesting.

**On the path integral.** Feynman's path integral doesn't say that the particle's trajectory is the average of all trajectories. It says that the *amplitude* to go from source to detector is a sum over all paths, each contributing a complex phase $`e^{iS/\hbar}`$. There's no single trajectory in this picture, average or otherwise, and the interference pattern comes from the phases adding and cancelling.

**On collapse.** If you measure the particle *strongly* at an intermediate point, for example to learn which slit it went through, you do collapse its state, and the interference pattern disappears. Each such measurement gives you one position at one time, but the measurement changes what happens afterwards. So the collection of strong intermediate measurements describes a *different experiment*, one without interference, not the original one.

**Can many measurements reconstruct the path?**
- *With strong measurements:* you reconstruct paths of particles whose interference has been destroyed. You learn about the disturbed system, not the undisturbed one.
- *With weak measurements and post-selection:* yes, in the sense of the Kocsis experiment of 2011. Weakly measuring the momentum at many places, over many runs, and post-selecting on the final position on the screen, gives an average velocity field, and integrating it gives a family of average trajectories from the slits to the screen, while the interference pattern survives. That's the closest one can come to "reconstructing the path".

**What the reconstructed paths are.** They're streamlines of the probability current, an average property of the ensemble, and they match the trajectories of Bohmian mechanics. Whether any individual particle "really" moved along one of them is a question of interpretation that the experiment can't settle.

**In the learning model,** this is a fine example of how the method of access shapes the reconstruction: strong access yields one structure (particles with paths, no interference), weak access yields another (wave pattern with average flow lines). A careful learner records not only the results but the kind of observation that produced them.


## Prompt 8

**Zvi:** Can a correct observation lead to an incorrect structural reconstruction?

**Claude:**

Yes, often. A correct observation can be fitted into a wrong structure in several ways.

**1. Underdetermination.** Many structures are consistent with the same finite set of observations. The geocentric model with epicycles fitted the observed planetary positions correctly; the structure (Earth at the center) was wrong. Correct observations constrain but do not determine the structure. Quine and Duhem argued that, in principle, any finite body of evidence is compatible with multiple theories.

**2. Wrong composition.** A learner observes $`A\to B`$ and $`B\to C`$ correctly and concludes that the direct route $`A\to C`$ behaves like their composition. If the universe's composition is different, the conclusion is wrong. The polarizer example: two observations of single polarizers, correctly measured, don't tell you what happens with both in sequence unless you know how they compose.

**3. Correlation interpreted as causation.** Correctly observing that two variables move together, and reconstructing a causal morphism from one to the other, when in fact both depend on a third variable.

**4. Hidden variables in the setup.** The observation is correct for the conditions under which it was made, but the learner doesn't realize those conditions mattered. Galileo's observations of falling bodies were correct in air, but the general law requires idealizing away air resistance; a learner who includes the air's effect in the law has the wrong structure.

**5. Wrong level.** Observing correctly that a gas has a certain temperature and pressure, and building a structure where temperature is a substance flowing between bodies (the caloric theory) rather than a statistical property of molecular motion. The caloric theory got many predictions right.

**6. Overgeneralization from a sub-structure.** Correct observations in a restricted regime (low speeds) lead to a structure (Newtonian mechanics) that fails outside it.

So correct observations are necessary but not sufficient. That's why the learning model needs experiments designed to distinguish between structures, observations that one structure predicts and another forbids, and not only more observations of the same kind.


## Prompt 9

**Zvi:** How should simulations and textual descriptions differ from physical experiments in this framework?

**Claude:**

They should be treated as different kinds of access, with different epistemic status: a physical experiment probes the universe; a simulation probes a model; a textual description reports someone else's access.

**Physical experiment.** A morphism on the edge $`(\mathcal{L},\mathcal{U})`$: the learner sets up conditions and the universe responds. Its authority comes from the fact that the universe, not the learner, determines the outcome. It can surprise the learner in ways that contradict every model they hold.

**Simulation.** A computation that runs a model: it probes a *model* of the universe, the learner's or the discourse's, not the universe itself. In the framework it acts inside $`\mathcal{L}`$, or along $`(\mathcal{L},\mathcal{D})`$ if the model comes from the discourse. A simulation can reveal consequences of a model that the learner couldn't derive by hand (chaotic dynamics, emergent behavior), so it's genuinely informative about the *structure of the model*. But it can't reveal what the model leaves out. If the model is wrong, the simulation faithfully reproduces the error.

**Textual description.** A report of someone else's experiment or reasoning, in the discourse. It lives on the edge $`(\mathcal{L},\mathcal{D})`$, and its authority depends on the reliability of the source and the chain of transmission. An LLM's description of an experiment is a textual description at one further remove: a summary of descriptions, which can contain errors or fabrications.

**How they should differ in the model**
| | Probes | Can surprise the model? | Authority comes from |
|---|---|---|---|
| Physical experiment | $`\mathcal{U}`$ | Yes | The universe |
| Simulation | A model | Only by revealing the model's own consequences | Correctness of the model and code |
| Text | $`\mathcal{D}`$ | Only if the text reports something new | Reliability of the source |

**For learning,** these three complement each other. Text gives the learner the existing structure; simulation lets them explore its consequences cheaply; physical experiment tests it against reality. A learner who only reads and simulates, and never tests, remains inside the discourse, which is one of the risks of learning only with LLMs. In mathematics, the analogue of physical experiment is proof (or a computation that checks every case), because it gives an answer that doesn't depend on anyone's authority.
