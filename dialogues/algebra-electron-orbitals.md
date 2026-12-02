# Electron Orbitals

*Algebra — Orbitals in the Hydrogen Atom*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** You wanted to talk about the electron orbits in the hydrogen atom.

**Claude:**

Gladly. The hydrogen atom is the one atom whose Schrödinger equation can be solved exactly, and almost everything about the periodic table's structure is already visible in it.

**The setup.** One electron in the Coulomb potential $`V(r)=-e^2/(4\pi\varepsilon_0r)`$ of a proton. Because the potential depends only on $`r`$, the equation separates in spherical coordinates:
```math
\psi_{nlm}(r,\theta,\varphi)=R_{nl}(r)\,Y_{lm}(\theta,\varphi).
```

**Quantum numbers**
- $`n=1,2,3,\dots`$ (principal): energy $`E_n=-\dfrac{13.6\ \text{eV}}{n^2}`$.
- $`l=0,1,\dots,n-1`$ (angular momentum): the letters $`s,p,d,f`$ stand for $`l=0,1,2,3`$.
- $`m=-l,\dots,l`$ (magnetic): the component of angular momentum along a chosen axis.
- Spin $`\pm\tfrac12`$, which doubles every count.

So shell $`n`$ contains $`\sum_{l=0}^{n-1}(2l+1)=n^2`$ orbitals, or $`2n^2`$ electron states: $`2,8,18,32,\dots`$

**Orbitals, not orbits.** An orbital is a wavefunction, and $`|\psi|^2`$ is a probability density. The familiar pictures (spheres for $`s`$, dumbbells for $`p`$, cloverleaves for $`d`$) are surfaces of constant $`|\psi|`$, drawn for one particular choice of basis. That choice turns out to be the source of most of the confusion about symmetry, so it's worth keeping in mind as we go.

**A special feature of hydrogen.** All orbitals with the same $`n`$ have the same energy, regardless of $`l`$: 3s, 3p and 3d are degenerate. This "accidental" degeneracy comes from a hidden symmetry of the $`1/r`$ potential (the conserved Runge–Lenz vector, giving a symmetry group $`SO(4)`$). In heavier atoms, electron–electron repulsion breaks it, which is why 4s fills before 3d.

Where would you like to start?


## Prompt 2

**Zvi:** I'm trying to understand the third level d.

**Claude:**

**The $`n=3`$, $`l=2`$ orbitals.** There are five, and in the usual real basis they are
```math
d_{xy},\quad d_{xz},\quad d_{yz},\quad d_{x^2-y^2},\quad d_{z^2},
```
with angular parts proportional to
```math
xy,\quad xz,\quad yz,\quad x^2-y^2,\quad 2z^2-x^2-y^2,
```
each divided by $`r^2`$. The full wavefunction is
```math
\psi_{3,2,\cdot}(\mathbf r)=C\,e^{-r/(3a_0)}\times(\text{one of the five quadratic polynomials above}),
```
where $`a_0`$ is the Bohr radius.

**Shapes**
- $`d_{xy},d_{xz},d_{yz}`$: four lobes between the axes in the corresponding plane (sign changes across the two coordinate planes where the polynomial vanishes).
- $`d_{x^2-y^2}`$: four lobes along the $`x`$ and $`y`$ axes.
- $`d_{z^2}`$: two lobes along the $`z`$ axis and a ring ("doughnut") in the $`xy`$-plane, with opposite sign.

**Nodes.** The radial part $`r^2e^{-r/3a_0}`$ has no radial nodes ($`n-l-1=0`$). Each $`d`$ orbital has two angular nodal surfaces, which are planes for the cloverleaves and a pair of cones (where $`2z^2=x^2+y^2`$) for $`d_{z^2}`$.

**Energy.** In hydrogen, $`E_3=-13.6/9\approx-1.51`$ eV, the same as for 3s and 3p. In multi-electron atoms the 3d level lies higher and becomes the valence shell of the transition metals.


## Prompt 3

**Zvi:** The problem is that the orbitals are not symmetric. There is a preference for the z-axis. For example

```math
3d_{z^2}
```


**Claude:**

That's a real observation, and the resolution is that the asymmetry belongs to the **basis**, not to the space of $`d`$ orbitals.

**1. $`d_{z^2}`$ is a combination of two cloverleaves.** Write
```math
2z^2-x^2-y^2=(z^2-x^2)+(z^2-y^2).
```
The functions $`z^2-x^2`$ and $`z^2-y^2`$ are cloverleaf orbitals, exact copies of $`x^2-y^2`$ rotated to other planes. So $`d_{z^2}`$ isn't a different kind of orbital; it's a sum of two of the same kind. The three cloverleaves $`x^2-y^2`$, $`y^2-z^2`$, $`z^2-x^2`$ add to zero, so they span only a 2-dimensional space, and the standard basis picks $`x^2-y^2`$ and the combination $`2z^2-x^2-y^2`$ from it. Choosing the $`z`$-axis is a convention.

**2. The space is rotation invariant.** If you rotate any $`d`$ orbital, you get a linear combination of the five. The 5-dimensional space as a whole has no preferred axis.

**3. The total density is spherical.** Unsöld's theorem: for every $`l`$,
```math
\sum_{m=-l}^{l}|Y_{lm}(\theta,\varphi)|^2=\frac{2l+1}{4\pi},
```
a constant. So a filled $`d`$ subshell (10 electrons) has a perfectly spherical charge distribution, even though each orbital doesn't.

**4. Why $`z`$ appears anyway.** The labels $`m=-2,\dots,2`$ refer to angular momentum about one axis, conventionally $`z`$, and the complex orbitals $`Y_{2m}`$ are eigenfunctions of $`L_z`$. The real orbitals are combinations of $`Y_{2,\pm m}`$. Only $`m=0`$, which is $`d_{z^2}`$, is real by itself, which is why it looks special: it's the one orbital symmetric under rotations about the chosen axis.


## Prompt 4

**Zvi:** But then my problem is with the $`s`$ energy level; it should also be asymmetric.

**Claude:**

For $`s`$ there's nothing to be asymmetric about: the $`s`$ level ($`l=0`$) has exactly **one** orbital, and its angular part is a constant,
```math
Y_{00}=\frac1{\sqrt{4\pi}} .
```
So every $`s`$ orbital is spherically symmetric: $`\psi_{n00}=R_{n0}(r)/\sqrt{4\pi}`$.

The asymmetry of individual $`p`$ and $`d`$ orbitals comes from choosing *one* function out of a multi-dimensional space of functions that is rotation invariant as a whole. A rotation moves one $`p`$ orbital into a combination of the three. For $`l=0`$, the space is 1-dimensional, so a rotation can only multiply the orbital by a number, and since rotations preserve normalization and the function is real and positive near the origin, that number is 1. In representation-theory language: the $`l=0`$ space is the trivial representation of the rotation group.

So the logic is consistent: a space of dimension $`2l+1`$ is rotation invariant; individual elements are invariant only when the dimension is 1.


## Prompt 5

**Zvi:** So in $`d`$ there are five orbitals?

**Claude:**

Yes: **five** $`d`$ orbitals ($`m=-2,-1,0,1,2`$), holding 10 electrons with spin. In general, $`l`$ gives $`2l+1`$ orbitals:

| subshell | $`l`$ | orbitals | electrons |
|---|---|---|---|
| $`s`$ | 0 | 1 | 2 |
| $`p`$ | 1 | 3 | 6 |
| $`d`$ | 2 | 5 | 10 |
| $`f`$ | 3 | 7 | 14 |

The 10 $`d`$ electrons explain the width of the transition-metal block of the periodic table (10 columns), and the 14 $`f`$ electrons the lanthanide and actinide rows.

![Five small polar diagrams: a dumbbell with a ring, and four four-leaf clovers in different orientations, lobes coloured by sign.](fig/algebra-electron-orbitals-p05-1.svg)

*Figure 1. Cross-sections of the five real l = 2 angular functions. The six quadratic monomials x², y², z², xy, xz, yz span a 6-dimensional space, but x² + y² + z² = r² is spherically symmetric (it belongs to l = 0), leaving 2l + 1 = 5 independent d orbitals.*


## Prompt 6

**Zvi:** Why is the formula $`2l+1`$?

**Claude:**

There are two good explanations: one from angular momentum, one from polynomials. They give the same answer for a reason.

**1. Angular momentum.** The $`z`$-component of angular momentum takes the values $`m\hbar`$ with $`m`$ an integer, and its magnitude is limited by the total angular momentum: $`|m|\le l`$. So $`m\in\{-l,\dots,l\}`$, which is $`2l+1`$ values. (The algebra of the operators $`L_x,L_y,L_z`$ shows that $`m`$ moves in integer steps between $`-l`$ and $`l`$, using the raising and lowering operators $`L_\pm`$.)

**2. Harmonic polynomials.** The orbitals with angular momentum $`l`$ are $`r^l Y_{lm}`$, which are exactly the **homogeneous harmonic polynomials** of degree $`l`$ in $`x,y,z`$: polynomials $`h`$ with $`\Delta h=0`$. Count them:
- homogeneous polynomials of degree $`l`$ in 3 variables: $`\binom{l+2}{2}`$;
- the Laplacian maps them onto polynomials of degree $`l-2`$: $`\binom{l}{2}`$ of those;
- the kernel (the harmonic ones) has dimension
  ```math
  \binom{l+2}{2}-\binom{l}{2}=\frac{(l+2)(l+1)-l(l-1)}{2}=2l+1 .
  ```

For $`l=2`$: $`6-1=5`$. For $`l=3`$: $`10-3=7`$.

**Why they agree.** Both count the irreducible representation of the rotation group $`SO(3)`$ of dimension $`2l+1`$. The rotation group has exactly one irreducible representation in each odd dimension, and the harmonic polynomials of degree $`l`$ realize it.


## Prompt 7

**Zvi:** So the problem is how to accommodate a 5-dimensional space in 3 dimensions or in 2 dimensions because of the drawing?

**Claude:**

Yes, and the way out is to notice that the five dimensions aren't directions in space: they're dimensions of a **space of functions** on ordinary space. Each orbital is one function on $`\mathbb{R}^3`$ (or on the sphere), and the five orbitals are a basis of a 5-dimensional vector space of such functions. Drawing a basis is like drawing five arrows for a 5-dimensional space: you only see the space through chosen elements.

**A picture that does show the whole space.** Every quadratic $`d`$ orbital can be written as $`\psi(\mathbf x)=\mathbf x^TQ\,\mathbf x`$, where $`Q`$ is a symmetric $`3\times3`$ matrix with trace zero. So
```math
\{d\text{ orbitals}\}\cong\{\text{traceless symmetric }3\times3\text{ matrices}\},
```
which is 5-dimensional ($`6`$ entries minus 1 trace condition). Now diagonalize: every such $`Q`$ is $`R\,\mathrm{diag}(\lambda_1,\lambda_2,\lambda_3)R^T`$ for a rotation $`R`$, with $`\lambda_1+\lambda_2+\lambda_3=0`$. So
```math
5=\underbrace{3}_{\text{rotation}}+\underbrace{2}_{\text{eigenvalues with sum }0}.
```
Up to rotation and overall scale, a real $`d`$ orbital is determined by **one angle**: the shape of $`\lambda_1x^2+\lambda_2y^2+\lambda_3z^2`$. As the angle varies, the shape interpolates between $`d_{z^2}`$ ($`\lambda\propto(-1,-1,2)`$) and $`d_{x^2-y^2}`$ ($`\lambda\propto(1,-1,0)`$). The cloverleaves $`d_{xy}`$ etc. are rotated copies of $`d_{x^2-y^2}`$.

So all real $`d`$ orbitals can be drawn in 3 dimensions as a one-parameter family of shapes, each placed at some orientation. Nuclear physicists use exactly these coordinates (Bohr's deformation parameters $`\beta,\gamma`$) for quadrupole-shaped nuclei.


## Prompt 8

**Zvi:** So why do we not have 6 states

```math
xy,xz,yz,x^2,y^2,z^2?
```


**Claude:**

Because one combination of those six is spherically symmetric:
```math
x^2+y^2+z^2=r^2 .
```
The function $`r^2f(r)`$ has angular part constant, so it belongs to $`l=0`$, the $`s`$-type angular momentum, not to $`l=2`$. Of the six quadratic monomials, one direction is "secretly $`s`$," and the other five are the $`d`$ orbitals.

Under rotations, the 6-dimensional space of quadratic polynomials splits as
```math
\mathrm{Span}\{x^2,y^2,z^2,xy,xz,yz\}=\underbrace{H_2}_{l=2,\ \dim5}\ \oplus\ \underbrace{\mathrm{Span}\{r^2\}}_{l=0,\ \dim1}.
```

**Why $`x^2`$, $`y^2`$, $`z^2`$ aren't orbitals individually.** $`x^2=\tfrac13r^2+\tfrac13(2x^2-y^2-z^2)`$ mixes $`l=0`$ and $`l=2`$, so it isn't a state of definite angular momentum. The $`d`$ orbitals use the traceless combinations $`x^2-y^2`$ and $`2z^2-x^2-y^2`$ instead. The mixed products $`xy,xz,yz`$ are already traceless, so they appear unchanged.


## Prompt 9

**Zvi:** So the correct model is

```math
\operatorname{Span}\{x^2,y^2,z^2,xy,xz,yz\}/\operatorname{Span}\{x^2+y^2+z^2\}?
```


**Claude:**

Yes, with one refinement.

**The quotient works.** As representations of the rotation group,
```math
\mathrm{Span}\{x^2,y^2,z^2,xy,xz,yz\}\big/\mathrm{Span}\{x^2+y^2+z^2\}\ \cong\ H_2,
```
a 5-dimensional irreducible representation. The quotient is well defined because $`\mathrm{Span}\{r^2\}`$ is rotation invariant.

**The refinement: a subspace is the concrete model.** Physical states are functions, and an element of the quotient is a class of functions (a quadratic modulo multiples of $`r^2`$), not a single function. The concrete realization is the subspace of harmonic polynomials,
```math
H_2=\{\text{quadratics }h:\ \Delta h=0\}=\{\mathbf x^TQ\mathbf x:\ \mathrm{tr}\,Q=0\},
```
which is a complement to $`\mathrm{Span}\{r^2\}`$. Each class in the quotient contains exactly one harmonic polynomial: subtract the right multiple of $`r^2`$ to make the trace zero. So:
- **quotient** = the abstract model (what remains after removing $`l=0`$);
- **harmonic subspace** = the concrete orbitals.

For a compact group like $`SO(3)`$, every invariant subspace has an invariant complement, so the two descriptions are always isomorphic.


## Prompt 10

**Zvi:** What about the $`f`$ level?

**Claude:**

The $`f`$ level is $`l=3`$: **seven** orbitals, 14 electrons.

**Counting.** Cubic monomials in $`x,y,z`$: $`\binom{5}{2}=10`$. Remove $`r^2x`$, $`r^2y`$, $`r^2z`$ (which carry $`l=1`$ angular dependence): $`10-3=7`$.

**A standard real basis** (angular parts, up to normalization, divided by $`r^3`$):
- $`z(5z^2-3r^2)`$ ($`f_{z^3}`$, the analogue of $`d_{z^2}`$);
- $`x(5z^2-r^2)`$, $`y(5z^2-r^2)`$;
- $`xyz`$, $`z(x^2-y^2)`$;
- $`x(x^2-3y^2)`$, $`y(3x^2-y^2)`$.

Each is harmonic; for example, $`\Delta[z(5z^2-3r^2)]=\Delta(2z^3-3x^2z-3y^2z)=12z-6z-6z=0`$.

**Shapes.** They have three angular nodal surfaces, giving up to eight lobes. As with $`d`$, the distinctive-looking ones are artifacts of the $`z`$-axis choice, and the tensor model generalizes: $`f`$ orbitals correspond to totally symmetric traceless tensors of rank 3 (octupoles).

**In chemistry** the 4f orbitals are filled across the lanthanides. They're buried inside the atom (small radial extent), which is why the lanthanides are chemically so similar to one another.


## Prompt 11

**Zvi:** Can you write this as a quotient space? Is it

```math
\operatorname{Sym}^k(\mathbb{R}^3)/\operatorname{Sym}^{k-2}(\mathbb{R}^3)
```


**Claude:**

Yes, if you specify how $`\mathrm{Sym}^{k-2}`$ sits inside $`\mathrm{Sym}^k`$. Identify homogeneous polynomials of degree $`k`$ in $`x,y,z`$ with $`\mathrm{Sym}^k(\mathbb{R}^3)`$ (strictly, of the dual space), and embed $`\mathrm{Sym}^{k-2}`$ by multiplication by $`r^2=x^2+y^2+z^2`$. Then
```math
H_k\ \cong\ \mathrm{Sym}^k(\mathbb{R}^3)\big/\,r^2\mathrm{Sym}^{k-2}(\mathbb{R}^3),
```
and
```math
\dim H_k=\binom{k+2}{2}-\binom{k}{2}=2k+1 .
```
The embedding matters: without it, "$`\mathrm{Sym}^k/\mathrm{Sym}^{k-2}`$" isn't defined, since $`\mathrm{Sym}^{k-2}`$ isn't a subspace of $`\mathrm{Sym}^k`$ in any canonical way. Multiplication by $`r^2`$ is the rotation-invariant choice (it's the only degree-2 invariant).

**The full decomposition.** Iterating gives
```math
\mathrm{Sym}^k(\mathbb{R}^3)=H_k\oplus r^2H_{k-2}\oplus r^4H_{k-4}\oplus\cdots,
```
so polynomials of degree $`k`$ contain angular momenta $`k,k-2,k-4,\dots`$. For $`k=3`$: $`10=7+3`$ ($`f`$ plus $`p`$); for $`k=4`$: $`15=9+5+1`$ ($`g`$ plus $`d`$ plus $`s`$).


## Prompt 12

**Zvi:** What if the universe were two-dimensional?

**Claude:**

In a 2-dimensional universe, the rotation group is $`SO(2)`$, the circle, and the angular structure becomes much simpler.

**Angular part.** Harmonic polynomials in $`x,y`$ of degree $`l`$ are spanned by
```math
\mathrm{Re}(x+iy)^l=r^l\cos(l\theta),\qquad\mathrm{Im}(x+iy)^l=r^l\sin(l\theta),
```
so the count is $`\binom{l+1}{1}-\binom{l-1}{1}=2`$ for $`l\ge1`$, and 1 for $`l=0`$. Every "subshell" beyond $`s`$ has exactly two orbitals, $`\cos l\theta`$ and $`\sin l\theta`$, or in complex form $`e^{\pm il\theta}`$.

**Energy levels: depends on the force law.**
- *Keeping the $`1/r`$ potential* (the usual 2D hydrogen model): the Schrödinger equation is solvable, with
  ```math
  E_n=-\frac{R}{(n-\frac12)^2},\qquad n=1,2,\dots,
  ```
  where $`R=13.6`$ eV, and shell $`n`$ contains $`l=0,\dots,n-1`$, so $`1+2(n-1)=2n-1`$ orbitals. The ground state is four times more tightly bound than in 3D.
- *True 2D electrostatics* (Gauss's law in two dimensions): the potential is logarithmic, $`V\propto\ln r`$. It's confining: all states are bound, the spectrum goes up without limit, and there's no ionization.

**A 2D periodic table** (1/r model, with spin, ignoring screening): shells hold $`2(2n-1)=2,6,10,14,\dots`$ electrons, so the closed-shell totals are $`2,8,18,32,\dots`$, the 3D shell sizes $`2n^2`$ appearing as cumulative sums. Real 2D chemistry would differ further because screening would reorder the levels, as it does in 3D.

![Grouped bars: 1, 3, 5, 7, 9 for three dimensions and 1, 2, 2, 2, 2 for two dimensions.](fig/algebra-electron-orbitals-p12-1.svg)

*Figure 2. In three dimensions the harmonic polynomials of degree l form a space of dimension 2l + 1 (1, 3, 5, 7, …). In a two-dimensional universe the angular functions are just cos lφ and sin lφ, so every level beyond s has exactly two orbitals, and chemistry would be very different.*


## Prompt 13

**Zvi:** What will happen if the universe is $`(4+1)`$-dimensional?

**Claude:**

In $`4+1`$ dimensions (four space dimensions), two things change: the angular structure grows, and, more dramatically, atoms become unstable if the force follows 4D electrostatics.

**Angular part.** Harmonic polynomials of degree $`l`$ in 4 variables:
```math
\dim H_l(\mathbb{R}^4)=\binom{l+3}{3}-\binom{l+1}{3}=(l+1)^2 .
```
So $`s,p,d,f`$ would have $`1,4,9,16`$ orbitals.

**With true 4D electrostatics** (Gauss's law in 4D), the potential is $`V\propto-1/r^2`$. This is scale invariant, and the Schrödinger equation with an attractive $`1/r^2`$ potential has no hydrogen-like ladder of levels: for weak coupling there are no bound states, and for strong coupling the electron "falls to the center" (the energy is unbounded below). Classical planetary orbits in $`1/r^3`$ forces are likewise unstable. This is Ehrenfest's 1917 argument that stable atoms and planetary systems single out three space dimensions.

**If the $`1/r`$ potential is kept by hand,** the problem is still exactly solvable. In $`d`$ space dimensions with $`V=-k/r`$,
```math
E_n=-\frac{R}{\big(n+\frac{d-3}{2}\big)^2},
```
so in $`d=4`$, $`E_n=-R/(n+\frac12)^2`$, and the degeneracy of shell $`n`$ is $`\sum_{l=0}^{n-1}(l+1)^2=\dfrac{n(n+1)(2n+1)}{6}`$: $`1,5,14,30,\dots`$. That number is $`\dim H_{n-1}(\mathbb{R}^5)`$, reflecting the hidden $`SO(5)`$ symmetry, the 4D version of hydrogen's $`SO(4)`$.


## Prompt 14

**Zvi:** What about $`2+1`$ dimensions, but where each atom is a torus, i.e., there is a hole in place of the proton, so the orbitals are two-dimensional?

**Claude:**

That's a nice twist: removing the center changes the topology, and the topology changes the quantum numbers. Two readings, both interesting.

**Reading 1: the electron lives in the plane with a hole (an annulus).**
- The angular part is still $`e^{im\theta}`$, with $`m`$ an integer, so there are still two orbitals for each $`|m|\ge1`$.
- The radial equation changes: the wavefunction no longer needs to be regular at the origin (the origin isn't in the space), so solutions that blow up at $`r=0`$ become admissible, with a boundary condition at the hole's edge instead. The $`m=0`$ state loses its special role as the only state reaching the center.
- The hole allows something impossible in the plane: **magnetic flux through the hole** that doesn't touch the electron. By the Aharonov–Bohm effect, a flux $`\Phi`$ shifts $`m\to m-\Phi/\Phi_0`$ ($`\Phi_0=h/e`$), which splits each pair $`\pm m`$. The energy levels depend on a flux the electron never meets, a purely topological effect.

**Reading 2: the electron lives on the surface of a torus.**
- A flat torus $`\mathbb{R}^2/L\mathbb{Z}^2`$ has symmetry group $`U(1)\times U(1)`$ (plus finite symmetries), not $`SO(3)`$. Its "orbitals" are the waves $`e^{2\pi i(ax+by)/L}`$ with $`(a,b)\in\mathbb{Z}^2`$, labeled by two winding numbers.
- Free energy levels are $`\propto a^2+b^2`$, and the degeneracy of the level $`N`$ is the number of ways to write $`N=a^2+b^2`$, $`r_2(N)`$, from number theory. So degeneracies are irregular: $`N=1`$ has 4 states, $`N=2`$ has 4, $`N=3`$ has none, $`N=5`$ has 8.
- A potential (from a charged ring, say) breaks some of these degeneracies. There's no exact solution for a Coulomb-like potential on an embedded torus, but the classification by two integers replaces $`(l,m)`$.

In both readings, the analogue of "$`2l+1`$" is replaced by something depending on topology: one integer and a flux for the annulus, a lattice of winding numbers for the torus.


## Prompt 15

**Zvi:** Can you write the dimension of

```math
V_l=\operatorname{Sym}^l(\mathbb{R}^3)/\left(\operatorname{Sym}^{l-2}\left(\mathbb{R}^3\right)\oplus \operatorname{Sym}^{l-4}\left(\mathbb{R}^3\right)...\right)
```


**Claude:**

With the direct sum written as you have it, no: that quotient has the wrong dimension. The reason is that the spaces $`r^2\mathrm{Sym}^{l-2},\ r^4\mathrm{Sym}^{l-4},\dots`$ are **nested**, not independent:
```math
r^2\mathrm{Sym}^{l-2}\ \supset\ r^4\mathrm{Sym}^{l-4}\ \supset\ r^6\mathrm{Sym}^{l-6}\ \supset\cdots,
```
because $`r^4p=r^2(r^2p)`$. So $`r^2\mathrm{Sym}^{l-2}`$ already contains all the others, and the correct quotient removes it alone:
```math
V_l=\mathrm{Sym}^l(\mathbb{R}^3)\big/r^2\mathrm{Sym}^{l-2}(\mathbb{R}^3),\qquad\dim V_l=\binom{l+2}2-\binom l2=2l+1 .
```

**What goes wrong with the direct sum.** Treating $`\mathrm{Sym}^{l-2}\oplus\mathrm{Sym}^{l-4}\oplus\cdots`$ as independent subtracts the inner pieces more than once:
```math
\binom{l+2}{2}-\binom{l}{2}-\binom{l-2}{2}-\cdots
```
For $`l=2,3`$ it gives the right answers (5 and 7) because only one term is subtracted, but for $`l=4`$ it gives $`15-6-1=8`$ instead of 9, for $`l=6`$ it gives $`28-15-6-1=6`$ instead of 13, and it eventually becomes negative.

**The correct direct sum** uses harmonic pieces, which are independent:
```math
r^2\mathrm{Sym}^{l-2}=r^2H_{l-2}\oplus r^4H_{l-4}\oplus\cdots,
```
so you can also write $`V_l=\mathrm{Sym}^l/(r^2H_{l-2}\oplus r^4H_{l-4}\oplus\cdots)`$, with dimension $`\binom{l+2}2-\sum_{j\ge1}(2(l-2j)+1)=2l+1`$.


## Prompt 16

**Zvi:** So if $`\operatorname{Sym}^k(\mathbb{R}^3)`$ is the space of symmetric tensors of degree $`k`$, then the formula for the relevant orbitals is

```math
\operatorname{Sym}^k(\mathbb{R}^3)/\operatorname{Sym}^{k-2}(\mathbb{R}^3)?
```


**Claude:**

Yes, with two clarifications that make it precise.

1. **Identify symmetric tensors with polynomials.** $`\mathrm{Sym}^k(\mathbb{R}^3)`$, the symmetric tensors of degree $`k`$, is isomorphic to the homogeneous polynomials of degree $`k`$ in three variables (on the dual space, which the Euclidean metric identifies with $`\mathbb{R}^3`$).
2. **Embed $`\mathrm{Sym}^{k-2}`$ using the metric.** The map is "multiply by the metric tensor": $`T\mapsto g\odot T`$, where $`g=\sum_ie_i\otimes e_i`$ corresponds to $`r^2=x^2+y^2+z^2`$.

Then the orbitals of angular momentum $`k`$ are
```math
\mathrm{Sym}^k(\mathbb{R}^3)\big/\big(g\odot\mathrm{Sym}^{k-2}(\mathbb{R}^3)\big),\qquad\dim=2k+1 .
```

**The dual description: traceless tensors.** Instead of a quotient, take the kernel of the contraction (trace) $`\mathrm{tr}:\mathrm{Sym}^k\to\mathrm{Sym}^{k-2}`$, which contracts two indices with the metric. The kernel is the space of **traceless symmetric tensors** of rank $`k`$, and it's isomorphic to the quotient. For polynomials, the trace is the Laplacian, so traceless tensors are harmonic polynomials.

| $`k`$ | traceless symmetric tensors | name | orbitals |
|---|---|---|---|
| 0 | scalars | monopole | $`s`$ (1) |
| 1 | vectors | dipole | $`p`$ (3) |
| 2 | traceless symmetric matrices | quadrupole | $`d`$ (5) |
| 3 | rank-3 traceless tensors | octupole | $`f`$ (7) |

So orbitals and multipoles are the same mathematical objects.


## Prompt 17

**Zvi:** Is a similar structure apparent in nature?

**Claude:**

Very much so. The decomposition into harmonic pieces of degree $`l`$, dimension $`2l+1`$, appears wherever something on a sphere or around a center is expanded by symmetry.

- **Multipole expansions.** The field of any charge distribution, far away, splits into monopole, dipole, quadrupole, …, each a traceless symmetric tensor. The same holds for gravity: Earth's oblateness is its gravitational quadrupole ($`J_2`$), and satellite orbits precess because of it.
- **Crystal field theory.** In a transition-metal complex with octahedral symmetry, the five $`d`$ orbitals split into a group of three ($`d_{xy},d_{xz},d_{yz}`$, called $`t_{2g}`$) and a group of two ($`d_{z^2},d_{x^2-y^2}`$, called $`e_g`$). This is where the "special" $`d_{z^2}`$ becomes physically meaningful: in an octahedron, it pairs with $`d_{x^2-y^2}`$, the two diagonal traceless matrices. The splitting explains the colors and magnetism of transition-metal compounds.
- **Gravitational waves** are quadrupole radiation: the source is the traceless quadrupole moment, an $`l=2`$ tensor.
- **The cosmic microwave background** is analyzed by expanding temperature on the sky in spherical harmonics, and the power spectrum $`C_l`$ is plotted by $`l`$.
- **Liquid crystals.** The orientational order of a nematic is described by a traceless symmetric $`3\times3`$ matrix, the $`Q`$-tensor, which is exactly the $`d`$-orbital space.
- **Nuclear shapes.** Deformed nuclei are described by quadrupole parameters (Bohr–Mottelson), the same 5-dimensional space with rotation and shape coordinates.
- **Helio- and asteroseismology.** Oscillation modes of the Sun and stars are labeled by $`(l,m)`$, and their frequencies reveal the interior.


## Prompt 18

**Zvi:** No; in the equation for $`V_l`$, do we forbid $`\operatorname{Sym}^{l-2}(\mathbb{R}^3)`$?

**Claude:**

No, quotienting doesn't forbid those states. It removes them from the count **for angular momentum $`l`$**, because they belong to lower angular momentum.

An element of $`r^2\mathrm{Sym}^{l-2}`$ is $`r^2p(x,y,z)`$, and its angular dependence is that of $`p`$, which is a mixture of angular momenta $`l-2,l-4,\dots`$. Multiplying by $`r^2`$ changes only the radial behavior, not the angular one. So in $`\mathrm{Sym}^l`$, these are polynomials of degree $`l`$ that "look like" lower-$`l`$ orbitals.

In the hydrogen atom, the angular functions of $`r^2\mathrm{Sym}^{l-2}`$ are present as states, labeled by their true angular momentum $`l-2,l-4,\dots`$, with their own radial functions. For example, in the shell $`n=3`$:
- $`l=2`$: five $`3d`$ orbitals, angular part from $`H_2`$;
- $`l=0`$: one $`3s`$ orbital, whose angular part is the constant, which is $`r^2`$ divided by $`r^2`$.

The quotient says only that $`r^2`$ isn't a sixth $`d`$ orbital; it doesn't say there's no $`s`$ orbital.


## Prompt 19

**Zvi:** So we already use them?

**Claude:**

Yes. The pieces removed from $`\mathrm{Sym}^l`$ are counted in the lower $`V`$'s, so every state is used exactly once:
```math
\mathrm{Sym}^l(\mathbb{R}^3)=V_l\oplus r^2V_{l-2}\oplus r^4V_{l-4}\oplus\cdots
```
(with $`V_j\cong H_j`$).

**A beautiful version for the hydrogen shell.** All of shell $`n`$ (energy $`E_n`$) contains $`l=0,1,\dots,n-1`$, with $`\sum(2l+1)=n^2`$ orbitals. That's the same as the dimension of the harmonic polynomials of degree $`n-1`$ in **four** variables:
```math
\dim H_{n-1}(\mathbb{R}^4)=n^2,\qquad H_{n-1}(\mathbb{R}^4)\big|_{SO(3)}=H_0\oplus H_1\oplus\cdots\oplus H_{n-1}.
```
Fock showed in 1935 that this isn't a coincidence: in momentum space, the hydrogen problem is equivalent to free motion on the 3-sphere $`S^3\subset\mathbb{R}^4`$, and shell $`n`$ is the space of spherical harmonics of degree $`n-1`$ on $`S^3`$. The hidden symmetry group is $`SO(4)`$.

So in hydrogen, all angular momenta up to $`n-1`$ are "used" in the same shell, and they're all pieces of one irreducible object for $`SO(4)`$. That explains the accidental degeneracy of 3s, 3p and 3d: they're one representation of a larger symmetry, broken in other atoms.


## Prompt 20

**Zvi:** What would happen if the electron had a mass of the same order as the proton? That is, the atomic model would look more like a dipole and less like the solar system, meaning there is no single center, and instead both protons and electrons have identical orbits?

**Claude:**

The beautiful thing is that, for two bodies with a Coulomb force, nothing structural changes: the problem still reduces **exactly** to a one-body problem.

**Separation into center of mass and relative motion.** With masses $`m_1,m_2`$, set
```math
\mathbf R=\frac{m_1\mathbf r_1+m_2\mathbf r_2}{m_1+m_2},\qquad\mathbf r=\mathbf r_1-\mathbf r_2,\qquad\mu=\frac{m_1m_2}{m_1+m_2}.
```
The Hamiltonian splits into free motion of $`\mathbf R`$ and a hydrogen problem for $`\mathbf r`$ with the reduced mass $`\mu`$. So the orbitals $`s,p,d,\dots`$, the quantum numbers and the $`n^2`$ degeneracy are unchanged. Only the scales change: energies are proportional to $`\mu`$, sizes to $`1/\mu`$.

**Equal masses.** $`\mu=m/2`$, so energies are halved ($`E_n=-6.8\,\text{eV}/n^2`$ for electron-mass particles) and the atom is twice as large. Each particle's position relative to the center of mass is $`\pm\mathbf r/2`$, so the two particles have **identical orbitals, mirrored through the center**, as you describe: there's no nucleus, only a common center.

**This exists in nature.**
- **Positronium** (electron + positron): exactly this, with energy levels at half those of hydrogen, until it annihilates.
- **Excitons** in semiconductors: an electron and a hole with comparable effective masses form hydrogen-like states. In copper oxide, Rydberg series up to $`n\approx25`$ have been observed.
- **Muonium** and **protonium** are other variants.

**What would change: chemistry.** Hydrogen-like atoms would survive, but molecules wouldn't look the same. Chemistry depends on $`m_e/m_p\approx1/1836`$: nuclei are heavy and nearly classical, sitting at definite positions while electrons spread around them (the Born–Oppenheimer approximation). With comparable masses, the "nuclei" would be as delocalized as electrons, vibrational and electronic energies would be comparable, and molecules wouldn't have definite shapes. Crystals would likely melt by quantum fluctuations. A single atom stays exactly solvable; it's the rigidity of matter that depends on the mass ratio.

**On the dipole picture.** In a state of definite $`l`$, the average dipole moment is zero (by parity), so even the equal-mass atom isn't a permanent dipole; it has a fluctuating dipole, as hydrogen does.
