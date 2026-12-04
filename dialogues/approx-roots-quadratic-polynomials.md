# Roots of Quadratic Polynomials

*Approximation — Roots of Quadratic Polynomials*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I'd like to understand what $`\sqrt{2}`$ is.

**Claude:**

$`\sqrt2`$ is the positive number whose square is 2. That sounds simple, but it hides three different questions: what it is geometrically, why it isn't a fraction, and how to compute it.

**Geometrically,** it's the length of the diagonal of a unit square (Pythagoras: $`1^2+1^2=d^2`$). Equivalently, it's the side of a square of area 2, which is twice the unit square.

**It's irrational.** Suppose $`\sqrt2=p/q`$ in lowest terms. Then $`p^2=2q^2`$, so $`p`$ is even, $`p=2r`$, so $`4r^2=2q^2`$, $`q^2=2r^2`$, and $`q`$ is even too, contradicting lowest terms. The Pythagoreans' discovery that the diagonal and side of a square have no common measure was a crisis for Greek mathematics, which had assumed that all magnitudes were ratios of whole numbers.

**So what *is* it?** Since it isn't a fraction, it has to be defined by a process or a cut:
- *Dedekind:* $`\sqrt2`$ is the cut that splits the rationals into $`\{q:q<0\text{ or }q^2<2\}`$ and $`\{q>0: q^2>2\}`$.
- *Cauchy:* $`\sqrt2`$ is the limit of a sequence of rationals whose squares approach 2.

**Computing it: the Babylonian (Heron's) method.** Start with any guess $`x_0>0`$ and repeat
```math
x_{n+1}=\frac12\Big(x_n+\frac{2}{x_n}\Big).
```
From $`x_0=1`$: $`1.5,\ 1.41\overline{6},\ 1.414215686\ldots,\ 1.41421356237469\ldots`$ The number of correct digits roughly doubles at each step. The idea: if $`x`$ is too big, $`2/x`$ is too small, and their average is closer. A Babylonian tablet (YBC 7289, about 1800 BCE) shows $`\sqrt2\approx1.41421296`$, correct to about six decimal places.


## Prompt 2

**Zvi:** I am interested in the computational issue of $`\sqrt{2}`$. I'd like to interpret the formula that you presented as a two-step algorithm. The idea is to approximate the square whose area of the square is 2 and the perimeter is $`4 \sqrt{2}`$ by a sequence of rectangles which have the area of 2 and in each step the length of the rectangles becomes closer to $`\sqrt{2}`$. Can you develop this idea?

**Claude:**

Yes, this is a lovely way to see the Babylonian formula as a geometric algorithm.

**The rectangles.** Every rectangle of area 2 has sides $`a`$ and $`2/a`$. Its perimeter is $`2(a+2/a)`$, and by the AM–GM inequality,
```math
\frac{a+2/a}{2}\ge\sqrt{a\cdot\frac2a}=\sqrt2,
```
with equality iff $`a=\sqrt2`$. So among all rectangles of area 2, the square has the smallest perimeter, $`4\sqrt2`$. "Finding $`\sqrt2`$" means finding the rectangle of area 2 with minimal perimeter.

**The two-step algorithm.** Given a rectangle with sides $`a`$ and $`b=2/a`$:
1. **Average the sides:** $`a'=\dfrac{a+b}{2}`$ (the arithmetic mean).
2. **Restore the area:** $`b'=\dfrac{2}{a'}`$ (which equals the harmonic mean $`\dfrac{2ab}{a+b}`$, since $`ab=2`$).

The new rectangle has area 2 and is closer to a square. The sides always bracket the answer, $`b'\le\sqrt2\le a'`$, so each step gives an interval containing $`\sqrt2`$.

**Example, starting from the $`2\times1`$ rectangle**

| step | long side $`a`$ | short side $`b`$ | half-perimeter $`a+b`$ |
|---|---|---|---|
| 0 | 2 | 1 | 3 |
| 1 | 1.5 | 1.3333… | 2.8333… |
| 2 | 1.416666… | 1.411764… | 2.828431… |
| 3 | 1.414215686 | 1.414211438 | 2.828427124 |

$`4\sqrt2/2=2\sqrt2=2.828427124\ldots`$, reached to nine digits in three steps.

**Why it's so fast.** With $`a=\sqrt2+e`$, the new long side is $`a'=\sqrt2+\dfrac{e^2}{2a}`$. The error is squared at each step (quadratic convergence). This is Newton's method for $`f(x)=x^2-2`$, but the rectangle picture explains it without calculus: the arithmetic mean overshoots by exactly the amount the harmonic mean undershoots, to first order.


## Prompt 3

**Zvi:** So the product of two numbers (for example, $`a\times b`$) is the area of a rectangle with sides $`a`$ and $`b`$. And finding the square root of a number translates, in geometric language, into finding a square whose area is $`x`$ and whose perimeter is $`4\sqrt{x}`$. We will try to translate the search for the square root of a number into an algorithm that looks for such a square. The idea is to start with a rectangle with sides $`x`$ and $`y=1`$. Notice that the area of the rectangle is $`x`$ and its perimeter is $`2 (x + 1)`$. We now try to make the rectangle a bit more square by changing the lengths of its sides as follows:

```math
x\leftarrow \frac{1+x}{2},\qquad
y\leftarrow \frac{2x}{1+x}.
```

Let us call these two transformations $`\mathit{myroot}(x,y)`$.
Note that the product of the new sides is

```math
x \times y= \frac{1+x}{2} \times \frac{2x}{1+x}=x
```

So the area of the rectangle after applying eqrefeq:rescale remains $`x`$, and the sides become more nearly equal, so the process converges to $`\sqrt{x}`$.
Now we may compose $`\mathit{myroot}`$ with itself, i.e.,

```math
\mathit{myroot}^{2}(x,y)=\mathit{myroot}(\mathit{myroot}(x,y)).
```

In general, we can define the $`n`$th power of $`\mathit{myroot}`$ by induction:

```math
\mathit{myroot}^{n+1}(x,y)=\mathit{myroot}(\mathit{myroot}^{n}(x,y)).
```

We can then define

```math
\sqrt{x}=\lim_{n\rightarrow \infty} \mathit{myroot}^{n}(x,1).
```

Using this definition, can you solve the quadratic equation

```math
x^2 + b x +c =0
```

You may assume that both roots are real.

**Claude:**

Your construction works, with one small correction needed so that it can be iterated. As written, the update $`y\leftarrow\frac{2x}{1+x}`$ uses $`y=1`$; after the first step $`y\ne1`$, so the general step must use the current $`y`$:
```math
\mathit{myroot}(x,y)=\Big(\frac{x+y}{2},\ \frac{2xy}{x+y}\Big).
```
The product is preserved, $`\frac{x+y}2\cdot\frac{2xy}{x+y}=xy`$, so starting from $`(X,1)`$ every rectangle has area $`X`$, and both sides converge to $`\sqrt X`$.

**Solving $`x^2+bx+c=0`$ with it.** Completing the square,
```math
x^2+bx+c=\Big(x+\frac b2\Big)^2-\Big(\frac{b^2}{4}-c\Big),
```
so the roots are $`x=-\dfrac b2\pm\sqrt D`$ with $`D=\dfrac{b^2}{4}-c\ge0`$ (real roots). Using your definition of the square root,
```math
x_{1,2}=-\frac b2\pm\lim_{n\to\infty}\pi_1\big(\mathit{myroot}^n(D,1)\big),
```
where $`\pi_1`$ takes the first coordinate (either coordinate works, since both converge to $`\sqrt D`$).

**Example.** $`x^2-2x-1=0`$: $`b=-2`$, $`c=-1`$, $`D=1+1=2`$, so $`x=1\pm\sqrt2`$, with $`\sqrt2`$ computed by the rectangles from the previous answer. After three steps, $`x\approx2.414214`$ and $`-0.414214`$.

**A practical bonus.** The algorithm gives an interval at every step: $`\pi_2\le\sqrt D\le\pi_1`$, so you always know how accurate the computed roots are.


## Prompt 4

**Zvi:** No! I don't want you to use the famous quadratic formula. I want you to develop this formula using the idea above. The idea is to shift the parabola so that it is symmetric about the vertical axis, i.e., to cancel the linear term of

```math
x^2 + b x +c
```

and transform the equation to

```math
z^2=\frac{b^2}{4}-c
```


**Claude:**

Understood: derive it from the geometry instead of quoting it. Here's the derivation using only the shift and the rectangle algorithm.

**Step 1: shift the parabola.** The parabola $`y=x^2+bx+c`$ is symmetric about its vertex. Substitute $`x=z+h`$ and choose $`h`$ to kill the linear term:
```math
(z+h)^2+b(z+h)+c=z^2+(2h+b)z+(h^2+bh+c).
```
The linear term vanishes when $`2h+b=0`$, i.e. $`h=-\dfrac b2`$. Then the constant is $`\dfrac{b^2}{4}-\dfrac{b^2}{2}+c=c-\dfrac{b^2}4`$, and the equation becomes
```math
z^2=\frac{b^2}{4}-c .
```
In the new coordinate, the parabola is symmetric about the vertical axis $`z=0`$.

**Step 2: a square of known area.** The equation $`z^2=D`$ with $`D=\dfrac{b^2}{4}-c`$ asks for the side of a square of area $`D`$. Now apply the rectangle algorithm: start with the $`D\times1`$ rectangle and run $`\mathit{myroot}`$. The limit is the side $`s`$, and the two solutions are $`z=\pm s`$, symmetric because the shifted parabola is.

**Step 3: shift back.** $`x=z+h=-\dfrac b2\pm s`$.

So the whole solution is a translation (to make the problem symmetric), a geometric square-root computation (to find the side of a square), and a translation back. The formula is the record of these three steps, not something to memorize.


## Prompt 5

**Zvi:** Can you now replace the notation

```math
\lim_{n\rightarrow \infty } \mathit{myroot}^{n}(x,1)
```

to get the famous quadratic formula?

**Claude:**

Yes. Define the symbol
```math
\sqrt D:=\lim_{n\to\infty}\mathit{myroot}^n(D,1)\qquad(D\ge0),
```
meaning the common limit of the two sides. Then the solution from the previous answer, $`x=-\dfrac b2\pm\sqrt{\dfrac{b^2}{4}-c}`$, can be rewritten by pulling $`\frac14`$ out of the root, $`\sqrt{\frac{b^2-4c}{4}}=\frac12\sqrt{b^2-4c}`$:
```math
x_{1,2}=\frac{-b\pm\sqrt{b^2-4c}}{2}.
```
For a general quadratic $`ax^2+bx+c=0`$, divide by $`a`$ first, and you get the familiar
```math
x_{1,2}=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.
```

**What the notation hides.** The symbol $`\sqrt{\ }`$ looks like a single operation, but in your setting it's an infinite algorithm: an unbounded sequence of rectangles. The quadratic formula is therefore "solve exactly, except for one limit," and all the infinity is packed into the root sign. That's why the formula is exact but every numerical use of it is an approximation.


## Prompt 6

**Zvi:** Can you develop the continued fraction of $`\sqrt{2}`$ in our context?

**Claude:**

Yes, and the rectangle picture gives continued fractions naturally, through a different operation: instead of averaging the sides, **cut off squares**.

**The algorithm (anthyphairesis).** Take a rectangle with sides $`\sqrt2`$ and $`1`$.
1. Cut off as many unit squares as fit: one, leaving a $`1\times(\sqrt2-1)`$ rectangle.
2. In the remaining rectangle, cut off squares of side $`\sqrt2-1`$: two fit, since $`1/(\sqrt2-1)=\sqrt2+1\approx2.414`$, leaving a rectangle with the same proportions as the one in step 2.

Because the rectangle reproduces itself, "two squares" repeats forever:
```math
\sqrt2=1+\cfrac{1}{2+\cfrac{1}{2+\cfrac{1}{2+\dots}}}=[1;2,2,2,\dots].
```

**Algebraic derivation.** From $`x^2=2`$: $`(x-1)(x+1)=1`$, so $`x=1+\dfrac{1}{1+x}`$. Substituting the equation into itself gives the continued fraction.

**Convergents:** $`1,\ \dfrac32,\ \dfrac75,\ \dfrac{17}{12},\ \dfrac{41}{29},\ \dfrac{99}{70},\ \dfrac{239}{169},\ \dfrac{577}{408},\dots`$ They satisfy the Pell equation $`p^2-2q^2=\pm1`$.

**Connection with the averaging algorithm.** Starting from the $`2\times1`$ rectangle, $`\mathit{myroot}`$ produced $`\frac32,\ \frac{17}{12},\ \frac{577}{408}`$: these are the convergents number 1, 3, 7, i.e. $`2^k-1`$. Each averaging step doubles the index of the convergent. Cutting off squares gains one convergent per step (linear convergence); averaging doubles (quadratic convergence). Both are rectangle algorithms; they just use different moves.

![Left: errors on a log axis falling ever faster. Right: points alternating above and below the dotted line at the square root of 2.](fig/approx-roots-quadratic-polynomials-p06-1.svg)

*Figure 1. Two ways to compute √2. Left: Heron's rule x → (x + 2/x)/2 converges quadratically (the error squares at each step until machine precision). Right: the convergents 1, 3/2, 7/5, 17/12, 41/29, … of the periodic continued fraction alternate around √2, each the best approximation for its denominator.*


## Prompt 7

**Zvi:** Can you generalize the continued fraction to general quadratic roots?

**Claude:**

Yes. The general result is **Lagrange's theorem (1770)**: the continued fraction of a real number is eventually periodic if and only if the number is a quadratic irrational, a root of an irreducible quadratic with integer coefficients. (Euler had proved the "if" direction.)

**The square-cutting algorithm for $`\sqrt D`$** ($`D`$ not a perfect square). Keep the current remainder in the form $`\dfrac{m+\sqrt D}{d}`$ with integers $`m,d`$:
```math
a_0=\lfloor\sqrt D\rfloor,\quad m_0=0,\ d_0=1;\qquad m_{k+1}=d_ka_k-m_k,\quad d_{k+1}=\frac{D-m_{k+1}^2}{d_k},\quad a_{k+1}=\Big\lfloor\frac{a_0+m_{k+1}}{d_{k+1}}\Big\rfloor .
```
Everything stays in integers, so the algorithm is exact. Since there are only finitely many possible pairs $`(m,d)`$, the sequence must repeat, which proves periodicity.

**Examples**
- $`\sqrt3=[1;\overline{1,2}]`$, $`\sqrt7=[2;\overline{1,1,1,4}]`$, $`\sqrt{13}=[3;\overline{1,1,1,1,6}]`$.
- The golden ratio, root of $`x^2=x+1`$: $`[1;1,1,1,\dots]`$, the slowest-converging continued fraction.
- For $`\sqrt D`$, the period is a palindrome followed by $`2a_0`$.

**For a general quadratic $`x^2+bx+c=0`$:** shift as before, $`x=-\dfrac b2+\sqrt{D}`$ with $`D=\dfrac{b^2}4-c`$. If $`b`$ is even, this is an integer shift of $`\sqrt D`$ and the continued fraction changes only in the first term. If $`b`$ is odd, write $`x=\dfrac{-b+\sqrt{b^2-4c}}{2}`$, which already has the form $`\dfrac{m+\sqrt{D'}}{d}`$, and the same algorithm applies.

**Why the period exists, geometrically:** at some step the leftover rectangle has the same shape as an earlier one. For quadratic irrationals there are only finitely many possible shapes in the algorithm, so repetition is forced.


## Prompt 8

**Zvi:** I'd like to understand how continued fractions of complex roots behave.

**Claude:**

The short answer is that a continued fraction with real (integer) terms can only converge to a real number, so complex roots need either complex terms or a different notion of convergence.

**Option 1: complex continued fractions.** Hurwitz (1887) defined continued fractions with Gaussian integers $`a+bi`$ as terms: at each step, subtract the nearest Gaussian integer and invert. These converge to complex numbers, and an analogue of Lagrange's theorem holds: numbers that are quadratic over $`\mathbb{Q}(i)`$ have eventually periodic Hurwitz continued fractions.

**Option 2: stay real, and watch the iteration.** Take the self-substitution that produced the continued fraction of $`\sqrt2`$, a Möbius map $`x\mapsto\dfrac{\alpha x+\beta}{\gamma x+\delta}`$ with fixed points at the roots. Its behavior depends on the roots:
- two real roots: the iteration converges to one of them (the map is **hyperbolic**);
- a double root: it converges slowly, like $`1/n`$ (**parabolic**);
- complex roots: no real fixed point, and the iteration **rotates** forever without converging (**elliptic**).

So complex roots show up in a real continued fraction as perpetual rotation. That's what happens if you try the next question's equation.


## Prompt 9

**Zvi:** Can you develop the continuous fraction of $`i \sqrt{2}`$, without using $`i`$? Try to solve the equation

```math
x^2=-2
```


**Claude:**

Let's imitate the $`\sqrt2`$ derivation for $`x^2=-2`$.

**Find a self-substitution.** For $`\sqrt2`$ we wrote $`x=1+y`$ and solved for $`y`$. Here, $`x=1+y`$ gives
```math
(1+y)^2=-2\ \Longrightarrow\ y^2+2y+3=0\ \Longrightarrow\ y(2+y)=-3\ \Longrightarrow\ y=\frac{-3}{2+y}.
```
Substituting repeatedly:
```math
x=1-\cfrac{3}{2-\cfrac{3}{2-\cfrac{3}{2-\dots}}}
```
Everything is real; no $`i`$ appears.

**Check:** if $`x=1-\dfrac{3}{1+x}`$, then $`x(1+x)=(1+x)-3`$, so $`x+x^2=x-2`$, i.e. $`x^2=-2`$. ✓

**As an iteration.** The continued fraction is the orbit of the real Möbius map
```math
M(x)=1-\frac{3}{1+x}=\frac{x-2}{x+1}.
```
From $`x_0=1`$: $`x_1=-0.5`$, $`x_2=-5`$, $`x_3=1.75`$, $`x_4\approx-0.0909`$, $`x_5=-2.3`$, $`x_6\approx3.31`$, … The values jump around the whole real line.

(A simpler self-substitution, $`x=-2/x`$, also has $`x^2=-2`$ as its fixed-point equation, but its orbit just alternates between two values: $`x_0,\ -2/x_0,\ x_0,\dots`$)


## Prompt 10

**Zvi:** Great, but now I think the continuous fraction does not converge?

**Claude:**

Right, it doesn't converge, and we can say exactly what it does instead.

**The matrix of the map.** $`M(x)=\dfrac{x-2}{x+1}`$ corresponds to the matrix $`\begin{pmatrix}1&-2\\1&1\end{pmatrix}`$, with trace 2 and determinant 3. A real Möbius map is elliptic when $`\mathrm{tr}^2<4\det`$; here $`4<12`$, so it's elliptic: a rotation, with no real fixed point.

**The rotation angle.** The eigenvalues are $`1\pm i\sqrt2`$, with argument $`\varphi=\arctan\sqrt2\approx54.74^\circ`$. On the real projective line (which is a circle), $`M`$ is conjugate to rotation by $`2\varphi`$, and
```math
\cos2\varphi=\frac{1-2}{1+2}=-\frac13,\qquad2\varphi=\arccos\Big(-\frac13\Big)\approx109.47^\circ,
```
the tetrahedral angle, the angle between bonds in methane.

**Consequences**
- Since $`\cos2\varphi=-1/3`$ isn't one of $`0,\pm\frac12,\pm1`$, the angle isn't a rational multiple of $`\pi`$ (by Niven's theorem). So the orbit never repeats, and it's **dense** on the real line: it comes arbitrarily close to every real number, without converging to any.
- In the upper half-plane, $`M`$ is a hyperbolic rotation about the point $`i\sqrt2`$. The real line is the boundary circle, and the orbit travels around it. The "limit" $`i\sqrt2`$ is the **center of the rotation**, invisible on the real line but determined by it.

![Points alternating between two values on either side of zero.](fig/approx-roots-quadratic-polynomials-p10-1.svg)

*Figure 2. A fixed point of x → −2/x would satisfy x² = −2, so it would be ±i√2. With real numbers the iteration can never converge: it repeats with period 2 (here 0.7, −2.86, 0.7, …), which is the real shadow of a rotation in the complex plane.*


## Prompt 11

**Zvi:** So, if we restrict ourselves to real numbers and try to express imaginary numbers through them, the continued fraction does not converge but instead spirals around. So when we see a spiraling continued fraction, does it indicate an imaginary number?

**Claude:**

For this kind of continued fraction (a fixed recursion, i.e. iterating one real Möbius map), yes, and it's a precise equivalence:

| fixed points of the map | behavior of the real iteration |
|---|---|
| two distinct real numbers | converges (to the attracting one) |
| one double real number | converges slowly, error $`\sim1/n`$ |
| a complex-conjugate pair $`p\pm iq`$ | never converges; rotates around the circle $`\mathbb{R}\cup\{\infty\}`$ |

So rotating without converging **is** the real shadow of a complex number. The complex number can even be read off from real data: it's the center of the rotation in the upper half-plane, and the rotation angle is twice its argument in the sense above.

**Two caveats**
1. **Rotation can be periodic.** If the angle is a rational multiple of $`\pi`$, the orbit cycles finitely: $`x\mapsto-2/x`$ (angle $`\pi`$) has period 2. Spiraling is the irrational-angle case, which is the generic one.
2. **Non-convergence has other causes in other algorithms.** For the standard continued fraction algorithm (which extracts digits, rather than iterating a fixed map), non-periodicity just means the number isn't a quadratic irrational. And chaotic non-convergence occurs in nonlinear iterations, like Newton's method on polynomials with complex roots started on the real line, which behaves chaotically rather than rotating.

So the clean statement is: for a linear-fractional recursion, **elliptic rotation $`\Leftrightarrow`$ complex fixed points**. It's the same phenomenon as the oscillation of solutions of a linear recurrence whose characteristic roots are complex.


## Prompt 12

**Zvi:** I'd like to express the operation below using the same geometric idea, but with volume, area, and length instead of only area and length:

```math
\sqrt[3]{x}
```


**Claude:**

Yes. The 3D version replaces rectangles by boxes, and it uses exactly three kinds of mean: one for length, one for area, one for volume.

**The goal.** Among boxes $`a\times b\times c`$ with volume $`abc=x`$, the cube has the smallest total edge length and the smallest surface area. Its edge is $`\sqrt[3]x`$.

**Three means of a box.** For sides $`a,b,c`$:
```math
E_1=\frac{a+b+c}{3}\ \ (\text{mean edge}),\qquad E_2=\frac{ab+bc+ca}{3}\ \ (\text{mean face area}),\qquad E_3=abc\ \ (\text{volume}).
```

**The update.** Replace the box by
```math
(a,b,c)\ \longmapsto\ \Big(E_1,\ \frac{E_2}{E_1},\ \frac{E_3}{E_2}\Big):\quad\text{length},\ \frac{\text{area}}{\text{length}},\ \frac{\text{volume}}{\text{area}} .
```
The product is $`E_1\cdot\frac{E_2}{E_1}\cdot\frac{E_3}{E_2}=E_3`$, so the volume is preserved. By Newton's inequalities ($`E_1^2\ge E_2`$, $`E_2^2\ge E_1E_3`$), the new sides are ordered: $`E_1\ge E_2/E_1\ge E_3/E_2`$. This is the exact analogue of the 2D step, which is $`(a,b)\mapsto\big(E_1,\ E_2/E_1\big)`$ with $`E_2=ab`$ there.

**It works.** For $`x=2`$, starting from the box $`2\times1\times1`$, the longest and shortest sides after each step are:

| step | longest | shortest |
|---|---|---|
| 1 | 1.3333 | 1.2 |
| 2 | 1.261111 | 1.258741 |
| 3 | 1.2599214 | 1.2599207 |
| 4 | 1.25992104989491 | 1.25992104989484 |

The gap is about $`10^{-27}`$ after step 5 and $`10^{-55}`$ after step 6, converging to $`\sqrt[3]2=1.2599210498948731647\ldots`$ The convergence is quadratic, and the sides always bracket the cube root.

**A simpler variant** (Newton's method for $`z^3=x`$): replace the box $`a\times a\times\frac{x}{a^2}`$ by the one whose square face has side equal to the mean edge, $`a'=\frac13\big(2a+\frac{x}{a^2}\big)`$, and adjust the height to keep the volume. It also converges quadratically.


## Prompt 13

**Zvi:** It is well known that quadratic irrationals have periodic continued fractions. I'd like to extend the concept of a continued fraction to a two-dimensional continued fraction in such a way that cube roots have periodic two-dimensional continued fractions. Can you do that?

**Claude:**

This is a famous problem: **Hermite's problem** (1848). Hermite asked Jacobi for an algorithm, generalizing continued fractions, that would be periodic exactly for cubic irrationals, as Lagrange's theorem says for quadratics. It's still open in general. But there's a classical candidate, and it does what you want for $`\sqrt[3]2`$.

**The idea.** A cubic irrational $`\theta`$ lives in a 3-dimensional space over $`\mathbb{Q}`$, spanned by $`1,\theta,\theta^2`$. So instead of one number, expand a **pair** $`(x_1,x_2)`$, such as the fractional parts of $`\theta`$ and $`\theta^2`$, and at each step extract a pair of integer "digits."

**The Jacobi–Perron algorithm (Jacobi 1868, Perron 1907).** For $`(x_1,x_2)`$ with $`0< x_1<1`$, $`0\le x_2<1`$:
```math
b_1=\Big\lfloor\frac{x_2}{x_1}\Big\rfloor,\quad b_2=\Big\lfloor\frac{1}{x_1}\Big\rfloor;\qquad(x_1,x_2)\ \longmapsto\ \Big(\frac{x_2}{x_1}-b_1,\ \frac1{x_1}-b_2\Big).
```
In one dimension, the analogous step $`x\mapsto\frac1x-\lfloor\frac1x\rfloor`$ is the ordinary continued fraction. Geometrically, it's the box version of cutting squares from a rectangle: cut a box with edges in the ratio $`1:x_1:x_2`$ by the largest pieces of the smallest edge's size.

**What's known**
- Perron proved: if the expansion is periodic, then $`x_1,x_2`$ lie in a field of degree at most 3. So periodicity implies cubic.
- The converse, every cubic pair has a periodic expansion, is **not known**, and Hermite's problem in its full form remains open. Bernstein found infinite families of cubic irrationals with periodic expansions, and more recent work (for example Karpenkov's) gives algorithms that are periodic for some classes of cubic fields.

So I can't give you an algorithm proven to make *every* cube root periodic; nobody can, yet. But Jacobi–Perron gives a periodic expansion for $`\sqrt[3]2`$, as the next answer shows.


## Prompt 14

**Zvi:** Can you develop a two-dimensional continued fraction of the number $`\sqrt[3]{2}`$?

**Claude:**

Let $`\theta=\sqrt[3]2\approx1.259921`$, so $`\theta^2=\sqrt[3]4\approx1.587401`$. Start Jacobi–Perron with the fractional parts
```math
x_1=\theta-1\approx0.259921,\qquad x_2=\theta^2-1\approx0.587401 .
```

**The key identity.** Since $`\theta^3=2`$, we have $`(\theta-1)(\theta^2+\theta+1)=\theta^3-1=1`$, so
```math
\frac{1}{\theta-1}=\theta^2+\theta+1\approx3.847322 .
```

**Step 1.**
- $`x_2/x_1=\dfrac{\theta^2-1}{\theta-1}=\theta+1\approx2.2599`$, so $`b_1=2`$, remainder $`\theta-1`$.
- $`1/x_1=\theta^2+\theta+1\approx3.8473`$, so $`b_2=3`$, remainder $`\theta^2+\theta-2\approx0.847322`$.

New pair: $`(\theta-1,\ \theta^2+\theta-2)`$.

**Step 2.**
- $`x_2/x_1=\dfrac{\theta^2+\theta-2}{\theta-1}=\dfrac{(\theta+2)(\theta-1)}{\theta-1}=\theta+2\approx3.2599`$, so $`b_1=3`$, remainder $`\theta-1`$.
- $`1/x_1=\theta^2+\theta+1`$, so $`b_2=3`$, remainder $`\theta^2+\theta-2`$.

New pair: $`(\theta-1,\ \theta^2+\theta-2)`$, **the same as before**. So from here on, every step gives $`(3,3)`$:
```math
(\sqrt[3]2-1,\ \sqrt[3]4-1)\ \longrightarrow\ (2,3);\ \overline{(3,3)} .
```

I confirmed this with exact arithmetic in $`\mathbb{Q}(\sqrt[3]2)`$, representing numbers as $`a+b\theta+c\theta^2`$ with rational coefficients and comparing states exactly: pre-period of length 1, then period $`(3,3)`$ of length 1.


## Prompt 15

**Zvi:** Can you explain exactly what the period of the two-dimensional continued fraction of the number $`\sqrt[3]{2}`$ is?

**Claude:**

The period is the single pair of digits $`(3,3)`$, and it has an exact algebraic meaning: it encodes the **unit** $`\sqrt[3]2-1`$ of the ring $`\mathbb{Z}[\sqrt[3]2]`$.

**The step as a matrix.** In homogeneous coordinates $`v=(v_0,v_1,v_2)`$ with $`x_1=v_1/v_0`$, $`x_2=v_2/v_0`$, a Jacobi–Perron step with digits $`(b_1,b_2)`$ is linear:
```math
v'=\begin{pmatrix}0&1&0\\0&-b_1&1\\1&-b_2&0\end{pmatrix}v .
```
For the period $`(3,3)`$:
```math
A=\begin{pmatrix}0&1&0\\0&-3&1\\1&-3&0\end{pmatrix},\qquad\det A=1 .
```

**The periodic point is an eigenvector.** With $`\theta=\sqrt[3]2`$ and $`v=(1,\ \theta-1,\ \theta^2+\theta-2)`$,
```math
Av=(\theta-1)\,v .
```
(Check the last coordinate: $`1-3(\theta-1)=4-3\theta`$, and $`(\theta-1)(\theta^2+\theta-2)=\theta^3-3\theta+2=4-3\theta`$.) The characteristic polynomial of $`A`$ is
```math
\lambda^3+3\lambda^2+3\lambda-1=(\lambda+1)^3-2,
```
whose real root is $`\lambda=\sqrt[3]2-1\approx0.2599`$.

**Interpretation.** The eigenvalue $`\sqrt[3]2-1`$ is a unit (its inverse $`\theta^2+\theta+1`$ is also in $`\mathbb{Z}[\theta]`$), in fact a fundamental unit of $`\mathbb{Z}[\sqrt[3]2]`$. Periodicity happens because multiplying by this unit maps the state back to itself. This is the cubic analogue of the quadratic case, where the period of the continued fraction of $`\sqrt D`$ corresponds to a solution of Pell's equation, i.e. a unit of $`\mathbb{Z}[\sqrt D]`$. Dirichlet's unit theorem guarantees units exist in every cubic field, and Hermite's problem is precisely whether some algorithm always "finds" them through periodicity.

**A caution about generality.** The same algorithm isn't periodic for every cube root, at least not quickly. In my exact computations, $`\sqrt[3]n`$ with the start $`(\{\sqrt[3]n\},\{\sqrt[3]{n^2}\})`$ became periodic for $`n=2,3,5,7,9,10,12,17,28`$ (for $`n=17`$, pre-period 31 and period 61), but no period appeared within 150 steps for $`n=4,6,11,13,19,20`$. Even $`n=4`$, in the same field as $`n=2`$, showed no period with that starting pair: the starting vector matters.


## Prompt 16

**Zvi:** Can you write a program in Wolfram Mathematica that takes numbers $`n,m`$ and computes the period of the two-dimensional continued fraction of the root of $`x^3=n`$, using an $`m`$-step approximation?

**Claude:**

Here's a version that uses **exact arithmetic** in $`\mathbb{Q}(\sqrt[3]n)`$, which matters: with floating-point numbers the digits become garbage after a few dozen steps, and an exact period can't be detected.

Numbers $`a+b\,t+c\,t^2`$ with $`t=\sqrt[3]n`$ are stored as lists `{a, b, c}` of rationals. Floors are computed numerically, with precision increased until the floor is certain.

```mathematica
(* arithmetic in Q(t), t^3 = n; elements {a,b,c} = a + b t + c t^2 *)
mulK[n_][{a_, b_, c_}, {d_, e_, f_}] :=
  {a d + n (b f + c e), a e + b d + n c f, a f + b e + c d};

invK[n_][{a_, b_, c_}] :=
  LinearSolve[{{a, n c, n b}, {b, a, n c}, {c, b, a}}, {1, 0, 0}];

floorK[n_][x : {a_, b_, c_}] := Module[{p = 60, v},
  If[b == 0 && c == 0, Return[Floor[a]]];
  v = N[a + b n^(1/3) + c n^(2/3), p];
  While[Floor[v - 10^(-p/3)] =!= Floor[v + 10^(-p/3)],
    p = 2 p; v = N[a + b n^(1/3) + c n^(2/3), p]];
  Floor[v]];

(* one Jacobi-Perron step: returns {{b1, b2}, {x1', x2'}} *)
jpStep[n_][{x1_, x2_}] := Module[{ix1, q, b1, b2},
  ix1 = invK[n][x1];
  q = mulK[n][x2, ix1];
  b1 = floorK[n][q]; b2 = floorK[n][ix1];
  {{b1, b2}, {q - {b1, 0, 0}, ix1 - {b2, 0, 0}}}];

TwoDContinuedFractionPeriod[n_Integer?Positive, m_Integer?Positive] :=
 Module[{x1, x2, seen = <||>, digits = {}, i = 0, res, pre = None, period = {}},
  If[IntegerQ[n^(1/3)], Return["n is a perfect cube"]];
  x1 = {0, 1, 0}; x1 -= {floorK[n][x1], 0, 0};   (* frac(n^(1/3)) *)
  x2 = {0, 0, 1}; x2 -= {floorK[n][x2], 0, 0};   (* frac(n^(2/3)) *)
  While[i < m && ! KeyExistsQ[seen, {x1, x2}] && x1 =!= {0, 0, 0},
    seen[{x1, x2}] = i;
    res = jpStep[n][{x1, x2}];
    AppendTo[digits, res[[1]]];
    {x1, x2} = res[[2]]; i++];
  If[KeyExistsQ[seen, {x1, x2}],
    pre = seen[{x1, x2}]; period = Drop[digits, pre]];
  <|"Digits" -> digits, "PreperiodLength" -> pre, "Period" -> period|>]
```

Expected output for $`n=2`$ (from my exact computation in Python with the same algorithm):
```
TwoDContinuedFractionPeriod[2, 100]
<|"Digits" -> {{2, 3}, {3, 3}}, "PreperiodLength" -> 1, "Period" -> {{3, 3}}|>
```

Notes:
- `m` is the maximum number of steps; the loop stops early as soon as a state repeats exactly.
- Every digit is a pair `{b1, b2}`; there's no branch that returns a single number.
- I haven't run this Mathematica code; I ran the same algorithm in Python. Please test it, especially `floorK` (the `Return` inside `Module` should exit the function, which it does in a definition like this, but it's worth checking).
- Coefficients can grow quickly when there's no short period, so for large `m` the run may slow down.


## Prompt 17

**Zvi:** At some point I get a single number instead of two numbers; see the following output:
beginlstlisting
In[195]:= TwoDContinuedFractionPeriod[2, 100] Out[195]= <|"Digits" -> 1, 1, 3, 2, 1, 0, 5, 1, 1, 1, 1, 0, 4, 1, 1, 1, 1, 0, 8, 0, 1, 0, 14, 2, 1, 0, 10, 5, 2, 2, 1, 0, 4, 2, 12, 0, 2, 1, 3, 3, 2, 0, 1, 0, 3, 2, 4, 1, 1, 1, 1, 0, 2, 0, 14, 1, 3, 2, 12, 4, 1, 0, 15, 5, 3, 3, 1, 0, 4, 2, 534, 458, 1, 0, 1, 0, 5, 1, 1, 1, 1, 0, 121, 18, 1, 1, 2, 0, 2, 1, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, "PreperiodLength" -> 100, "Period" -> |
endlstlisting

**Claude:**

That output shows two separate problems, and both point to inexact arithmetic.

**1. The digits stop being trustworthy.** The pairs start small, but entries like `{534, 458}` and `{121, 18}` appear after about 35–40 steps. Huge partial quotients are the classic symptom of precision running out: when $`x_1`$ is computed with an error comparable to its size, $`1/x_1`$ becomes essentially random and large. With a finite-precision approximation of $`\sqrt[3]2`$ (an "$`m`$-step approximation"), every step consumes digits of accuracy, and after a few dozen steps nothing correct is left.

**2. The output switches from pairs to single numbers.** The tail `4, 4, 4, …` comes from a code path that emits one number per step. That happens when the algorithm degenerates: once the input has become (in effect) rational, one coordinate eventually becomes 0 or the pair becomes linearly dependent over $`\mathbb{Q}`$, and the code falls back to a one-dimensional expansion. The repeating 4's are an artifact of that fallback, not a property of $`\sqrt[3]2`$. A one-dimensional continued fraction $`[4;4,4,\dots]`$ is $`2+\sqrt5`$, which has nothing to do with $`\sqrt[3]2`$.

**3. Why no period was found.** Period detection compares states, and with rounded numbers states never repeat exactly, so the program reports pre-period 100 and an empty period.

**The fix** is exact arithmetic, as in the version above: represent numbers as $`a+b\theta+c\theta^2`$ with rational $`a,b,c`$, compute floors with enough precision to be certain, always emit pairs, and compare states exactly. With that, $`\sqrt[3]2`$ gives pre-period 1 and period $`\{3,3\}`$ immediately.

Also, the first digits in your output, `{1, 1}, {3, 2}, …`, differ from mine, `{2, 3}, {3, 3}`. That suggests the program uses a different starting pair or a different normalization of the Jacobi–Perron step. The period depends on both (for example, $`\sqrt[3]4`$ with my start shows no short period, even though it's in the same field), so it's worth checking which convention the code uses.


## Prompt 18

**Zvi:** I want to understand spinors: the topology, the Clifford algebra construction, and the physics.

**Claude:**

**The core idea.** A spinor is a "square root of a vector". The rotation group $`SO(3)`$ is not simply connected: its fundamental group is $`\mathbb Z/2`$, so it has a double cover, $`\mathrm{Spin}(3)=SU(2)`$. Spinors are vectors in representations of that cover that do not descend to $`SO(3)`$. The simplest is $`\mathbb C^2`$, where a rotation by the angle $`\theta`$ about the axis $`n`$ acts as
```math
\psi\ \mapsto\ e^{-i\theta\, n\cdot\sigma/2}\,\psi .
```
The half angle is the whole story: a rotation by $`2\pi`$ gives $`-1`$, and only a rotation by $`4\pi`$ returns the identity.

**Why "square root".** From a spinor $`\psi`$ we get an ordinary vector by a quadratic expression, $`v=\psi^\dagger\sigma\psi`$, and the sign of $`\psi`$ drops out. Algebraically this comes from the Clifford algebra: matrices $`\gamma_i`$ with $`\gamma_i\gamma_j+\gamma_j\gamma_i=2\delta_{ij}`$. They let Dirac (1928) take a square root of the Laplacian, $`D=\gamma\cdot\partial`$ with $`D^2=\nabla^2`$, and spinors are what $`D`$ acts on.

**The topology.** Encode a rotation as a vector: its direction is the axis and its length is the angle, up to $`\pi`$. This gives a solid ball of radius $`\pi`$, but a rotation by $`\pi`$ about $`n`$ equals a rotation by $`\pi`$ about $`-n`$, so antipodal points of the boundary are glued. The result is $`\mathbb{RP}^3`$.
- *The loop that cannot be shrunk.* Rotate about the $`z`$-axis from $`0`$ to $`2\pi`$. In the ball, we travel from the center to the north pole, jump to the south pole (the same point), and return to the center. Any deformation keeps the two boundary points antipodal, so the loop can never be pulled off the boundary. Going around twice gives two such crossings, which can be slid around the sphere to cancel. So $`\pi_1(SO(3))=\mathbb Z/2`$. This is the belt trick: a belt twisted by $`4\pi`$ can be untwisted with its ends held fixed, while a belt twisted by $`2\pi`$ cannot.
- *The cover.* The simply connected double cover is $`S^3`$, the unit quaternions, which is $`SU(2)`$. A unit quaternion $`q=\cos\frac\theta2+\sin\frac\theta2\,n`$ rotates an imaginary quaternion $`v`$ by $`v\mapsto qvq^{-1}`$, and $`q`$ and $`-q`$ give the same rotation. As $`\theta`$ runs from $`0`$ to $`2\pi`$, $`q`$ goes from $`1`$ to $`-1`$: an open path upstairs covers a closed loop downstairs.

**What a spinor is, then.** A spinor transforms under $`q`$ itself, not just under the rotation that $`q`$ induces. It remembers which path in $`SO(3)`$ we took, up to deformation. Quantum mechanics allows this because states are rays: a sign $`-1`$ is invisible on a single state but shows up in interference, which neutron interferometry experiments confirmed in 1975 (Rauch and coworkers; Werner and coworkers).

**In physics.** For spacetime, the cover of the Lorentz group is $`SL(2,\mathbb C)`$, which has two inequivalent two-dimensional representations: left-handed and right-handed Weyl spinors. A Dirac spinor is one of each. The Standard Model is built from Weyl spinors, and the weak force couples only to the left-handed ones. The $`-1`$ under a $`2\pi`$ rotation is tied to Fermi statistics by the spin-statistics theorem. The Clifford algebra, which explains where $`SU(2)`$ and the Pauli matrices come from and generalizes all this to any dimension, comes up again below; Cartan found spinors in 1913, in his classification of the representations of rotation groups, fifteen years before Dirac's equation.


## Prompt 19

**Zvi:** I like to treat the square root as an algorithm that we get from continued fractions.

**Claude:**

That viewpoint fits spinors remarkably well, because the continued fraction algorithm is already a spinor computation.

**The square root as a matrix.** Take
```math
J=\begin{pmatrix}0&2\\1&0\end{pmatrix},\qquad J^2=2I .
```
So $`J`$ is $`\sqrt2`$, realized as a matrix rather than as a number. The continued fraction $`\sqrt2=[1;2,2,2,\dots]`$ is the iteration of $`M=I+J=\begin{pmatrix}1&2\\1&1\end{pmatrix}`$ on an integer pair $`(p,q)`$:
```math
(1,1)\to(3,2)\to(7,5)\to(17,12)\to(41,29)\to\cdots
```
The ratio $`p/q`$ converges to the eigen-direction $`(\sqrt2,1)`$. Dirac did the same thing: no number satisfies $`(x\gamma_1+y\gamma_2)^2=x^2+y^2`$ linearly, but anticommuting matrices do. A Clifford algebra is the general machine for square roots that exist as matrices but not as scalars.

**The pair $`(p,q)`$ is the spinor.** Each continued fraction step is the matrix $`\begin{pmatrix}a&1\\1&0\end{pmatrix}`$, of determinant $`-1`$, so the products lie in $`GL(2,\mathbb Z)`$, and products of two steps lie in $`SL(2,\mathbb Z)\subset SL(2,\mathbb R)=\mathrm{Spin}(2,1)`$, the double cover of the Lorentz group in $`2+1`$ dimensions. (The matrix $`M`$ above also has determinant $`-1`$; its square $`\begin{pmatrix}3&4\\2&3\end{pmatrix}`$ lies in $`SL(2,\mathbb Z)`$.) The pair $`(p,q)`$ transforms linearly. The number $`x=p/q`$ is only its projective shadow, acted on by Möbius maps, and it cannot distinguish $`(p,q)`$ from $`(-p,-q)`$. That is the same $`\pm1`$ as before.

**From spinor to vector is quadratic.** From $`(p,q)`$ form
```math
(p^2-q^2,\ 2pq,\ p^2+q^2).
```
This is a null vector in $`2+1`$ dimensions, and for integers it is Euclid's parametrization of Pythagorean triples: $`(2,1)`$ gives $`(3,4,5)`$. Going back from the triple to $`(p,q)`$ requires a square root and leaves a sign undetermined.

**The dictionary:**
- real number $`x`$ $`\leftrightarrow`$ null direction (a point on the boundary circle);
- convergent pair $`(p,q)`$ $`\leftrightarrow`$ spinor;
- pair of continued fraction steps $`\leftrightarrow`$ element of the spin group;
- $`\sqrt d`$ with its periodic expansion (Lagrange) $`\leftrightarrow`$ fixed point of a hyperbolic element;
- Pell's equation $`p^2-dq^2=\pm1`$ $`\leftrightarrow`$ the invariant quadratic form.

So your algorithm does not compute $`\sqrt2`$ as a number; it computes a spinor orbit whose direction converges to it. Replace $`\mathbb Z`$ by the Gaussian integers and you get complex continued fractions in $`SL(2,\mathbb C)`$, the spin group of real $`3+1`$ spacetime.


## Prompt 20

**Zvi:** What I'd like to understand is the relationship between the input, which can be a tensor, and the output of the continued fraction algorithm, which we call spinors.

**Claude:**

The relationship is **factorization**: a tensor is a product of spinors, and the continued fraction algorithm is what factors it.

**Setup ($`2+1`$ dimensions).** A vector is a symmetric $`2\times2`$ matrix $`S=\begin{pmatrix}a&b\\b&c\end{pmatrix}`$, equivalently the quadratic form $`ax^2+2bxy+cy^2`$. Its Lorentz length is the determinant $`ac-b^2`$. The spin group acts by $`S\mapsto gSg^{\mathsf T}`$, while a spinor $`\psi=(p,q)`$ transforms by $`\psi\mapsto g\psi`$. So $`S`$ transforms like a product of two spinors, and that is what it is.

**Case 1: null input ($`ac=b^2`$).** Then $`S=\psi\psi^{\mathsf T}=\begin{pmatrix}p^2&pq\\pq&q^2\end{pmatrix}`$. Run the continued fraction on $`a/b=p/q`$. It terminates, and the last convergent in lowest terms is $`(p,q)`$ itself.
- Input $`(9,6,4)`$: $`9/6=[1;2]`$, and the output is $`(3,2)`$; indeed $`9=3^2`$ and $`4=2^2`$.
- The algorithm never took a square root. The direction of the spinor is rational in the tensor, and the Euclidean algorithm fixes the scale by coprimality. Only the sign $`\pm(p,q)`$ is left open.

**Case 2: spacelike input ($`b^2-ac>0`$).** Now $`S`$ is not a square, but it factors into two different spinors, $`S=\psi\otimes\chi`$ symmetrized. These are the two roots of the form: $`x^2-2y^2=(x-\sqrt2\,y)(x+\sqrt2\,y)`$, with roots $`\pm\sqrt2`$. The continued fraction is now infinite but periodic, and its period gives the matrix $`g=\begin{pmatrix}3&4\\2&3\end{pmatrix}`$: the substitution $`(x,y)\mapsto(3x+4y,\,2x+3y)`$ leaves $`x^2-2y^2`$ unchanged, because $`3^2-2\cdot2^2=1`$ is a solution of Pell's equation. The output spinors are the eigenvectors of $`g`$, namely $`(\pm\sqrt2,1)`$.

**Case 3: timelike input ($`b^2-ac<0`$).** The roots are complex conjugates, so $`S=\psi\otimes\bar\psi`$. The algorithm becomes Gauss's reduction of definite binary quadratic forms, and it terminates.

**Summary:**
- tensor = quadratic form; spinor = a linear factor of it;
- null vector $`\leftrightarrow`$ perfect square $`\leftrightarrow`$ finite continued fraction;
- spacelike $`\leftrightarrow`$ two real factors $`\leftrightarrow`$ periodic continued fraction;
- timelike $`\leftrightarrow`$ complex conjugate factors $`\leftrightarrow`$ reduction terminates;
- the discriminant $`b^2-ac`$ is what the square root is taken of.

Two caveats. The map goes cleanly one way (spinors to tensor, by multiplying), and the reverse loses a sign. And the arithmetic version, with integers and actual continued fractions, lives in $`2+1`$ dimensions; in $`3+1`$ dimensions the same picture holds with $`S`$ Hermitian, $`S=\psi\psi^\dagger`$ for null vectors, and the Gaussian integers in place of $`\mathbb Z`$.


## Prompt 21

**Zvi:** But what happens if we take a general tensor of dimension $`d`$? For $`d=1`$ it is a vector, for $`d=2`$ a matrix, and so on.

**Claude:**

Two things happen: the tensor first splits into irreducible pieces, and then each piece factors into more spinors. But the algorithm changes character beyond $`d=1`$.

**Step 1: split.** A vector carries two spinor indices, so a rank-$`d`$ tensor carries $`2d`$. Under the spin group it decomposes into pieces, each a totally symmetric spinor tensor, which is the same thing as a binary form (a homogeneous polynomial in $`x`$ and $`y`$). For $`d=2`$ in three dimensions, the 9 components split as $`5+3+1`$:
- the symmetric traceless part, a binary quartic;
- the antisymmetric part, a binary quadratic (a vector again);
- the trace, a scalar.

In general, the top piece of a rank-$`d`$ tensor is a binary form of degree $`2d`$.

**Step 2: factor.** A binary form of degree $`n`$ factors over $`\mathbb C`$ into $`n`$ linear factors, so that piece is a symmetrized product of $`n`$ spinors, unique up to scale and order. The vector, with $`n=2`$ and two spinors, is the first instance. Physicists know this as the Majorana star picture (Majorana 1932): a spin-$`j`$ state is $`2j`$ points on the sphere. In general relativity it is the Petrov classification: the Weyl curvature tensor is a symmetric spinor with four indices, so it has four principal null directions, and coinciding roots give the special types (Penrose and Rindler).

**Step 3: the algorithm.** This is where your viewpoint becomes essential rather than optional.
- $`n=2`$: the roots are quadratic irrationals, the continued fraction is periodic, and a finite matrix captures the answer.
- $`n\ge3`$: we can still compute the continued fraction of each real root exactly from the integer coefficients, but it is no longer periodic (Lagrange's theorem), and no pattern is known; it is not even known whether the partial quotients of $`\sqrt[3]2`$ are bounded. Whether a multidimensional continued fraction restores periodicity for cubic numbers is Hermite's problem from 1848. The Jacobi–Perron algorithm itself is known to be periodic only for some cubic numbers, but Karpenkov (2022) introduced a modification, the $`\sin^2`$-algorithm, and proved that it is periodic for all totally real cubic numbers (all three roots real). The case of a cubic with complex roots remains open.
- $`n\ge5`$: there is no general formula in radicals, so the roots exist only as outputs of an algorithm.
- The fully degenerate case $`(px+qy)^n`$, the analogue of a null vector, stays easy: the ratio of the first two coefficients is $`p/q`$, and the Euclidean algorithm returns $`(p,q)`$.

**A limit on the picture.** Complete factorization is special to $`SL(2)`$, that is, to spacetime dimensions 3 and 4. In higher dimensions a spinor has $`2^{\lfloor n/2\rfloor}`$ components, and a tensor is generally a sum of spinor products rather than a single product. Only special ones, Cartan's pure spinors (which correspond to null subspaces), factor cleanly.

Also, tensors always use an even number of spinor indices. An odd number gives spinorial objects, such as the spin-$`\frac32`$ field, which are not tensors.


## Prompt 22

**Zvi:** But I'd like to always take the square root. For general $`d`$ the algorithm needs to be periodic. What I'd like to understand is what the objects are.

**Claude:**

If you insist on square roots only, the objects change: you stop factoring polynomials of higher degree and instead take the square root of a **quadratic form in more variables**. That is exactly the Clifford algebra, and it comes with its own periodicity.

**Input.** A quadratic form $`Q`$ on an $`n`$-dimensional space, such as the metric. This is the only kind of object that has a square root in this sense.

**The square root.** Matrices $`\gamma_1,\dots,\gamma_n`$ with
```math
\Big(\sum_i x_i\gamma_i\Big)^2=Q(x)\,I .
```
For $`n=1`$ and $`Q(x)=2x^2`$ this is the matrix $`J`$ with $`J^2=2I`$ from before.

**Output.** The space that the $`\gamma`$'s act on: the spinors, of dimension $`2^{n/2}`$ for even $`n`$.

**Where rank-$`d`$ tensors enter.** This is the answer to your question about general $`d`$:
```math
\text{spinor}\otimes\text{spinor}=\bigoplus_{d}\ \big(\text{antisymmetric rank-}d\text{ tensors}\big).
```
For $`n=4`$: $`4\times4=16=1+4+6+4+1`$, a scalar, a vector, a 2-form, a 3-form, and a 4-form. These are the Dirac bilinears, where the rank-$`d`$ piece is $`\bar\psi\gamma_{a_1}\cdots\gamma_{a_d}\chi`$. So the spinor is not the square root of one tensor of one rank. It is the square root of the whole exterior algebra, all ranks $`d`$ at once, and the dimensions agree: $`2^{n/2}=\sqrt{2^n}`$.

The price is that only antisymmetric tensors appear. Symmetric tensors of higher rank are the ones that needed $`n`$-th roots.

**The periodic algorithm.** There are two candidates.
1. **Periodic in the dimension.** We build the $`\gamma`$'s recursively: going from $`n`$ to $`n+2`$ is one tensoring with Pauli matrices, the same step every time. Over the reals the pattern of algebras repeats with period 8 (Bott periodicity; Atiyah, Bott, and Shapiro 1964): $`Cl_{n+8}\cong Cl_n\otimes M_{16}(\mathbb R)`$. So the construction of the square root is itself a periodic algorithm. This part is standard mathematics.
2. **Periodic in the arithmetic sense**, like $`\sqrt2=[1;2,2,\dots]`$. There the period was a generator of the integer symmetries of the form $`x^2-2y^2`$ (Pell). For a general integral form $`Q`$, the analogue is the group of integer points of $`\mathrm{Spin}(Q)`$. Each element is a word in reflections, each reflection is a vector in the Clifford algebra, and a periodic expansion corresponds to a closed geodesic. This direction is real but much less developed; calling it "the continued fraction of $`Q`$" is my framing, not an established theory.


## Prompt 23

**Zvi:** Can you explain the Clifford algebra?

**Claude:**

**Definition.** Take a vector space $`V`$ with a quadratic form $`Q`$. The Clifford algebra $`Cl(V,Q)`$ is the freest algebra that contains $`V`$ and in which every vector squares to its length:
```math
v^2=Q(v).
```
Applying this to $`u+v`$ gives the working rule $`uv+vu=2\,u\cdot v`$. So for an orthogonal basis $`e_1,\dots,e_n`$, each $`e_i^2=Q(e_i)`$, and distinct basis vectors anticommute: $`e_ie_j=-e_je_i`$.

**Size.** With these rules, any product can be sorted into the form $`e_{i_1}\cdots e_{i_k}`$ with increasing indices. There are $`2^n`$ such products, one for each subset of the basis. As a vector space this is the exterior algebra, which is why all the antisymmetric ranks appeared before. The product is richer, though: for two vectors, $`uv=u\cdot v+u\wedge v`$, a scalar plus a 2-form.

**Small examples.**
- $`n=1`$, $`e^2=-1`$: the complex numbers.
- $`n=1`$, $`e^2=2`$ over $`\mathbb Q`$: the field $`\mathbb Q(\sqrt2)`$. Your continued fraction lives here.
- $`n=2`$, both squares $`-1`$: the quaternions, with $`e_1`$, $`e_2`$, $`e_1e_2`$ as $`i`$, $`j`$, $`k`$.
- $`n=3`$, all squares $`+1`$: the $`2\times2`$ complex matrices, with the $`e_i`$ represented by the Pauli matrices.

**Why it produces rotations by half angles.** A unit vector $`v`$ is invertible, and $`x\mapsto -vxv`$ is the reflection in the hyperplane perpendicular to $`v`$. Two reflections make a rotation, $`x\mapsto (uv)\,x\,(uv)^{-1}`$, and if $`u`$ and $`v`$ are $`\theta/2`$ apart, it rotates by $`\theta`$. In the algebra,
```math
uv=\cos\tfrac\theta2+\sin\tfrac\theta2\,B,\qquad B^2=-1,
```
where $`B`$ is the unit 2-form of the plane. Both $`uv`$ and $`-uv`$ give the same rotation. The products of an even number of unit vectors form the spin group, so the double cover falls out with no topology needed.

**Where spinors come from.** For even $`n`$, over $`\mathbb C`$, the Clifford algebra is isomorphic to the algebra of all $`N\times N`$ matrices, with $`N=2^{n/2}`$. The column vectors that these matrices act on are the spinors. Vectors act on spinors linearly (the $`\gamma`$ matrices), and rotations act by the half-angle elements above.

**The recursive construction.** Given $`\gamma_1,\dots,\gamma_n`$, we get $`n+2`$ of them:
```math
\gamma_i\otimes\sigma_3,\qquad 1\otimes\sigma_1,\qquad 1\otimes\sigma_2 .
```
Each step doubles the size of the matrices and is identical to the last. Starting from nothing, we get the Pauli matrices at $`n=2`$, the Dirac matrices (in their Euclidean form) at $`n=4`$, and so on. (I checked the anticommutation relations numerically up to $`n=6`$.) Over the reals, the type of algebra we get (real, complex, or quaternionic matrices) cycles with period 8.


## Prompt 24

**Zvi:** What algorithms do we have in the Clifford algebra?

**Claude:**

There are several, and one of them is the continued fraction you want.

**Computing in the algebra.**
- **Multiplication by sorting.** Encode a basis element $`e_{i_1}\cdots e_{i_k}`$ as an $`n`$-bit mask. The product of two basis elements is the XOR of their masks, and the sign is the parity of the swaps needed to sort them, times the squares of the repeated generators. Every product reduces to bit operations.
- **Matrix construction.** The recursive doubling, with Kronecker products of Pauli matrices, produces the $`\gamma`$'s for any $`n`$.
- **Diagonalizing $`Q`$.** Gram–Schmidt on the quadratic form gives the orthogonal generators to start from.

**Rotations.**
- **Factoring into reflections (Cartan–Dieudonné).** Every orthogonal map of an $`n`$-dimensional space is a product of at most $`n`$ reflections, and the constructive proof is Householder's algorithm (1958) from numerical linear algebra. Multiplying the reflection vectors in the Clifford algebra gives the spin element. This is how we lift a rotation to its spinor version.
- **Square root of a rotation.** For a rotor $`R`$, $`\sqrt R=(1+R)/|1+R|`$: one addition and one normalization halve the angle, with no trigonometry. (It fails only for $`R=-1`$, a rotation by $`2\pi`$, where $`1+R=0`$.)
- **Exponential and logarithm.** They convert between a 2-form (a plane and an angle) and a rotor, and they are used to interpolate rotations; quaternion slerp is the case $`n=3`$.

**Arithmetic: the part closest to your question.**
- **The Euclidean algorithm.** It works in the Gaussian integers and in the Hurwitz quaternions, which are integer versions of Clifford algebras. It gives unique factorization in the Gaussian integers, a weaker form of unique factorization in the Hurwitz quaternions (for a primitive quaternion, the factorization is unique up to units once the order of the prime norms is fixed), and a proof of Lagrange's four-squares theorem.
- **Clifford continued fractions.** Vahlen (1902) showed that the Möbius maps of $`n`$-dimensional space are $`2\times2`$ matrices with entries in a Clifford algebra, generalizing $`SL(2,\mathbb R)`$ and $`SL(2,\mathbb C)`$. Continued fractions with Clifford-number entries are then products of such matrices, exactly like the $`(p,q)`$ iteration. Beardon (2003) showed that Pringsheim's classical convergence theorem for complex continued fractions extends to all dimensions, both geometrically and for continued fractions whose coefficients lie in a Clifford algebra. How far periodicity theorems like Lagrange's extend there, I could not establish.

**Physics and computation.**
- **Free-fermion simulation.** An element of the spin group acts on a spinor with $`2^n`$ components, but it is determined by a $`2n\times2n`$ rotation matrix. So circuits built from such elements can be simulated classically in polynomial time. This is the mechanism behind Valiant's matchgates (2002), as Jozsa and Miyake (2008) explained in terms of fermions.

The Vahlen matrices seem to be the objects you are looking for: the pair $`(p,q)`$ keeps its role, but $`p`$ and $`q`$ become Clifford numbers.
