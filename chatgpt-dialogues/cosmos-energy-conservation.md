# Energy Conservation

*Dark Matter and Dark Energy — Energy Conservation*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is a conservative field? State the conditions in terms of the curl and the potential.

**ChatGPT:**

Imagine carrying a test mass up a mountain by one trail and bringing it down by another. If gravity does exactly zero net work on every such round trip, we call the force field **conservative**. Friction can still make the walk exhausting.

For a continuous, time-independent force on a connected open region, zero circulation around every closed path is equivalent to path independence. To see why, follow one path from $A$ to $B$ and return along the reverse of the other. The circulation is the difference between the two outward works. This also gives a way to build the potential energy. Choose a reference point $A$ and define

$$
U(B)=U(A)-\int_A^B\mathbf F\cdot d\mathbf r.
$$

Path independence makes this a single-valued function, and moving the endpoint a short distance gives $\mathbf F=-\nabla U$.

For a continuously differentiable field this implies $\nabla\times\mathbf F=0$. The converse holds on a simply connected domain. The qualification matters. Away from the $z$-axis, $(-y,x,0)/(x^2+y^2)$ has zero curl, yet on the unit circle around that axis it is a unit tangent vector. Its circulation is $2\pi$. A local derivative test missed a global obstruction.

## Prompt 2

**Zvi:** Is the gravitational field of two fixed masses conservative?

**ChatGPT:**

Yes. Put the masses $M_1,M_2$ at positions $\mathbf r_1,\mathbf r_2$. With zero potential at infinity, their combined gravitational potential **per unit test mass** is

$$
\Phi(\mathbf r)=-G\left(\frac{M_1}{|\mathbf r-\mathbf r_1|}
+\frac{M_2}{|\mathbf r-\mathbf r_2|}\right).
$$

Differentiate each term. The resulting acceleration is

$$
\mathbf g=-\nabla\Phi
=-G\sum_{i=1}^2 M_i\frac{\mathbf r-\mathbf r_i}{|\mathbf r-\mathbf r_i|^3}.
$$

We have an explicit single-valued potential everywhere except at the two sources. For a body of mass $m$, gravity therefore does work $m[\Phi(A)-\Phi(B)]$ along any admissible path between the endpoints.

Here is the feature I would keep an eye on. For equal masses $M$ at distances $R$ on opposite sides of the origin, the accelerations there cancel. The potentials add to $-2GM/R$. The force tells you the **slope** at the midpoint. It tells you nothing by itself about the height of that midpoint relative to infinity.

## Prompt 3

**Zvi:** Now the masses move apart according to $x_1=-2^{t}$ and $x_2=2^{t}$. What is the gravitational potential energy at $x=0$ of a body with mass $m$ at time $t$? Is the field still conservative?

**ChatGPT:**

Write $R(t)=R_0\,2^{t/\tau}$, where $\tau$ is the doubling time. Your units set $R_0=\tau=1$. Both distances from the origin are $R(t)$, even if the two source masses differ. Hence

$$
U(0,t)=-\frac{Gm(M_1+M_2)}{R_0}\,2^{-t/\tau}.
$$

After one doubling the potential energy is half as negative. Eventually it approaches zero from below. We are using instantaneous Newtonian gravity, so the exponential motion is a prescribed mathematical example with no claim of relativistic validity at late times.

**Freeze the clock** and the field still has a spatial potential. **Let the clock run** and a round trip can yield nonzero work. For example, move from the midpoint to a transverse distance $b$ while the sources are held at separation $2R$. The required quasistatic work against gravity is

$$
Gm(M_1+M_2)\left(\frac1R-\frac1{\sqrt{R^2+b^2}}\right).
$$

Wait there while the sources recede, then reverse the trip at the larger separation. You recover less than you spent because the expression decreases with $R$. These paused journeys illustrate the limit of rapid outward and return legs compared with the doubling time. A curl measurement at any one instant cannot detect this difference.

## Prompt 4

**Zvi:** Is the energy of a body that stays at $x=0$ conserved? If not, where does the energy go?

**ChatGPT:**

For equal source masses a body placed exactly at rest at the origin stays there by symmetry. For unequal masses you would need a support. In either case the body has zero velocity, so its kinetic energy stays zero. Yet with $C=Gm(M_1+M_2)/R_0$ its assigned mechanical energy changes from $-C$ to $-C/2$ in one doubling. **It gains $C/2$.** Asking where the energy went has the sign backwards.

![The midpoint force stays zero while the interaction energy rises from minus C to minus C over eight in three doubling times.](figures/midpoint-energy.svg)

*Equal sources. Each dot marks another doubling of the distance. The dashed line marks zero interaction energy. The net force vanishes everywhere along this history.*

Who paid for the increase? Each receding source feels an inward pull from the central body. The work against those two pulls alone is

$$
\int_{R_0}^{2R_0}\frac{Gm(M_1+M_2)}{R^2}\,dR=\frac C2.
$$

That is exactly the increase we calculated. The energy belongs to the **interactions**. No force did work on the stationary central body. An external drive enforcing the trajectories must also account for the sources’ changing kinetic energies and their mutual attraction. If you let the sources coast freely instead, their kinetic energy can pay for separation, but the prescribed exponential trajectory generally disappears.

## Prompt 5

**Zvi:** Noether's theorem connects the conservation of energy with symmetry under time translation. Which symmetry is broken in our example?

**ChatGPT:**

The broken symmetry is the freedom to delay the test body's entire experiment while leaving the prescribed source schedule unchanged. Start a doubling time later and the sources are twice as far away. Even the force at a generic off-center point has changed.

For $L=\tfrac12m|\dot{\mathbf r}|^2-U(\mathbf r,t)$, the equation of motion gives

$$
\frac{d}{dt}(K+U)
=\dot{\mathbf r}\cdot(m\ddot{\mathbf r}+\nabla U)+\frac{\partial U}{\partial t}
=\frac{\partial U}{\partial t}.
$$

At the midpoint this is $(\ln 2)C\,2^{-t/\tau}/\tau>0$, just as the work calculation requires.

There is a subtle trap here. Adding a function of time alone to $U$ changes the assigned energy without changing any force. You could even choose the midpoint as zero at every instant. But the potential **difference** between the midpoint and the transverse point in your previous experiment changes too. No choice of zero can erase that.

If we include the sources and a drive governed by autonomous equations, a common time shift of the whole history can again be a symmetry. Noether’s theorem asks which system we have included in the action.

## Prompt 6

**Zvi:** Is energy conserved in an expanding universe? What happens to the energy of a photon whose wavelength is stretched by the expansion?

**ChatGPT:**

A photon emitted with energy 4 eV will be measured at 2 eV if the cosmic scale factor doubles along its journey, assuming emitter and receiver follow the cosmic expansion and we neglect local perturbations. Both measurements are meaningful. There need be no object that received the other 2 eV.

To see the stretching, follow two neighboring wave crests over the same comoving distance. For each crest the integral of $c\,dt/a(t)$ between departure and arrival is the same. Subtract the integrals for successive crests. To first order in the wave period,

$$
\frac{\Delta t_{\rm obs}}{a_{\rm obs}}
=\frac{\Delta t_{\rm em}}{a_{\rm em}},
\qquad
\frac{E_{\rm obs}}{E_{\rm em}}
=\frac{a_{\rm em}}{a_{\rm obs}},
$$

because $E=h/\Delta t$ for a locally measured period. Each observer measures light moving at $c$.

The Newtonian example tempts us to look for the motor driving expansion. That analogy ends here. In general relativity the geometry itself evolves. A generic expanding cosmology lacks the time symmetry that would define a common conserved energy for these measurements. Local interactions still conserve energy and momentum, including the eventual absorption of the photon.

## Prompt 7

**Zvi:** If the density of dark energy stays constant while the universe expands, where does the additional energy come from?

**ChatGPT:**

Take an imaginary region whose boundary follows the mean cosmic flow. Its physical volume $V$ grows as $a^3$. For a homogeneous, separately conserved perfect fluid with energy density $\epsilon$ and pressure $p$, local conservation gives

$$
d(\epsilon V)=-p\,dV.
$$

If $\epsilon$ stays constant during expansion, the left side is $\epsilon\,dV$. Thus $p=-\epsilon$. This is precisely the pressure of vacuum energy. The increase inside the growing region is what the negative pressure term predicts. The equation describes a balance without identifying an external reservoir.

Let's double the scale factor and compare three components in that same region. Each row uses its own initial energy as one unit.

| Component | Pressure | Final density / initial density | Final energy / initial energy |
|---|---|---:|---:|
| Cold matter, negligible pressure | $0$ | $1/8$ | $1$ |
| Radiation | $\epsilon/3$ | $1/16$ | $1/2$ |
| Vacuum energy | $-\epsilon$ | $1$ | $8$ |

Could the redshifted photons be paying for the vacuum energy? Try starting with one joule of each. Radiation loses half a joule while the vacuum gains seven. The same conservation equation accounts for both changes without any exchange between the components. The conclusion depends on the constant-density assumption. An evolving dark-energy model requires its own equation of state and any coupling terms.

## Prompt 8

**Zvi:** How is the law of conservation of energy formulated in general relativity?

**ChatGPT:**

The local law is

$$
\nabla_\mu T^{\mu\nu}=0.
$$

Here $T^{\mu\nu}$ includes the combined stress, energy density and momentum flow of matter and nongravitational fields. The covariant derivative takes account of how the local coordinate basis changes. In a freely falling frame at a point the connection vanishes there, leaving the familiar local balance equations. Einstein’s equation with constant cosmological constant implies this law through the contracted Bianchi identity.

We can now derive the formula I used above. Set $c=1$, take $u^\mu u_\mu=-1$, and write the perfect-fluid tensor as

$$
T^{\mu\nu}=(\epsilon+p)u^\mu u^\nu+p g^{\mu\nu}.
$$

Contract the conservation law with $u_\nu$. Differentiating the fixed norm gives $u_\nu\nabla_\mu u^\nu=0$, so the result reduces to

$$
\dot\epsilon+(\epsilon+p)\nabla_\mu u^\mu=0.
$$

The dot means differentiation along the fluid flow. In a homogeneous expanding universe, $\nabla_\mu u^\mu=3\dot a/a=\dot V/V$. Multiplication by $V$ gives exactly $d(\epsilon V)=-p\,dV$.

What extra ingredient produces a conserved energy? A timelike Killing vector $\xi$ represents a time symmetry of the geometry. With $J^\mu=T^{\mu\nu}\xi_\nu$, symmetry of $T$ gives

$$
\nabla_\mu J^\mu
=\tfrac12 T^{\mu\nu}(\nabla_\mu\xi_\nu+\nabla_\nu\xi_\mu)=0.
$$

The flux integral across spatial slices is then conserved when there is no leakage through the sides and the integrals exist. Other constructions, such as ADM energy for asymptotically flat systems, use boundary conditions and include gravity. Neither construction automatically supplies a total energy for an arbitrary expanding universe.

## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would put the turning point at your fourth question. You deliberately chose a body that never moves. That eliminates the familiar explanation “the potential energy became kinetic energy” and forces us to say what carries the energy.

| Stage | Learner $\mathcal L$ | Universe $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| 1–2 | Tests path independence | Static Newtonian sources | Two paths and a scalar potential |
| 3–5 | Separates zero force from constant energy | Moving sources, then their drive | A stationary probe, a work integral and a time shift |
| 6–8 | Questions whether a global comparison is available | Evolving geometry and local observers | Two wave crests, a comoving volume and a conserved current |

The important change in $\mathcal L$ is a new question the learner can ask independently, **“Which comparison does the symmetry allow me to make?”** The change in $\mathcal U$ is equally consequential. Adding the drive enlarges a Newtonian system. Moving to cosmology changes what it even means to compare energies at distant events. In $\mathcal D$, your repeated question about where the energy goes exposes the limit of the earlier explanation.

I would test transfer by asking you to replace the expanding universe with a static gravitational field and send light upward. Can two stationary observers measure different photon energies even when a conserved energy exists? Yes. Their clocks run at different rates relative to the common symmetry time. The conserved quantity is $-p_\mu\xi^\mu$ for photon four-momentum $p^\mu$, while each observer measures $-p_\mu u^\mu$ with a locally normalized velocity. Recognizing that distinction would show that the learner can now separate **what a clock measures** from **what a symmetry preserves**.

[Dialogue index](README.md)
