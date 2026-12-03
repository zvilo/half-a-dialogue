# Mathematical Pendulum

*Approximation — Mathematical Pendulum*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you define the harmonic oscillator?

**ChatGPT:**

Displace a mass from equilibrium by $x$ and let the restoring force be $-kx$, with $k>0$. Newton's equation is $m\ddot x=-kx$. The minus sign directs the force back toward equilibrium, and doubling the displacement doubles the acceleration. With $\omega=\sqrt{k/m}$, initial displacement $x_0$ and initial velocity $v_0$, the solution is
$$
x(t)=x_0\cos(\omega t)+\frac{v_0}{\omega}\sin(\omega t).
$$
Its period $2\pi/\omega$ is independent of amplitude. Multiplication of the equation by $\dot x$ shows that $m\dot x^2/2+kx^2/2$ is constant. In the plane with coordinates $(x,\dot x/\omega)$, this energy equation describes a circle. The oscillator is the projection of uniform motion around that circle.

## Prompt 2

**Zvi:** Can you explain the connection between your answer and Morse functions?

**ChatGPT:**

A Morse function has a nonsingular Hessian at each critical point. Take the potential energy $V$ as that function. Near a nondegenerate minimum $q_0$ in one dimension, put $x=q-q_0$. Taylor expansion gives $V(q_0+x)=V(q_0)+V''(q_0)x^2/2+O(x^3)$ for a smooth potential. Thus the stiffness of the linearized oscillator is exactly the curvature $V''(q_0)$. At a nondegenerate maximum the sign reverses and the linearized motion grows or decays exponentially.

Morse's lemma goes further. A smooth local change of coordinates puts the potential exactly into a signed quadratic form. Why then do we still encounter nonlinear oscillators? Under $q=q(u)$ the kinetic energy becomes $m(q'(u))^2\dot u^2/2$. Even when the potential is quadratic in $u$, the effective inertia can depend on position. The pendulum makes that distinction measurable through its period.

## Prompt 3

**Zvi:** What is a mathematical pendulum? What is the difference between a mathematical pendulum and a harmonic oscillator?

**ChatGPT:**

A mathematical pendulum is a point mass $m$ constrained to move in a vertical circle of radius $\ell$ about a fixed pivot, with uniform gravity and no dissipation. Measure $\theta$ from the downward vertical. The tangential acceleration is $\ell\ddot\theta$ and the tangential gravitational force is $-mg\sin\theta$, giving
$$
\ddot\theta+\omega_0^2\sin\theta=0,\qquad \omega_0=\sqrt{g/\ell}.
$$
Near zero, $\sin\theta=\theta-\theta^3/6+\cdots$ in radians. Keeping only the linear term recovers a harmonic oscillator. The cubic correction weakens the restoring force for positive small angles compared with the linear prediction. A larger swing consequently takes longer. At sufficient energy a rigid pendulum can even rotate continuously. The potential $mg\ell(1-\cos\theta)$ has a minimum at the bottom and a maximum at the top, exactly the two local behaviors we just discussed.

## Prompt 4

**Zvi:** Can you solve the mathematical pendulum equation?

**ChatGPT:**

Start with a swing released from rest at $0<A<\pi$. Conservation of energy gives $\dot\theta^2=2\omega_0^2(\cos\theta-\cos A)$. Set $k=\sin(A/2)$ and $y=\sin(\theta/2)/k$. Then
$$
\dot y^2=\omega_0^2(1-y^2)(1-k^2y^2).
$$
Separating variables gives an elliptic integral. Its inverse is the Jacobi sine, written here with parameter $m_J=k^2$. The solution starting at the turning point is
$$
\theta(t)=2\arcsin\!\left[k\,\mathrm{sn}\!\left(K(k)-\omega_0t\mid k^2\right)\right].
$$
At zero the Jacobi sine is one and its derivative vanishes. At $t=K(k)/\omega_0$ the bob crosses the bottom. Four such intervals make a period. Time translation and reflection cover other phases of a swing.

For general initial data define $H=\dot\theta^2/2+\omega_0^2(1-\cos\theta)$. At the threshold $H=2\omega_0^2$, a moving solution is $\theta=4\arctan(e^{\omega_0(t-t_0)})-\pi$, approaching the top only asymptotically. Above threshold put $\kappa=\sqrt{2\omega_0^2/H}$. A rotation is $\theta=2\,\mathrm{am}(\omega_0(t-t_0)/\kappa\mid\kappa^2)$ with the continuously unwrapped Jacobi amplitude. Reversing time reverses the rotation. The stationary bottom and top are separate constant solutions.

## Prompt 5

**Zvi:** Can you write explicitly $K(k)$, the complete elliptic integral?

**ChatGPT:**

With $k$ denoting the modulus, the two equivalent forms are
$$
K(k)=\int_0^{\pi/2}\frac{du}{\sqrt{1-k^2\sin^2u}}
=\int_0^1\frac{dy}{\sqrt{(1-y^2)(1-k^2y^2)}}.
$$
The substitution $y=\sin u$ connects them. The swing period is $T=4K(k)/\omega_0$. At $k=0$ the integral gives $\pi/2$, yielding the small-angle period $T_0=2\pi/\omega_0$. At $A=90^\circ$, $k^2=1/2$ and $T/T_0\approx1.18034$. As $A$ approaches $180^\circ$, the integrand approaches $1/\cos u$ and the period diverges. A bob released exactly at the unstable top with zero velocity stays there.

![The exact period rises with release angle while the harmonic prediction stays constant, with a marked ratio of 1.18034 at 90 degrees.](figures/pendulum-period.svg)

*Both axes use quantities independent of the bob's mass. The vertical scale divides out the small-angle period, so the same curve applies to every length in this model.*

## Prompt 6

**Zvi:** Can you solve the general equation

$$

    l m \frac{d^2 \theta}{ d t^2}= -m g f(\theta)

$$

**ChatGPT:**

Let $F(\theta)=\int_0^\theta f(s)\,ds$. Multiplying the equation by $\dot\theta$ gives the first integral $H=\dot\theta^2/2+\omega_0^2F(\theta)$. On each interval of monotone motion,
$$
t-t_0=\pm\int_{\theta_0}^{\theta(t)}\frac{du}{\sqrt{2[H-\omega_0^2F(u)]}}.
$$
Choose the sign of the initial velocity and invert this integral. At an ordinary turning point the velocity changes sign. If two simple turning points enclose an allowed interval, twice the time between them gives the period. At a stationary point of the potential, check separately for equilibria and infinite approach times. Local Lipschitz continuity of $f$ suffices for uniqueness of the initial-value problem.

For example $f(\theta)=\theta^3$ gives a quartic potential. Releasing from amplitude $A>0$ and substituting $u=Av$ gives $T=4\sqrt2\int_0^1(1-v^4)^{-1/2}dv/(\omega_0 A)$. Here doubling the amplitude halves the period. The same integration method covers both this behavior and the pendulum's increasing period.

## Prompt 7

**Zvi:** What about the specific equation

$$

    l m \frac{d^2 \theta}{ d t^2}= -m g \sin(\alpha \theta)

$$

where $\alpha\in \mathbb{R}$?

**ChatGPT:**

For $\alpha>0$ set $\phi=\alpha\theta$. Then $\ddot\phi+\alpha\omega_0^2\sin\phi=0$. Apply the ordinary pendulum solution with frequency scale $\sqrt{\alpha}\,\omega_0$ and divide the resulting angle by $\alpha$. For a release at $0<A<\pi/\alpha$, the period is $4K(\sin(\alpha A/2))/(\sqrt{\alpha}\,\omega_0)$.

If $\alpha=0$ the acceleration vanishes, so the angle is affine in time. If $\alpha=-b<0$, put $\phi=b\theta-\pi$. The shifted angle solves $\ddot\phi+b\omega_0^2\sin\phi=0$. The origin has become unstable and the nearest stable centers lie at $\theta=\pm\pi/b$. One geometric qualification matters. A force on a physical circle must agree at angles differing by $2\pi$. For noninteger $\alpha$ this formula generally describes an unwrapped angular coordinate.

## Prompt 8

**Zvi:** In general, any continuous periodic function $f$ can be approximated by a Fourier series. I'd like to have the same statement, but instead of sine and cosine, use the Jacobi elliptic functions.

**ChatGPT:**

Yes, with a precise choice of what counts as a Jacobi expansion. Let $f$ be continuous with period $P$, fix $0<k<1$, and put $u=4K(k)t/P$. The continuously unwrapped Jacobi amplitude $\phi=\mathrm{am}(u\mid k^2)$ increases by $2\pi$ during one period. Its sine and cosine are $\mathrm{sn}(u\mid k^2)$ and $\mathrm{cn}(u\mid k^2)$. Express $f(t)$ in the new phase as a continuous periodic function $g(\phi)$. Approximate $g$ uniformly by its Fejér means, the averages of its Fourier partial sums. This averaging gives a uniform guarantee for every continuous periodic function.

Now substitute back. Each positive harmonic $e^{ij\phi}$ becomes $(\mathrm{cn}(u\mid k^2)+i\,\mathrm{sn}(u\mid k^2))^j$. Taking real and imaginary parts gives explicit polynomial approximations in two Jacobi functions. For example the second cosine harmonic becomes $\mathrm{cn}^2-\mathrm{sn}^2$. The phase change covers the whole circle, so the uniform error is unchanged. This proves density for these polynomials. A series restricted to linear combinations of dilates such as $\mathrm{sn}(ju)$ alone would require a different argument.

## Prompt 9

**Zvi:** So now we can combine the Fourier series of the Jacobi elliptic functions together with the solution of the equation

$$

    l m \frac{d^2 \theta}{ d t^2}= -m g \sin(\alpha \theta)

$$

for $\alpha \in \mathbb{N}$ to get a general solution of the equation

$$

    l m \frac{d^2 \theta}{ d t^2}= -m g f(\theta)

$$

**ChatGPT:**

You can combine the **forces** before solving. Adding their separate trajectories generally fails because each force must be evaluated at the same evolving angle. For example take $f(\theta)=\sin\theta+\epsilon\sin(2\theta)$. Its potential is $1-\cos\theta+\epsilon(1-\cos(2\theta))/2$. Near zero the combined small-oscillation frequency is $\omega_0\sqrt{1+2\epsilon}$ when $1+2\epsilon>0$. At $\epsilon=1$ this gives $\sqrt3\,\omega_0$, a frequency absent from the sum of the two separately linearized motions.

A constructive version of your proposal is to approximate $f$ uniformly by $f_N$, integrate $f_N$ once to obtain the potential, then use the energy integral or a numerical initial-value solver. If the maximum force error is $\delta$, the potential error relative to zero is bounded by $\delta|\theta|$. For a Lipschitz force, continuous dependence of the differential equation then controls trajectory error on each fixed finite time interval. Near a threshold between swinging and rotating, a small potential error may change which motion occurs, so compare energies before extrapolating over many cycles.

## Prompt 10

**Zvi:** It is well known that the simplest solution of the Kepler problem describing planetary motion is a circle. When we project the circular motion of the planet onto one of the axes, we get a harmonic oscillator. I'd like to extend this result to the general solution of the Kepler problem, where the planet's trajectory is an ellipse rather than a circle.

**ChatGPT:**

Let the attracting focus be the origin. Take semiaxes $a\ge b>0$, eccentricity $e=\sqrt{1-b^2/a^2}$, gravitational parameter $\mu$, and mean motion $n=\sqrt{\mu/a^3}$. Starting at periapsis, the eccentric anomaly $E$ gives
$$
x=a(\cos E-e),\qquad y=b\sin E,\qquad E-e\sin E=nt.
$$
The last equation follows from equal areas in equal times. Indeed $x\,dy-y\,dx=ab(1-e\cos E)dE$, whose integral supplies the swept area after division by two. The shifted coordinate $x+ae$ and the coordinate $y$ are harmonic in $E$. Since $dE/dt=n/(1-e\cos E)$, the planet traverses these phases unevenly in physical time.

There is a particularly direct extension of your projection idea. In physical time each projection obeys the same linear equation once the radius is known, $\ddot x+(\mu/r^3)x=0$ and $\ddot y+(\mu/r^3)y=0$, where $r=a(1-e\cos E)$. A circle makes this coefficient constant. An ellipse gives two oscillations with a shared, periodically varying coefficient. The angular momentum $x\dot y-y\dot x=abn$ remains constant in both cases.

## Prompt 11

**Zvi:** Can you write Wolfram Mathematica code that takes the parameters $a,b$ of the ellipse and shows the coordinates $x(t)$ and $y(t)$ of the motion?

**ChatGPT:**

The semiaxes determine the shape. To set the clock I use $\mu=1$ by default and allow a third argument. The orbit starts at the rightmost point and travels counterclockwise. Kepler's equation has a unique root because its derivative $1-e\cos E$ is positive. The root lies between $nt-1$ and $nt+1$ because $|e\sin E|<1$, so we can bracket it reliably.

```wolfram
ClearAll[kepler];
kepler[a_?NumericQ, b_?NumericQ, mu_: 1] /; a >= b > 0 && mu > 0 :=
 Module[{ecc = Sqrt[1 - (b/a)^2], rate = Sqrt[mu/a^3],
   period, position, angle, t},
  period = 2 Pi/rate;
  position[t0_?NumericQ] := Module[{mean, anomaly},
    mean = rate t0;
    anomaly = angle /. FindRoot[
       angle - ecc Sin[angle] == mean,
       {angle, mean - 1, mean + 1}, Method -> "Brent"];
    {a (Cos[anomaly] - ecc), b Sin[anomaly]}
  ];
  <|"Period" -> period, "Position" -> position,
    "Plot" -> Plot[{First[position[t]], Last[position[t]]},
      {t, 0, period}, PlotRange -> All, PlotLegends -> {"x", "y"},
      AxesLabel -> {"time", "coordinate"}]|>
 ]
orbit = kepler[5, 4];
orbit["Plot"]
```

For $a=5,b=4$, the eccentricity is $3/5$ and the focus is three units from the center. The position starts at $(2,0)$, reaches $(-8,0)$ after half a period, and returns to $(2,0)$ after $2\pi\sqrt{125}$ time units. To query any particular instant use `orbit["Position"][orbit["Period"]/2]`. Setting $a=b$ gives a check against uniform circular motion.

## Prompt 12

**Zvi:** What happens if you look at the trajectory in Einstein's general relativity in the context of Kepler's or Newton's trajectory?

**ChatGPT:**

In Newtonian gravity the bound two-body ellipse closes after one radial cycle. For an ideal test particle orbiting a static spherical mass in general relativity, the angle accumulated between successive closest approaches generally exceeds $2\pi$. The direction of periapsis advances. In a weak field the leading advance per radial cycle is
$$
\Delta\phi\simeq\frac{6\pi GM_{\rm phys}}{a(1-e^2)c^2}.
$$
Here $a,e$ describe the corresponding Newtonian ellipse. The correction grows as the semilatus rectum $a(1-e^2)$ decreases.

To see the origin of the shift, use geometrized units with $M=GM_{\rm phys}/c^2$, put $u=1/r$, and denote specific angular momentum in these units by $h$. In Schwarzschild spacetime the orbit equation is $u''+u=M/h^2+3Mu^2$, with primes denoting derivatives in azimuth. Substituting the Newtonian approximation $u=(1+e\cos\phi)/p$, $p=h^2/M$, makes the correction contain $6Me\cos\phi/p^2$. This resonant term produces a first-order contribution $3Me\,\phi\sin\phi/p^2$, exactly the leading expansion of a cosine with phase $(1-3M/p)\phi$. Thus the radial and angular cycles separate. Strong-field trajectories require the full equation.

## Prompt 13

**Zvi:** Can you show me how elliptic functions and Weierstrass functions appear in exact solutions of general relativity?

**ChatGPT:**

For an exact example take a timelike equatorial Schwarzschild geodesic. Write $\mathcal E$ for the conserved energy per unit rest mass, $h\ne0$ for specific angular momentum and $\tau$ for proper time. The radial first integral and angular equation are
$$
\left(\frac{dr}{d\tau}\right)^2=\mathcal E^2-(1-2M/r)(1+h^2/r^2),\qquad
\frac{d\phi}{d\tau}=\frac{h}{r^2}.
$$
Putting $u=1/r$ yields $(u')^2=2Mu^3-u^2+2Mu/h^2+(\mathcal E^2-1)/h^2$. The cubic under the square root is where the elliptic integral enters. Substitute $u=(2/M)(w+1/12)$ to remove the quadratic term. Then
$$
(w')^2=4w^3-g_2w-g_3,\qquad
g_2=\frac1{12}-\frac{M^2}{h^2},\qquad
g_3=\frac1{216}-\frac{M^2}{12h^2}-\frac{M^2(\mathcal E^2-1)}{4h^2}.
$$
For a nonconstant orbit with distinct cubic roots, $w=\wp(\phi-\phi_0;g_2,g_3)$. Choose the phase, possibly with a complex half-period shift, to select the physical real branch and the initial radial direction. Recover $r=M/[2(w+1/12)]$.

The connection to the pendulum becomes explicit for three real roots $e_1>e_2>e_3$. On the bounded branch put $w=e_3+(e_2-e_3)\sin^2\psi$. Separation gives the same elliptic integral as before, with $k^2=(e_2-e_3)/(e_1-e_3)$. Starting at $w=e_3$ gives
$$
w=e_3+(e_2-e_3)\,\mathrm{sn}^2\!\left(\sqrt{e_1-e_3}\,(\phi-\phi_a)\mid k^2\right).
$$
When this branch has positive inverse radius throughout, the radial period in azimuth is $2K(k)/\sqrt{e_1-e_3}$. Subtracting $2\pi$ gives the exact advance for a bound orbit with increasing azimuth. The pendulum uses an elliptic period to measure elapsed time. Here it measures the angle needed for the radius to repeat.

[Dialogue index](README.md)
