# Free Fall and Watering

*Energy, Climate, and Life — Free Fall and Watering*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is Bernoulli's principle, and how is it related to the conservation of energy?

**Claude:**

**Bernoulli's principle.** Along a streamline in a steady flow of an ideal fluid (incompressible, no viscosity), the quantity
```math
P+\tfrac12\rho v^2+\rho g h
```
is constant. Here $`P`$ is the pressure, $`\rho`$ the density, $`v`$ the speed and $`h`$ the height.

**It is conservation of energy per unit volume.** Each term is an energy density:
- $`\frac12\rho v^2`$ is the kinetic energy per unit volume;
- $`\rho gh`$ is the gravitational potential energy per unit volume;
- $`P`$ is the work done by pressure forces, energy per unit volume "stored" in the pressure.

Follow a small parcel of fluid along a streamline. The work done on it by the pressure difference between its back and its front changes its kinetic plus potential energy. Since there is no friction (no viscosity), no energy is lost to heat. Bernoulli's equation is the energy balance for that parcel.

**Consequences:**
- where a pipe narrows, the fluid speeds up and its pressure drops (the Venturi effect);
- a tank drains through a hole at the speed of free fall, $`v=\sqrt{2gh}`$ (Torricelli's law);
- **in a free jet of water** in air, the pressure inside equals atmospheric pressure everywhere (ignoring surface tension). Bernoulli's equation then reduces to $`\frac12v^2+gh=\text{const}`$, exactly the energy conservation of a falling stone. This is the key to the question.

Daniel Bernoulli published the principle in *Hydrodynamica* (1738). The form we use today was written down by Euler.


## Prompt 2

**Zvi:** What is the continuity equation for an incompressible fluid?

**Claude:**

For an incompressible fluid, mass conservation says that **what flows in must flow out**.

**Local form.** The velocity field has zero divergence:
```math
\nabla\cdot\mathbf v=0.
```
In general, mass conservation reads $`\partial\rho/\partial t+\nabla\cdot(\rho\mathbf v)=0`$. If the density $`\rho`$ is constant, this reduces to $`\nabla\cdot\mathbf v=0`$.

**For a pipe, a stream tube, or a jet:**
```math
A_1v_1=A_2v_2=Q,
```
where $`A`$ is the cross-sectional area perpendicular to the flow, $`v`$ the (average) speed, and $`Q`$ the volume flow rate in m³/s. In a steady state the same volume per second must pass every cross-section. If the fluid is slower somewhere, the stream must be fatter there.

**For the hose in the question:** $`A_0=10`$ cm² and $`v_0=10`$ m/s, so
```math
Q=10^{-3}\ \text{m}^2\times10\ \text{m/s}=10^{-2}\ \text{m}^3/\text{s}=10\ \text{litres per second}.
```
(That is a very powerful garden hose: a radius of 1.8 cm. A typical one delivers about a quarter of that. But the physics is the same.)


## Prompt 3

**Zvi:** Water leaves a hose at 10 m/s at an angle $`\theta`$. Neglecting air resistance, describe the trajectory of a small drop of water.

**Claude:**

Each small drop moves like a **projectile** under gravity alone.

**Equations.** Start at the origin, with speed $`v_0=10`$ m/s at angle $`\theta`$:
```math
x(t)=v_0\cos\theta\;t,\qquad y(t)=v_0\sin\theta\;t-\tfrac12gt^2.
```
Eliminating $`t`$ gives a **parabola**:
```math
y=x\tan\theta-\frac{g\,x^2}{2v_0^2\cos^2\theta}.
```

**Key quantities** ($`g=9.81`$ m/s²):

| quantity | formula | at 45° |
|---|---|---|
| time to the top | $`v_0\sin\theta/g`$ | 0.72 s |
| maximum height | $`v_0^2\sin^2\theta/(2g)`$ | 2.55 m |
| range (back to launch height) | $`v_0^2\sin2\theta/g`$ | 10.2 m (the maximum possible) |

**The stream as a whole.** In a steady state, the stream is the set of positions of all the drops at one instant. Every drop follows the same parabola, launched at a different time. So the *shape* of the stream is the trajectory of one drop. That's why a water jet makes a parabola visible: it is a frozen picture of projectile motion.

![Four parabolas for 30, 45, 60 and 75 degrees with their highest points marked.](fig/life-free-fall-watering-p03-1.svg)

*Figure 1. Trajectories of a water drop leaving the hose at 10 m/s, with no air resistance: parabolas with range v₀² sin 2θ / g (largest at 45°, 10.2 m) and height v₀² sin²θ / 2g. Dots mark the tops.*


## Prompt 4

**Zvi:** How does the speed of the water change along the stream? Where is it smallest?

**Claude:**

**From energy conservation** (Bernoulli in the jet, where the pressure is atmospheric):
```math
v^2=v_0^2-2gy.
```
The speed depends only on the **height**, not on the angle or the position along the stream.

**From the components:**
- The horizontal velocity is constant: $`v_x=v_0\cos\theta`$.
- The vertical velocity decreases linearly: $`v_y=v_0\sin\theta-gt`$.

So
```math
v(t)=\sqrt{v_0^2\cos^2\theta+(v_0\sin\theta-gt)^2}.
```

**Where is it smallest?** At the **highest point** of the trajectory, where $`v_y=0`$ and only the horizontal component remains:
```math
v_{\min}=v_0\cos\theta.
```
At 45° that is 7.07 m/s; at 60°, 5.0 m/s. On the way down the speed increases again, and at the launch height it is back to 10 m/s, by symmetry.

![Left: U-shaped speed curves. Right: hump-shaped area curves peaking at the middle of the flight.](fig/life-free-fall-watering-p04-1.svg)

*Figure 2. Along the stream the speed falls to v₀ cos θ at the top and recovers by symmetry; by continuity (A v = constant) the cross-section grows to A₀ / cos θ at the top. Steep jets therefore swell much more (39 cm² at 75° for a 10 cm² nozzle).*


## Prompt 5

**Zvi:** Using the continuity equation, where does the stream have its largest cross-sectional area? What is this area as a function of $`\theta`$?

**Claude:**

**By continuity,** $`Av=A_0v_0`$, so
```math
A=A_0\frac{v_0}{v}.
```
The cross-section is largest where the speed is smallest, **at the top of the trajectory**:
```math
\boxed{A_{\max}=\frac{A_0}{\cos\theta}=\frac{10\ \text{cm}^2}{\cos\theta}.}
```

| angle $`\theta`$ | $`A_{\max}`$ |
|---|---|
| 0° (horizontal) | 10 cm² (no change at the launch point) |
| 30° | 11.5 cm² |
| 45° | 14.1 cm² |
| 60° | 20 cm² |
| 75° | 38.6 cm² |
| → 90° (vertical) | → ∞ |

**Two remarks.**
1. **The vertical limit is unphysical.** Pointing the hose straight up, the water stops at the top, with $`v=0`$, and continuity would demand an infinite area. In reality the water piles up, spreads sideways and falls back onto the rising column. The thin-jet model breaks down near a stagnation point.
2. **"Cross-section" means perpendicular to the flow.** At the top the flow is horizontal, so the cross-section is a vertical slice. The jet is fattest there, and it may also flatten, because surface tension and gravity act differently across it.

In the idealized model, the answer to the question is: **at the highest point, with area $`10/\cos\theta`$ cm².**

![Two bands shaped like parabolas, thicker near the top, for launch angles 45 and 75 degrees.](fig/life-free-fall-watering-p05-1.svg)

*Figure 3. Two jets drawn with their true cross-section, width exaggerated ten times: the radius grows by 1/√cos θ towards the top, where the water is slowest, and shrinks again as it falls.*


## Prompt 6

**Zvi:** What happens to the stream after its highest point? Why does a stream of water falling from a tap become narrower?

**Claude:**

**After the top,** the stream falls, accelerates, and **narrows** again: $`A=A_0v_0/v`$, with $`v`$ increasing as it descends. At the original height it has its original area of 10 cm² back. If it keeps falling below the hose (to the ground), it becomes **thinner than the hose**.

**The kitchen tap is the same physics, vertically.** Water leaves the tap with a small speed $`v_0`$. After falling a height $`h`$, its speed is $`v=\sqrt{v_0^2+2gh}`$, so the area and radius shrink:
```math
A(h)=A_0\frac{v_0}{\sqrt{v_0^2+2gh}},\qquad r(h)=r_0\left(1+\frac{2gh}{v_0^2}\right)^{-1/4}.
```

**Example.** A slow tap with $`v_0=0.5`$ m/s and $`r_0=4`$ mm. After 10 cm of fall the speed is 1.5 m/s and the radius has dropped to 2.3 mm. After 30 cm it is 1.8 mm.

You can turn this into a measurement: from the narrowing of the stream you can determine the flow rate without a bucket.

![Left: three decreasing radius curves. Right: a hump-shaped growth-rate curve peaking near kR 0.7.](fig/life-free-fall-watering-p06-1.svg)

*Figure 4. Left: below a tap the water accelerates, so by continuity the radius shrinks as (1 + 2gh/v₀²)^(−1/4). Right: surface tension makes a thin jet unstable to ripples longer than its circumference; the fastest-growing ripple has a wavelength of about 9 radii, which sets the size of the drops (relevant to prompt 7).*


## Prompt 7

**Zvi:** Why does a stream of water eventually break into drops?

**Claude:**

**Surface tension.** A long cylinder of liquid is not the shape of least surface area for its volume: a row of spheres has less. Any small ripple in the radius grows if its wavelength is long enough. This is the **Plateau–Rayleigh instability**.

**The physics.** In a necked-down region the surface curves more strongly around the jet. The pressure inside, by Laplace's law $`\Delta P\approx\sigma/r`$, is therefore **higher** there. This higher pressure pushes liquid out of the neck into the bulges, which makes the neck even thinner. The neck pinches off and drops form.

**Rayleigh's results** (1878), for an ideal (inviscid) jet of radius $`r`$:
- Ripples with wavelength $`\lambda>2\pi r`$ are unstable. Plateau found this experimentally.
- The fastest-growing wavelength is $`\lambda^*\approx9.02\,r`$, so the drops have a diameter of about $`3.8\,r`$.
- The growth time scale is the capillary time $`\tau\sim\sqrt{\rho r^3/\sigma}`$.

**Numbers:**
- **A tap stream**, $`r\approx2`$ mm: $`\tau\approx\sqrt{1000\times(0.002)^3/0.072}\approx0.01`$ s. It breaks up within about 0.1 s, a few tens of centimetres below the tap. That matches what you see.
- **The question's hose**, $`r\approx1.8`$ cm: $`\tau\approx0.3`$ s. Pure capillary break-up would take several seconds, longer than the flight time of about 1.4 s. So capillarity alone wouldn't break this stream in flight.
- In practice, **air resistance and turbulence** break a fast garden-hose stream. The aerodynamic Weber number $`\rho_{\text{air}}v^2r/\sigma\approx30`$ is large, so air drag tears the surface into drops, and turbulence in the hose seeds large disturbances.

That's why a fast hose stream turns into spray, while a gentle stream stays smooth for a while. The idealized model of Q5 ignores all of this.


## Prompt 8

**Zvi:** Write a Python program that draws the stream and its cross-sectional area along the trajectory.

**Claude:**

Here is a program that draws the streams for several angles. The width is drawn proportional to the true radius, exaggerated ten times so it is visible. A second panel plots the cross-sectional area along the trajectory.

```python
"""A water stream from a hose: trajectory, speed, and cross-sectional area.
Ideal model: no air resistance, steady flow, thin jet (A*v = const along the jet)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

g, v0, A0 = 9.81, 10.0, 10.0          # m/s^2, m/s, cm^2

def stream(theta_deg, n=400):
    th = np.radians(theta_deg)
    T = 2 * v0 * np.sin(th) / g         # time to return to the launch height
    t = np.linspace(0, T, n)
    x = v0 * np.cos(th) * t
    y = v0 * np.sin(th) * t - 0.5 * g * t**2
    v = np.sqrt((v0*np.cos(th))**2 + (v0*np.sin(th) - g*t)**2)
    A = A0 * v0 / v                     # continuity: A v = A0 v0
    return x, y, v, A

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7))
for th in (30, 45, 60, 75):
    x, y, v, A = stream(th)
    r = np.sqrt(A / np.pi) / 100        # radius in metres (cm^2 -> m)
    # draw the jet as a band of half-width r (exaggerated x10) around the centre line
    vx, vy = np.gradient(x), np.gradient(y)
    nx, ny = -vy / np.hypot(vx, vy), vx / np.hypot(vx, vy)
    k = 10
    ax1.fill(np.r_[x + k*r*nx, (x - k*r*nx)[::-1]], np.r_[y + k*r*ny, (y - k*r*ny)[::-1]],
             alpha=0.5, label=f"{th} deg")
    ax2.plot(x / x[-1], A, label=f"{th} deg: max {A.max():.1f} cm$^2$ (= 10/cos)")
    print(f"theta = {th}: top at x = {x[np.argmax(y)]:.2f} m, y = {y.max():.2f} m; "
          f"min speed {v.min():.2f} m/s; max area {A.max():.2f} cm^2; 10/cos = {A0/np.cos(np.radians(th)):.2f}")
ax1.set_aspect("equal"); ax1.set_xlabel("x (m)"); ax1.set_ylabel("y (m)")
ax1.set_title("Water streams (width exaggerated 10x)"); ax1.legend(fontsize=8)
ax2.set_xlabel("fraction of horizontal range"); ax2.set_ylabel("cross-section (cm$^2$)")
ax2.legend(fontsize=8); plt.tight_layout(); plt.savefig("stream.png", dpi=130)
```

**Output:**
```
theta = 30: top at x = 4.43 m, y = 1.27 m; min speed 8.66 m/s; max area 11.55 cm^2; 10/cos = 11.55
theta = 45: top at x = 5.08 m, y = 2.55 m; min speed 7.07 m/s; max area 14.14 cm^2; 10/cos = 14.14
theta = 60: top at x = 4.43 m, y = 3.82 m; min speed 5.00 m/s; max area 20.00 cm^2; 10/cos = 20.00
theta = 75: top at x = 2.54 m, y = 4.76 m; min speed 2.59 m/s; max area 38.64 cm^2; 10/cos = 38.64
```

The numerical maxima agree with the formula $`A_{\max}=10/\cos\theta`$. The plot shows a symmetric bulge at the top of each parabola, sharper for steeper angles. Notice that 30° and 60° have the same range (4.43 m to the top, 8.83 m in total), as expected from $`\sin2\theta`$, but very different bulges.


## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

**Universe $`\mathcal U`$.** Two conservation laws:
- energy: Bernoulli, which reduces to $`v^2=v_0^2-2gy`$ in a free jet;
- mass: continuity, $`Av=\text{const}`$.

Together they give the answer: the jet is widest at the top, $`A=A_0/\cos\theta`$. The model also has limits:
- stagnation for a vertical jet;
- the Plateau–Rayleigh instability and aerodynamic break-up;
- air resistance, which would make the trajectory asymmetric.

**Discourse $`\mathcal D`$.** Bernoulli's principle is one of the most misused ideas in popular science. The classic example is the incorrect "equal transit time" explanation of aircraft lift. Here it was used correctly: inside a free jet the pressure is constant, so Bernoulli is just energy conservation. Recognising when Bernoulli applies (steady, inviscid flow along a streamline) is part of the discourse an educated learner should master.

**Learner $`\mathcal L`$.** The prompts built the solution from principles (Q1–Q2) to kinematics (Q3–Q4) to the answer (Q5). They then tested it against everyday experience (Q6, the tap) and against physical limits (Q7, drops). The program (Q8) verified the formula numerically. This is a complete cycle: principle → model → prediction → everyday verification → limits → computation.

**Dynamics.** The strongest moment is Q6. Connecting the abstract result (area grows where speed falls) to a kitchen observation (the tap stream narrows as it falls) gives the learner a way to *check* the model with their own eyes. It also turns the model into a measuring device: the flow rate can be read off the narrowing.

**What's missing.**
- Air resistance would shorten and steepen the descending branch and break the symmetry of the bulge.
- The learner did not ask about the vertical limit ($`\theta\to90^\circ`$), where the model fails dramatically.
- A real experiment with a camera and a ruler would test $`A=A_0/\cos\theta`$ directly, and probably reveal where turbulence and break-up take over.
