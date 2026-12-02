# Algebraic Topology

*Algebra — Algebraic Topology*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the Brouwer fixed-point theorem?

**Claude:**

The Brouwer fixed-point theorem says: **every continuous map from a closed ball to itself has a fixed point.**

**Statement.** Let $`D^n=\{x\in\mathbb{R}^n:\ \|x\|\le1\}`$. If $`f:D^n\to D^n`$ is continuous, there's $`x^*\in D^n`$ with $`f(x^*)=x^*`$.

**Intuition**
- $`n=1`$: a continuous function $`f:[-1,1]\to[-1,1]`$ must cross the diagonal $`y=x`$. This is the intermediate value theorem applied to $`f(x)-x`$.
- $`n=2`$: stir a cup of coffee (continuously, without lifting the surface); some point ends up where it started. Crumple a map of a country and drop it on the country: some point lies exactly above its own location.

**Proof idea (via retractions).** Suppose $`f`$ had no fixed point. For each $`x`$, draw the ray from $`f(x)`$ through $`x`$ until it hits the boundary sphere $`S^{n-1}`$, at a point $`r(x)`$. This gives a continuous map $`r:D^n\to S^{n-1}`$ that's the identity on $`S^{n-1}`$, a *retraction* of the ball onto its boundary. But no such retraction exists: in homology, the identity of $`S^{n-1}`$ would factor through $`D^n`$, so $`H_{n-1}(S^{n-1})\cong\mathbb{Z}`$ would factor through $`H_{n-1}(D^n)=0`$, which is impossible.

**Notes**
- The theorem is non-constructive in its classical proof, but there are combinatorial proofs via Sperner's lemma that also give algorithms for approximate fixed points (and the problem of finding one is PPAD-complete).
- It's used to prove the existence of Nash equilibria in game theory and of equilibria in economics.

![Left: a wavy curve crossing the dotted diagonal at marked fixed points. Right: a temperature curve and the antipodal difference curve crossing zero at marked points.](fig/algebra-algebraic-topology-p01-1.svg)

*Figure 1. Left: a continuous map of [0, 1] to itself must cross the diagonal, so it has a fixed point (Brouwer, n = 1). Right: for any continuous temperature on a circle, g(θ) = T(θ) − T(θ + π) changes sign (g(θ + π) = −g(θ)), so some pair of antipodal points has equal temperature (Borsuk–Ulam, n = 1).*


## Prompt 2

**Zvi:** The Brouwer fixed-point theorem is a topological theorem. Does this mean that it holds for any space that is topologically equivalent to $`D^n`$?

**Claude:**

Yes. The fixed-point property is a **topological invariant**: if $`X`$ is homeomorphic to $`D^n`$, every continuous $`g:X\to X`$ has a fixed point.

**Proof.** Let $`h:D^n\to X`$ be a homeomorphism. Given continuous $`g:X\to X`$, the map $`f=h^{-1}\circ g\circ h:D^n\to D^n`$ is continuous, so it has a fixed point $`x^*`$. Then $`g(h(x^*))=h(x^*)`$, so $`h(x^*)`$ is a fixed point of $`g`$.

**Examples of spaces with the fixed-point property** (all homeomorphic to a ball): any compact convex set in $`\mathbb{R}^n`$ with non-empty interior (a cube, a simplex, a filled ellipsoid); a closed square; the standard simplex used in game theory.

**Beyond homeomorphism.** The fixed-point property also holds for retracts of balls, and for some spaces not homeomorphic to balls (compact contractible polyhedra, by the Lefschetz fixed-point theorem). But it isn't a homotopy invariant: there are contractible spaces without it (Kinoshita's example). And spaces like the circle, the annulus or the torus lack it: rotations have no fixed points.


## Prompt 3

**Zvi:** Is the Borsuk–Ulam theorem equivalent to the Brouwer fixed-point theorem?

**Claude:**

They're closely related but not equivalent in strength: **Borsuk–Ulam implies Brouwer**, but not conversely in any simple way.

**Borsuk–Ulam theorem.** For every continuous map $`f:S^n\to\mathbb{R}^n`$, there's a point $`x`$ with $`f(x)=f(-x)`$. Equivalently, there's no continuous *odd* map $`g:S^n\to S^{n-1}`$ (odd meaning $`g(-x)=-g(x)`$).

**Popular forms:** at any moment there are two antipodal points on Earth with the same temperature and the same pressure ($`n=2`$); the ham sandwich theorem (any three solids in space can be bisected simultaneously by one plane); the necklace-splitting theorem.

**Borsuk–Ulam implies Brouwer.** If $`f:D^n\to D^n`$ had no fixed point, the retraction $`r:D^n\to S^{n-1}`$ from the previous answer would exist. Identify $`D^n`$ with the upper hemisphere of $`S^n`$, and define $`g:S^n\to S^{n-1}`$ by $`g(x)=r(x)`$ on the upper hemisphere and $`g(x)=-r(-x)`$ on the lower one. On the equator both formulas agree ($`r`$ is the identity there, and the equator is invariant under $`x\mapsto-x`$), so $`g`$ is a continuous odd map $`S^n\to S^{n-1}`$, contradicting Borsuk–Ulam.

**Why not the converse.** Brouwer is about maps of a ball and doesn't involve the antipodal symmetry, which is the essential ingredient of Borsuk–Ulam. Borsuk–Ulam is equivalent to other "$`\mathbb{Z}/2`$-equivariant" results (Tucker's lemma, the Lyusternik–Schnirelmann theorem on covering spheres by closed sets), while Brouwer is equivalent to Sperner's lemma and the no-retraction theorem.


## Prompt 4

**Zvi:** But the claim $`f(-x)=f(x)`$ is not a topological claim. It has a numerical flavor that is sensitive to stretching and contraction, which topology ignores. Can you formulate the Borsuk–Ulam theorem in topological terms?

**Claude:**

That's a sharp point: the antipodal map $`x\mapsto-x`$ uses the linear structure of $`\mathbb{R}^{n+1}`$, so "$`f(-x)=f(x)`$" isn't a purely topological condition on the sphere as a topological space.

What *is* topological is the antipodal map as an **involution**: a continuous map $`a:S^n\to S^n`$ with $`a\circ a=\mathrm{id}`$ and no fixed points (a *free* involution). The right topological setting is the category of spaces with a free $`\mathbb{Z}/2`$-action and equivariant maps. In that language:

**Borsuk–Ulam (equivariant form).** There's no continuous map $`g:S^n\to S^{n-1}`$ with $`g(-x)=-g(x)`$, that is, no $`\mathbb{Z}/2`$-equivariant map from $`(S^n,\text{antipodal})`$ to $`(S^{n-1},\text{antipodal})`$.

This statement is invariant under equivariant homeomorphisms, and it doesn't depend on distances: stretching the sphere doesn't change it, as long as the involution is carried along. The topological content is captured by the **$`\mathbb{Z}/2`$-index**: the sphere $`S^n`$ with the antipodal action has index $`n`$, and an equivariant map can't lower the index.


## Prompt 5

**Zvi:** Your reformulation is not topological as well, since the point $`-x`$ is not well-defined topologically!

**Claude:**

You're right: I still wrote $`-x`$, which uses the embedding in $`\mathbb{R}^{n+1}`$. To be fully topological, the involution must be part of the data rather than defined from coordinates. Let me state it that way.

**Data.** A topological space $`X`$ together with a **free involution** $`\tau:X\to X`$ (continuous, $`\tau\circ\tau=\mathrm{id}`$, no fixed points). Similarly $`(Y,\sigma)`$.

**Equivariant maps.** A continuous $`g:X\to Y`$ with $`g\circ\tau=\sigma\circ g`$.

**Borsuk–Ulam, topologically.** If $`(X,\tau)`$ is equivariantly homeomorphic to the sphere $`S^n`$ with its antipodal involution, then:
1. for every continuous $`f:X\to\mathbb{R}^n`$ there's $`x\in X`$ with $`f(x)=f(\tau(x))`$;
2. there's no equivariant map $`(X,\tau)\to(S^{n-1},\sigma)`$ for $`\sigma`$ the antipodal involution of $`S^{n-1}`$.

In statement 1 the target $`\mathbb{R}^n`$ appears, but only its topology and the ability to compare $`f(x)`$ with $`f(\tau x)`$ matter; statement 2 is entirely in terms of spaces with involutions. Now nothing refers to coordinates or distances, and the theorem is invariant under any homeomorphism that carries the involution along.


## Prompt 6

**Zvi:** We can make the Borsuk–Ulam theorem topological by assuming a continuous bijection 
```math
f: S^{n} \rightarrow X
```

Use this function to define the antipode point of each $`x\in S^{n}`$. Can you formulate the Borsuk–Ulam theorem in that language?

**Claude:**

Good: a continuous bijection $`f:S^n\to X`$ from the sphere (compact) to a Hausdorff space $`X`$ is automatically a homeomorphism, so this transports everything from the sphere to $`X`$.

**Defining the antipode on $`X`$.** For $`y\in X`$, let
```math
\tau(y)=f\big(-f^{-1}(y)\big),
```
that is, $`\tau=f\circ a\circ f^{-1}`$, where $`a`$ is the antipodal map of the sphere. Then $`\tau`$ is a free involution on $`X`$: $`\tau\circ\tau=f\circ a\circ a\circ f^{-1}=\mathrm{id}`$, and $`\tau(y)\ne y`$ because $`a`$ has no fixed points.

**Borsuk–Ulam on $`X`$.** For every continuous $`g:X\to\mathbb{R}^n`$, there's $`y\in X`$ with
```math
g(y)=g(\tau(y)).
```
*Proof:* apply the classical theorem to $`g\circ f:S^n\to\mathbb{R}^n`$: there's $`x\in S^n`$ with $`g(f(x))=g(f(-x))`$. With $`y=f(x)`$, $`f(-x)=f(a(f^{-1}(y)))=\tau(y)`$.

Written in terms of points of the sphere: $`g(f(x))=g(f(-x))`$ for some $`x`$, so the antipode on $`X`$ of the point $`f(x)`$ is $`f(-x)`$. The statement about $`X`$ is the first form, where the involution $`\tau`$ is intrinsic to $`X`$ once $`f`$ is chosen.


## Prompt 7

**Zvi:** It is still not good. You need to replace

```math
-\Phi(x)
```

by $`\tau(\Phi(x))`$

**Claude:**

Agreed: writing the statement on $`X`$ with $`\tau`$ throughout, so that $`g(y)=g(\tau(y))`$ with $`y=\Phi(x)`$ and $`\tau(\Phi(x))=\Phi(-x)`$, is the clean form, and it makes clear that the only structure used is the involution, not the minus sign.

This also suggests the strongest topological version, which is true and worth stating: **Borsuk–Ulam holds for every free involution on a space homeomorphic to $`S^n`$**, not only for involutions conjugate to the antipodal one via some $`\Phi`$.

**Statement.** Let $`X`$ be homeomorphic to $`S^n`$ and let $`\tau`$ be *any* free involution on $`X`$. Then every continuous $`g:X\to\mathbb{R}^n`$ has a point $`y`$ with $`g(y)=g(\tau(y))`$.

**Why this is stronger.** In low dimensions every free involution on $`S^n`$ is conjugate to the antipodal map, so nothing new happens. But in higher dimensions there are "exotic" free involutions on spheres, not conjugate to the antipodal map. The theorem still holds for them, because the proof only uses the cohomological index: for any free involution on a space with the mod-2 cohomology of $`S^n`$, the $`\mathbb{Z}/2`$-index is $`n`$ (a result in the spirit of Conner and Floyd's work on fixed points and equivariant maps, using Smith theory and Stiefel–Whitney classes of the double cover $`X\to X/\tau`$).

So the fully topological content of Borsuk–Ulam is: *for a free $`\mathbb{Z}/2`$-space whose underlying space is an $`n`$-sphere, no equivariant map to $`S^{n-1}`$ exists*, regardless of which free involution is used. That's the version in which neither coordinates nor a chosen homeomorphism appear.


## Prompt 8

**Zvi:** What about an equivalent theorem for the $`n`$-dimensional torus

```math
T^n=(S^1)^n
```


**Claude:**

For the torus the situation is genuinely different: there's no Borsuk–Ulam theorem of the same strength, because tori have free involutions with small index.

**A natural involution fails.** Let $`\tau(\theta_1,\dots,\theta_n)=(\theta_1+\pi,\theta_2,\dots,\theta_n)`$, a free involution on $`T^n`$ (shifting the first circle by half a turn). The map $`g:T^n\to\mathbb{R}^2`$, $`g(\theta)=(\cos\theta_1,\sin\theta_1)`$, satisfies $`g(\tau\theta)=-g(\theta)\ne g(\theta)`$ everywhere. So even for maps to $`\mathbb{R}^2`$ (let alone $`\mathbb{R}^n`$), there's no point with $`g(\theta)=g(\tau\theta)`$. The reason is that $`(T^n,\tau)`$ maps equivariantly onto the circle with its antipodal map, so its $`\mathbb{Z}/2`$-index is only 1, regardless of $`n`$.

**What does hold on tori**
1. **Index-1 Borsuk–Ulam:** for every free involution on $`T^n`$ and every $`g:T^n\to\mathbb{R}`$, there's a point with $`g(x)=g(\tau x)`$ (apply the intermediate value theorem to $`g-g\circ\tau`$ along a path from $`x`$ to $`\tau x`$). That's the most one can say in general.
2. **Lefschetz fixed-point theorem:** a map $`f:T^n\to T^n`$ induces an integer matrix $`A`$ on $`H_1(T^n)=\mathbb{Z}^n`$, and if $`\det(I-A)\ne0`$ then $`f`$ has a fixed point; in fact the number of fixed points is at least $`|\det(I-A)|`$ (Nielsen theory gives this lower bound on tori). This replaces Brouwer: the torus doesn't have the fixed-point property (rotations), but maps "far from the identity" in homology must have fixed points.
3. **Involutions with more structure:** for the involution $`x\mapsto-x`$ on $`T^n=\mathbb{R}^n/\mathbb{Z}^n`$, which has $`2^n`$ fixed points (not free), there are results about maps that respect it, and more refined "Borsuk–Ulam properties" for tori with various free involutions have been studied, classifying which involutions and target dimensions allow such a theorem.

So the sphere is special: its free involutions have the maximal index $`n`$, which is what powers Borsuk–Ulam, while the torus's free involutions can always be "unwound" through one circle.
