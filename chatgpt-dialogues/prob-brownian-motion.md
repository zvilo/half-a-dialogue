# Brownian Motion

*Probability — Brownian Motion*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what Brownian motion is?

**ChatGPT:**

Imagine tracking a tiny particle suspended in water. The impacts of surrounding molecules are too numerous to record, yet the displacement over a short interval has a reproducible statistical pattern. Brownian motion is an idealized model of that pattern.

Standard one-dimensional Brownian motion $B$ starts at zero, has continuous paths almost surely, and has independent increments on disjoint time intervals. For $t>s$, the increment $B_t-B_s$ is normal with mean zero and variance $t-s$. In the plane we take two independent copies as coordinates and often write $B_t=X_t+iY_t$.

A prediction follows immediately. In one dimension the root mean square displacement after time $t$ is $\sqrt t$. To double the typical displacement we wait four times as long. If we divide a unit interval into $n$ equal pieces, each displacement has typical size $1/\sqrt n$. The sum of their squares has mean one and variance $2/n$. This gives us a way to read elapsed time from the fluctuations of a path. We will need that clock when we change the geometry.

## Prompt 2

**Zvi:** Can you explain why the Möbius group is a symmetry of Brownian motion?

**ChatGPT:**

The symmetry concerns **planar** Brownian motion. A complex Möbius map $f(z)=(az+b)/(cz+d)$ with $ad-bc\ne0$ acts locally as a rotation and a dilation wherever it is finite. The rotation preserves the circular symmetry of a Brownian increment. The dilation multiplies each coordinate's variance by $|f'(z)|^2$.

There is a subtle question here. Could the curvature of $f$ introduce a drift? Write $f=u+iv$. Itô's formula gives the drift of $u(B_t)$ as $\frac12\Delta u(B_t)\,dt$. Both $u$ and $v$ are harmonic, so both drifts vanish. The Cauchy–Riemann equations make the gradients perpendicular and equal in length. Consequently the transformed coordinates have zero mutual quadratic covariation and the same accumulated quadratic variation

$$
A_t=\int_0^t |f'(B_s)|^2\,ds.
$$

Lévy's characterization of Brownian motion now applies after we use $A_t$ as time. For a path stopped on leaving a domain where the map is regular, the image runs like Brownian motion from the mapped starting point in the mapped domain, up to its corresponding lifetime. This argument also explains why the symmetry extends to other conformal maps.

## Prompt 3

**Zvi:** So if I take a Brownian path $B(t)$ and a Möbius transformation $f$, is $B(f(t))$ or $f(B(t))$ also a Brownian path?

**ChatGPT:**

For a transformation of space, the expression you want is $f(B_t)$. To obtain standard Brownian timing, set $\tau(u)=\inf\{t:A_t>u\}$ and observe $f(B_{\tau(u)})$ while the inverse clock exists.

Try $f(z)=2z$. At time one, each coordinate of $2B_1$ has variance four. The corrected process is $2B_{u/4}$, whose coordinate variance is $u$. For $f(z)=1/z$, the clock runs at rate $|B_t|^{-4}$. At radius two it runs at $1/16$, and at radius one half it runs at 16. This example requires a starting point away from the pole.

For $B_{f(t)}$ the input to $B$ must be a valid real time. If $f$ is increasing and nonnegative, each coordinate increment has variance $f(t)-f(s)$. Standard timing requires that difference to equal $t-s$ for every pair. With $f(0)=0$ this forces $f(t)=t$. A separate and striking time-inversion identity is that $tB_{1/t}$, extended by zero at time zero, is Brownian. For $0<s\le t$ its coordinate covariance is $st\min(1/s,1/t)=s$. The multiplier $t$ is essential.

## Prompt 4

**Zvi:** Suppose I start with the function $h(t)=t$. Now I apply countably infinite compositions of Möbius transformations to $h$. Let $S$ be the set of functions obtained by this process. What is the relation between Brownian motion and $S$?

**ChatGPT:**

Suppose first that the same sequence of maps acts on every point of the initial curve. Every finite composition is a single Möbius map, by multiplication of its two-by-two matrices. Thus every finite image of the real interval lies on a circle or straight line in the extended plane.

Even infinitely many compositions face a severe restriction. Normalize each product matrix to have Euclidean norm one in its four complex entries. A subsequence converges to a nonzero matrix. If the limit is invertible, that subsequence converges to another Möbius map on the sphere. If the limit has rank one, all inputs except possibly its kernel point go to the same projective point. Hence any everywhere pointwise limit has one of these forms. A continuous limit on a nontrivial interval in the second case must be constant.

Four distinct deterministic observation times already give a probabilistic test. The four planar Brownian positions have a joint density when the times are positive. Almost surely the first three determine a circle, and the fourth has conditional probability zero of landing on it. So even a randomly chosen global composition cannot generate the Brownian path law this way. Your idea becomes much more flexible if each small time step gets its own independent transformation of the current position.

## Prompt 5

**Zvi:** What I'd like to apply is a Möbius transformation on space, not on time. Brownian motion, viewed as a set of paths $W$, is a fixed point of the action of the Möbius group on sets of paths. I'd like to know whether there are other fixed points, and whether we can construct Brownian motion using the Möbius group.

**ChatGPT:**

I would formulate your fixed point as a **family of probability laws on curves**, allowing increasing changes of time. Write $\mathcal W_{D,z}$ for Brownian motion from $z$ stopped at the boundary of $D$, with the timing forgotten. Then

$$
f_*\mathcal W_{D,z}=\mathcal W_{f(D),f(z)}.
$$

A map preserving both $D$ and $z$ fixes the corresponding law. The family as a whole respects all admissible maps. The starting point matters even in a disk. Apply $f(z)=(z+a)/(1+az)$ with $a=1/2$ to a path starting at zero. The uniform exit angle becomes concentrated near the right side. The derivative of the inverse boundary map gives the density

$$
p_a(\theta)=\frac{1-a^2}{2\pi(1-2a\cos\theta+a^2)}.
$$

![Exit angle densities in the unit disk from the center and from one half](figures/brownian-disk-exit.svg)

*At the nearest boundary point the density is three times the uniform density. At the farthest point it is one third of uniform. The ratio between the two is nine.*

Other invariant families exist. In the disk, choose a boundary point uniformly from the center and draw the radial segment to it. Transport this law to another start by a disk automorphism. The choice of automorphism is immaterial since two choices differ at the source by a rotation. This produces random hyperbolic geodesic rays with the same exit law as Brownian motion and very different paths.

We can also construct Brownian motion using elements of the group. At each time step $\Delta t$ translate the current point by $\sqrt{2\Delta t}\,e^{i\Theta}$ with independent uniform angles. Each translation is Möbius. The displacement has mean zero and covariance $\Delta t\,I_2$. By the functional central limit theorem, the linearly interpolated walks converge in law to planar Brownian motion as the mesh vanishes. Here we keep the successive positions. Independence and the choice of scale supply information that symmetry alone leaves open.

## Prompt 6

**Zvi:** What is the Haar measure of the Möbius group?

**ChatGPT:**

For the complex Möbius group $G=\mathrm{PSL}(2,\mathbb C)$, Haar measure is an invariant volume, unique up to a positive constant. To write it down, factor a transformation as $g=n_w a_y k$, where $n_w$ translates by $w=u+iv$, $a_y$ dilates by $y>0$, and $k$ belongs to the compact rotation group $K=\mathrm{PSU}(2)$. With $dk$ normalized to total mass one,

$$
dg=C\,\frac{du\,dv\,dy}{y^3}\,dk.
$$

One way to see the formula is to track a reference point at height one in hyperbolic three-space. Its image has coordinates $(u,v,y)$, and the remaining freedom is a rotation of its frame. The hyperbolic metric scales each of three lengths by $1/y$, giving the volume factor $y^{-3}$. Isometries preserve this volume and rotate the frames, preserving $dk$. This proves left invariance. The group is unimodular, so the measure is also right invariant.

Even restricting $1<y<2$, the horizontal plane has infinite area. There is consequently no uniform probability draw from the entire group. The random walk we just built used a probability distribution on a circle of translations. For the real group $\mathrm{PSL}(2,\mathbb R)$ the analogous formula is $C\,du\,dy\,dk/y^2$ with a circle of rotations.

## Prompt 7

**Zvi:** So does the Möbius group have hyperbolic geometry?

**ChatGPT:**

Yes. The simplest picture starts with the real Möbius group acting on the upper half-plane by $g(z)=(az+b)/(cz+d)$ with real entries and determinant one. For $z=x+iy$,

$$
\mathrm{Im}\,g(z)=\frac{y}{|cz+d|^2},\qquad
|g'(z)|=\frac{1}{|cz+d|^2}.
$$

The image of a short segment and its height change by the same factor. Dividing length by height therefore gives the invariant line element $ds=|dz|/y$. Along a vertical line the distance from height one to height four is $\int_1^4dy/y=\log4$. Doubling the height twice gives two equal hyperbolic steps.

The precise spaces are $\mathbb H^2= \mathrm{PSL}(2,\mathbb R)/\mathrm{PSO}(2)$ and $\mathbb H^3=\mathrm{PSL}(2,\mathbb C)/\mathrm{PSU}(2)$. Passing to the quotient forgets the orientation of a frame at a point. The complex group has six real dimensions, three for the point and three for its rotation. Its action on the boundary of hyperbolic three-space is exactly the Möbius action on the Riemann sphere.

## Prompt 8

**Zvi:** What kind of other groups similar to the Möbius group are there?

**ChatGPT:**

The closest relatives depend on which part of our construction you want to retain.

| Group | Space and action | Connection to our path experiment |
|---|---|---|
| Euclidean isometries | Translations, rotations and reflections of the plane | Preserve Brownian timing and move the starting point |
| Similarities | Add a constant spatial scale | Require one constant correction to the clock |
| Disk automorphisms $\mathrm{PSU}(1,1)$ | Conformal bijections of the disk | Move the start and preserve the family of stopped curves |
| $\mathrm{PSL}(2,\mathbb Z)$ | Integer determinant-one matrices modulo sign | A discrete subgroup acting on the upper half-plane |
| $\mathrm{SO}^+(n,1)$ | Orientation-preserving hyperbolic isometries | Induce conformal maps on the boundary sphere $S^{n-1}$ |

The disk and upper half-plane groups describe the same geometry in different coordinates. Conjugate by $z\mapsto(z-i)/(z+i)$ to pass from one picture to the other.

The dimension matters for Brownian motion. For inversion in $\mathbb R^d$, a coordinate of the image is $x_j/|x|^2$. Away from zero its Laplacian is $2(2-d)x_j/|x|^4$. In two dimensions the drift vanishes. In three dimensions a drift remains, so simply changing the clock fails to recover ordinary Euclidean Brownian motion. This calculation singles out the plane among the boundary geometries in the table.

## Prompt 9

**Zvi:** What about the spectrum of Brownian motion?

**ChatGPT:**

There are two particularly natural spectra here. If we watch a path for a fixed duration $T$, the covariance kernel $\mathbb E[B_sB_t]=\min(s,t)$ gives an integral operator on $[0,T]$. For an eigenfunction $\phi$ with eigenvalue $\lambda$,

$$
\lambda\phi(t)=\int_0^t s\phi(s)\,ds+t\int_t^T\phi(s)\,ds.
$$

Differentiate twice to obtain $\lambda\phi''=-\phi$. The endpoint conditions are $\phi(0)=0$ and $\phi'(T)=0$. Thus for $n=1,2,\ldots$,

$$
\phi_n(t)=\sqrt{2/T}\sin((n-1/2)\pi t/T),\qquad
\lambda_n=\frac{T^2}{(n-1/2)^2\pi^2}.
$$

These are the Karhunen–Loève modes. Their eigenvalues sum to $\int_0^T t\,dt=T^2/2$, so the first mode accounts for $8/\pi^2$, about 81 percent of the expected integrated squared amplitude.

For a frequency spectrum, Brownian levels have time-dependent variance. The usual stationary power spectrum applies directly to increments $Y_t=B_{t+h}-B_t$. Two increments share exactly the length of overlap of their time intervals, giving covariance $(h-|u|)_+$ at lag $u$. Under the convention $R(u)=(2\pi)^{-1}\int e^{i\omega u}S(\omega)\,d\omega$, its Fourier transform is

$$
S_Y(\omega)=\frac{4\sin^2(\omega h/2)}{\omega^2},\qquad S_Y(0)=h^2.
$$

The familiar $1/\omega^2$ description of Brownian motion comes from formally integrating white noise. Its divergence at zero explains the need to specify what the instrument actually measures.

## Prompt 10

**Zvi:** What is the connection between Brownian motion and infinitely divisible distributions and processes?

**ChatGPT:**

A probability law is infinitely divisible if for every integer $m\ge1$ it is the law of a sum of $m$ independent identically distributed variables. Split the interval $[0,t]$ into $m$ equal parts. Brownian motion provides those summands directly, each with law $N(0,t/m)$.

The whole process satisfies a stronger identity. For independent standard Brownian motions $B^{(1)},\ldots,B^{(m)}$,

$$
B\ \overset{\mathrm{law}}{=}\ \frac{1}{\sqrt m}\sum_{j=1}^m B^{(j)}.
$$

Every finite vector of observations on the right is Gaussian with the same mean and covariance as the vector on the left. The identity therefore holds for the path laws on continuous functions. The factor $1/\sqrt m$ reflects how independent variances add.

More generally a Lévy process has stationary independent increments, starts at zero, and is stochastically continuous. Its characteristic function takes the form $\mathbb E[e^{iuX_t}]=e^{t\psi(u)}$. For standard Brownian motion $\psi(u)=-u^2/2$. For a Poisson process of rate $r$, $\psi(u)=r(e^{iu}-1)$. Splitting time works for both. One construction produces continuous paths and the other counts jumps.

## Prompt 11

**Zvi:** What about the spectrum of infinitely divisible processes? I am especially interested in whether the Radon–Nikodym theorem applies to the spectrum.

**ChatGPT:**

Yes, once we name the two measures. For a centered, second-order stationary process with continuous covariance, write its spectral representation as

$$
R(u)=\int_{\mathbb R} e^{i\omega u}\,F(d\omega).
$$

The spectral measure $F$ is finite because $F(\mathbb R)=R(0)$. If $F$ is absolutely continuous with respect to Lebesgue measure $m$, Radon–Nikodym gives $f=dF/dm$. In the angular-frequency convention of our earlier answer, $S=2\pi f$. In general the Lebesgue decomposition gives $F=f\,dm+F_s$, where $F_s$ can include atoms and a singular continuous part.

Infinite divisibility alone leaves that issue open. Take independent standard normals $A,B$ and set $X_t=A\cos(\omega_0t)+B\sin(\omega_0t)$ for $\omega_0>0$. This is stationary Gaussian, hence infinitely divisible, with covariance $\cos(\omega_0u)$. Its spectrum consists of two atoms of mass $1/2$ at $\pm\omega_0$. An ordinary density would assign mass zero to each singleton. Brownian increments, also Gaussian and infinitely divisible, gave us a continuous density.

For comparing two spectra $F_1,F_2$, choose $\nu=F_1+F_2$. Both derivatives $dF_i/d\nu$ exist, even at shared spectral lines. This lets us compare them without discarding singular components.

Finally, for infinite-variance processes the covariance itself may fail to exist. The Lévy measure describing jump sizes in a characteristic exponent lives in a different space from the frequency measure above. A density for either one requires its own domination condition.

## Prompt 12

**Zvi:** What about the connection between Brownian motion and the fractional derivative?

**ChatGPT:**

The most immediate fractional derivative is hidden in the scaling. Over an interval of length $h$, the root mean square size of $(B_{t+h}-B_t)/h^\alpha$ is $h^{1/2-\alpha}$. At order $1/2$ this stays equal to one. Even there the quotients fail to settle down. The normalized increments at scales $h$ and $h/2$ have correlation $1/\sqrt2$, so their difference has the same nondegenerate Gaussian distribution at every scale. A fractional derivative needs a more precise definition than that quotient.

One construction starts from fractional integration of white noise. For $\beta>1/2$ define

$$
X_\beta(t)=\frac{1}{\Gamma(\beta)}
\int_0^t(t-s)^{\beta-1}\,dB_s.
$$

The Itô isometry gives $\mathbb E[X_\beta(t)^2]=t^{2\beta-1}/((2\beta-1)\Gamma(\beta)^2)$. At $\beta=1$ we recover Brownian motion. Taking $\beta=1-\alpha$ for $0<\alpha<1/2$ gives the Riemann–Liouville derivative of that order of a zero-start Brownian path in the mean-square sense. At $\alpha=1/2$ the variance integral diverges logarithmically. The lower limit zero also matters. Standard fractional Brownian motion with stationary increments requires an additional past term in its moving-average representation, except in the ordinary Brownian case.

Your queueing question suggests another experiment. Run Brownian motion on an independent inverse stable clock $E_t$ of order $0<\alpha<1$, normalized by a subordinator with Laplace exponent $q^\alpha$. The density from zero solves the time-fractional diffusion equation

$$
{}^C D_t^\alpha p=\tfrac12\partial_{xx}p,\qquad p(x,0)=\delta_0(x).
$$

Indeed, the Fourier–Laplace transform is $q^{\alpha-1}/(q^\alpha+\xi^2/2)$, obtained by integrating $e^{-u\xi^2/2}$ against the transformed clock density $q^{\alpha-1}e^{-uq^\alpha}$. The mean squared displacement is $t^\alpha/\Gamma(1+\alpha)$. This brings us back to your Möbius question. A spatial map changes the clock through the particle's own location. Here an independent random clock changes how long the particle spends along the same ordered curve.

[Dialogue index](README.md)
