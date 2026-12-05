# Free Fall and Watering

*Energy, Climate, and Life — Free Fall and Watering*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is Bernoulli's principle, and how is it related to the conservation of energy?

**ChatGPT:**

Follow a small volume of water from the hose to the top of the arc. It gains height. Where does the energy come from? Once the water is moving freely through air, the answer is largely its own kinetic energy. Inside the hose, pressure forces can also do work.

To see why pressure belongs in the energy balance, imagine pushing a volume $\Delta V$ through a pipe. A pressure $p$ on a face of area $A$ exerts force $pA$. The face moves through $\Delta V/A$, so the work is $p\Delta V$. The upstream pressure does positive work and the downstream pressure resists. Dividing the net work by the volume and accounting for changes in speed and height gives Bernoulli's equation,

$$
p+\tfrac12\rho v^2+\rho gy=\text{constant}
$$

along a streamline in steady, incompressible, inviscid flow with gravity and no intervening pump. Each term has units of joules per cubic metre.

For a slender free jet we approximate the pressure throughout each section by atmospheric pressure. That term then cancels between sections. The water can slow down as it rises even though its pressure stays practically unchanged.

## Prompt 2

**Zvi:** What is the continuity equation for an incompressible fluid?

**ChatGPT:**

Imagine drawing two rings around the stream, one near the nozzle and one farther along. In steady flow, every litre passing through the first ring must pass through the second, provided the rings enclose the same stream and no water escapes sideways. Otherwise water would accumulate between them.

The local statement of mass conservation is

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf v)=0.
$$

For constant density it reduces to $\nabla\cdot\mathbf v=0$. For our steady stream the volume per second crossing a section is $Q=\int_A\mathbf v\cdot\mathbf n\,dA=A\bar v_n$, where $\bar v_n$ is the average velocity component normal to the section.

Your opening riddle gives us $A_0=10\ \mathrm{cm^2}=0.001\ \mathrm{m^2}$. At 10 m/s the hose delivers **10 litres per second**. If a section farther on carries water at only 5 m/s, it must provide twice the area. The important detail is how we hold the ring. We turn it to face the oncoming water as the stream bends.

## Prompt 3

**Zvi:** Water leaves a hose at 10 m/s at an angle $\theta$. Neglecting air resistance, describe the trajectory of a small drop of water.

**ChatGPT:**

Put the origin at the hose outlet, measure $\theta$ upward from the horizontal and let $t$ be the time since this particular drop left the hose. With distances in metres and $g=9.81\ \mathrm{m/s^2}$, its coordinates are

$$
x=10t\cos\theta,\qquad y=10t\sin\theta-\tfrac12gt^2.
$$

Gravity changes only the vertical component of velocity. Eliminating time for a forward jet gives the parabola

$$
y=x\tan\theta-\frac{gx^2}{200\cos^2\theta}.
$$

At $60^\circ$ the drop moves horizontally at 5 m/s. After about 0.883 seconds it reaches the top, 4.41 m forward and 3.82 m above the outlet. It returns to outlet height at 8.83 m horizontally, assuming nothing intercepts it.

There is a subtle change of viewpoint here. A movie follows one drop through time. A photograph shows many parcels of different ages at once. If the hose delivers water steadily in the same direction, each parcel repeats the same journey. That is why a single drop's trajectory gives us the centreline in the photograph.

## Prompt 4

**Zvi:** How does the speed of the water change along the stream? Where is it smallest?

**ChatGPT:**

At the top the water is still travelling sideways. This is the easiest part of the puzzle to miss. The speed satisfies

$$
v^2=(10\cos\theta)^2+(10\sin\theta-gt)^2.
$$

The first square is constant. The second reaches zero at $t_*=10\sin\theta/g$, so for an upward, forward launch the minimum speed is **$10\cos\theta$ m/s** at the crest. At $60^\circ$ the water retains half its initial speed and a quarter of its initial kinetic energy.

Bernoulli gives an independent check. With equal pressure and the outlet at $y=0$, we have $v^2=100-2gy$. Thus two parcels at the same height on opposite sides of the arc have equal speeds. Their vertical velocities point in opposite directions. A speed measurement alone cannot tell you which side of the crest you are on.

## Prompt 5

**Zvi:** Using the continuity equation, where does the stream have its largest cross-sectional area? What is this area as a function of $\theta$?

**ChatGPT:**

The widest cross-section is **at the crest**. While the parcels slow down, the hose keeps sending the same volume every second. Combining the last two answers gives

$$
A(t)=\frac{A_0\,10}{v(t)},\qquad
A_{\max}=\frac{10}{\cos\theta}\ \mathrm{cm^2}
\quad(0\leq\theta<90^\circ).
$$

Here we use the slender, coherent jet approximation with nearly uniform speed across a section perpendicular to the flow.

| Angle | Minimum speed (m/s) | Maximum area (cm²) |
|---:|---:|---:|
| 0° | 10.00 | 10.00 |
| 30° | 8.66 | 11.55 |
| 45° | 7.07 | 14.14 |
| 60° | 5.00 | 20.00 |

At $60^\circ$ the area doubles. If the section stays circular, its diameter increases by a factor of $\sqrt{2}$, from about 3.57 to 5.05 cm. That's the quantity you could check with a photograph.

What about a vertical hose? The formula tends to infinity as the angle approaches $90^\circ$. At exactly vertical launch, rising and falling water share the same path and a single steadily moving tube cannot carry a finite flux through a point of zero speed. The divergence tells us where our description fails.

## Prompt 6

**Zvi:** What happens to the stream after its highest point? Why does a stream of water falling from a tap become narrower?

**ChatGPT:**

After the crest, gravity increases the downward component of velocity. At outlet height the stream recovers its original area. Below that it can become thinner than it was at the nozzle.

A tap gives us a particularly clean version of the descending branch. Measure distance $z$ down from a tap where the speed is $v_0>0$. Energy conservation gives $v^2=v_0^2+2gz$. Continuity and a circular section then give

$$
\frac{A(z)}{A_0}=\left(1+\frac{2gz}{v_0^2}\right)^{-1/2},
\qquad
\frac{d(z)}{d_0}=\left(1+\frac{2gz}{v_0^2}\right)^{-1/4}.
$$

For a tap running at 1 m/s, the speed doubles after a fall of $3/(2g)$ metres, about 15.3 cm. There the area has halved and the diameter is still 71% of its original value.

Imagine briefly colouring the water every hundredth of a second. The marks spread farther apart as the water falls. Each interval still contains the same volume, so it has to get thinner as it gets longer.

## Prompt 7

**Zvi:** Why does a stream of water eventually break into drops?

**ChatGPT:**

A perfectly smooth cylindrical jet can lower its surface energy by developing sufficiently long waves along its length. This is the **Plateau–Rayleigh instability**. Gravity can stretch the stream, but even a jet moving in negligible gravity can break up.

Try a little geometry. On a cylinder of radius $a$, introduce a ripple of small relative amplitude $\epsilon$ and wavelength $\lambda$, writing $k=2\pi/\lambda$. Choose

$$
r(z)=a\left[1+\epsilon\cos(kz)-\epsilon^2/4\right].
$$

Why subtract that last term? Squaring the radius and averaging over a wavelength shows that the volume stays unchanged through second order. Without the correction we would be comparing different amounts of water.

The surface area over one wavelength is $S=2\pi\int_0^\lambda r\sqrt{1+(dr/dz)^2}\,dz$. Expanding through second order gives

$$
\frac{S-S_0}{S_0}\simeq\frac{\epsilon^2}{4}\left[(ka)^2-1\right].
$$

For $\lambda>2\pi a$ this is negative. Surface tension favours the growth of such ripples. Water moves from necks into bulges, the necks thin and eventually pinch off. The calculation identifies the unstable wavelengths. Predicting the breakup distance also requires a growth rate, an initial disturbance and the time the jet spends in flight.

## Prompt 8

**Zvi:** Write a Python program that draws the stream and its cross-sectional area along the trajectory.

**ChatGPT:**

Here is a runnable version for the $60^\circ$ example. I used the same horizontal axis for both plots so you can read the cross-section directly below any point on the stream. The upper curve shows the centreline. At this scale the actual jet would be only a few centimetres thick across a journey of nearly nine metres.

![At 60 degrees the jet reaches 3.82 metres above the outlet at x = 4.41 metres. The area directly below peaks at 20 square centimetres and returns to 10.](figures/watering-jet.svg)

~~~python
import numpy as np
import matplotlib.pyplot as plt

angle = 60.0
if not 0 < angle < 90:
    raise ValueError("Choose an upward, forward launch.")
u, g, A0 = 10.0, 9.81, 10.0  # m/s, m/s², cm²
theta = np.deg2rad(angle)
vx, vy = u*np.cos(theta), u*np.sin(theta)
t = np.linspace(0, 2*vy/g, 501)
x = vx*t
y = vy*t - g*t**2/2
speed = np.hypot(vx, vy - g*t)
area = A0*u/speed

i = len(t)//2
assert np.argmax(area) == np.argmax(y) == i
assert np.isclose(area[i], A0/np.cos(theta))
assert np.allclose(area, area[::-1])
assert np.allclose(speed**2 + 2*g*y, u**2)

plt.rcParams.update({"svg.fonttype": "none", "font.size": 12})
fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8, 6),
                         layout="constrained")
for ax, values, label, color in [
    (axes[0], y, "Height (m)", "#075c87"),
    (axes[1], area, "Area (cm²)", "#994118")
]:
    ax.plot(x, values, lw=3, color=color)
    ax.axvline(x[i], color="0.5", ls="--", lw=1)
    ax.scatter(x[i], values[i], color=color, zorder=3)
    ax.set(ylabel=label, ylim=(0, 1.23*values[i]), xlim=(0, x[-1]))
    ax.annotate(f"{values[i]:.2f}", (x[i], values[i]),
                xytext=(0, 10), textcoords="offset points", ha="center")
axes[1].set_xlabel("Horizontal distance from hose (m)")
fig.savefig("watering-jet.svg")
plt.show()
~~~

The 501 samples include the exact midpoint in flight time. Change the angle to $30^\circ$. The range stays the same because $\sin(2\theta)$ is unchanged, but the peak area falls to 11.55 cm². Two jets can water the same spot while looking quite different on the way there.

## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would locate the decisive learning step between questions 4 and 5. Up to that point we could solve the problem while watching one drop. Then you asked for an area. A single drop's position and velocity do not specify how much water follows it.

**The learner $\mathcal L$.** Your questions shift attention from the path of a particle to the shape of a continuous stream. The distinction becomes visible when you ask what happens after the crest. Someone who can explain a narrowing tap using the same argument has transferred the idea to a new setting.

**The universe $\mathcal U$.** Our first model contains gravity, positions and velocities. We add volume flux to determine area. We then add surface energy to explain why the very object whose area we computed eventually disappears as a connected stream. Each extension answers a question the previous model left open.

**The discourse $\mathcal D$.** The word “stream” connects a photograph, a sequence of moving parcels and a mathematical tube of conserved flux. The paired plots let us check whether those representations agree. The vertical-launch exception forces us to say where the tube description stops working.

Here is how I would test the resulting understanding. Keep the angle and exit speed fixed but double the nozzle area. What changes in the figure? The upper curve stays in place. Every ordinate of the lower curve doubles. A learner who can explain both predictions has separated what determines the path from what determines the amount of water travelling along it.

[Dialogue index](README.md)
