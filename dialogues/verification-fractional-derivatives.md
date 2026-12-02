# Fractional Derivatives

*Abstraction and Verification — Example: Fractional Derivatives*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you define the derivatives of a function $`f`$?

**Claude:**

The derivative of a function $`f`$ at a point $`x`$ is the limit of difference quotients:
```math
f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h},
```
when this limit exists. It measures the instantaneous rate of change of $`f`$ at $`x`$, and geometrically it's the slope of the tangent line to the graph.

**Higher derivatives** are defined by iteration: $`f''=(f')'`$, and in general $`f^{(n)}=\big(f^{(n-1)}\big)'`$. The second derivative can also be written directly as a limit of a second difference:
```math
f''(x)=\lim_{h\to0}\frac{f(x+h)-2f(x)+f(x-h)}{h^2},
```
when $`f`$ is twice differentiable.

**Properties**
- *Linearity:* $`(af+bg)'=af'+bg'`$.
- *Product rule:* $`(fg)'=f'g+fg'`$.
- *Chain rule:* $`(f\circ g)'=(f'\circ g)\,g'`$.
- *Locality:* $`f'(x)`$ depends only on the values of $`f`$ in an arbitrarily small neighborhood of $`x`$.

**Examples:** $`(x^n)'=nx^{n-1}`$, $`(e^x)'=e^x`$, $`(\sin x)'=\cos x`$.

The derivative can also be seen as an operator $`D`$ acting on functions, $`Df=f'`$, with $`D^n`$ the $`n`$-th derivative. That operator view is the natural starting point for asking what $`D^{1/2}`$ should mean.


## Prompt 2

**Zvi:** Can you define the half derivative of a function $`f`$?

**Claude:**

Yes. A half derivative is an operator $`D^{1/2}`$ such that applying it twice gives the ordinary derivative: $`D^{1/2}D^{1/2}f=f'`$. There are several standard definitions, which agree on many functions but differ in important details.

**Riemann–Liouville definition.** First define the fractional integral of order $`\alpha>0`$, with base point $`a`$:
```math
(I^{\alpha}_a f)(x)=\frac{1}{\Gamma(\alpha)}\int_a^x (x-t)^{\alpha-1}f(t)\,dt .
```
For $`\alpha=n`$ an integer, this is Cauchy's formula for repeated integration, so it generalizes "integrate $`n`$ times". Then
```math
D^{1/2}_a f(x)=\frac{d}{dx}\,I^{1/2}_a f(x)=\frac{1}{\Gamma(1/2)}\frac{d}{dx}\int_a^x\frac{f(t)}{\sqrt{x-t}}\,dt,
```
with $`\Gamma(1/2)=\sqrt\pi`$.

**Caputo definition.** Differentiate first, then integrate:
```math
{}^{C}\!D^{1/2}_a f(x)=\frac{1}{\sqrt\pi}\int_a^x\frac{f'(t)}{\sqrt{x-t}}\,dt .
```
It differs from Riemann–Liouville by a term involving $`f(a)`$:
```math
{}^{C}\!D^{1/2}_a f(x)=D^{1/2}_a f(x)-\frac{f(a)}{\sqrt{\pi(x-a)}} .
```

**Power functions** (with $`a=0`$). For $`\beta>-1`$:
```math
D^{1/2}x^{\beta}=\frac{\Gamma(\beta+1)}{\Gamma(\beta+1/2)}\,x^{\beta-1/2}.
```
Examples: $`D^{1/2}x=\dfrac{2}{\sqrt\pi}\sqrt{x}`$, and applying it again gives $`D^{1/2}\big(\tfrac{2}{\sqrt\pi}x^{1/2}\big)=1=(x)'`$. For a constant, Riemann–Liouville gives $`D^{1/2}1=\dfrac{1}{\sqrt{\pi x}}`$, while Caputo gives $`0`$.

**Grünwald–Letnikov definition.** A limit of generalized difference quotients:
```math
D^{1/2}_a f(x)=\lim_{h\to0^+}h^{-1/2}\sum_{k=0}^{\lfloor (x-a)/h\rfloor}(-1)^k\binom{1/2}{k}f(x-kh),
```
which agrees with Riemann–Liouville for reasonable $`f`$.

The essential new feature in every definition is the **base point** $`a`$: the half derivative depends on the values of $`f`$ on the whole interval $`[a,x]`$, not only near $`x`$.

![Three solid curves for the half derivatives of x, x squared and x cubed, with the original powers dotted.](fig/verification-fractional-derivatives-p02-1.svg)

*Figure 1. Half derivatives of x, x² and x³ with base point 0, from D$`^{1/2}`$x$`^β`$ = Γ(β+1)/Γ(β+½) x$`^{β−½}`$. Applying it twice gives the ordinary derivative; for powers the result looks local, but in general the half derivative depends on the whole interval from the base point.*


## Prompt 3

**Zvi:** Can you give a formula for the following expression when $`2n\in \mathbb{N}`$?

```math
\frac{\Gamma(n+1)}{\Gamma(n+1/2)}
```


**Claude:**

Yes. There are two cases, according to whether $`n`$ is an integer or a half-integer. I'll use the standard values
```math
\Gamma(m+1)=m!,\qquad \Gamma\!\left(m+\tfrac12\right)=\frac{(2m)!}{4^m\,m!}\sqrt\pi .
```

**Case 1: $`n=m`$ is an integer.**
```math
\frac{\Gamma(m+1)}{\Gamma(m+1/2)}=\frac{m!\cdot 4^m\,m!}{(2m)!\,\sqrt\pi}=\frac{4^m\,(m!)^2}{(2m)!\,\sqrt\pi}=\frac{4^m}{\sqrt\pi\binom{2m}{m}} .
```
Check: $`m=1`$ gives $`\frac{4}{2\sqrt\pi}=\frac{2}{\sqrt\pi}\approx1.128`$, which matches $`D^{1/2}x=\frac{2}{\sqrt\pi}x^{1/2}`$.

**Case 2: $`n=m+\tfrac12`$ is a half-integer.** Then $`\Gamma(n+1)=\Gamma(m+\tfrac32)`$ and $`\Gamma(n+\tfrac12)=\Gamma(m+1)=m!`$, so
```math
\frac{\Gamma(m+3/2)}{m!}=\frac{(2m+2)!\,\sqrt\pi}{4^{m+1}\,(m+1)!\,m!}=\frac{(2m+1)!!}{2^{m+1}\,m!}\sqrt\pi .
```
Check: $`m=0`$ ($`n=\tfrac12`$) gives $`\frac{\sqrt\pi}{2}\approx0.886`$.

**Numerical values**

| $`n`$ | $`\tfrac12`$ | $`1`$ | $`\tfrac32`$ | $`2`$ | $`\tfrac52`$ | $`3`$ |
|---|---|---|---|---|---|---|
| ratio | 0.886 | 1.128 | 1.329 | 1.505 | 1.662 | 1.805 |

**Asymptotics.** For large $`n`$, $`\frac{\Gamma(n+1)}{\Gamma(n+1/2)}\sim\sqrt{n}\,\big(1+\frac{1}{8n}+\cdots\big)`$, which is why the half derivative of $`x^n`$ is roughly $`\sqrt{n}\,x^{n-1/2}`$: halfway between $`x^n`$ and $`nx^{n-1}`$ in the size of the coefficient.


## Prompt 4

**Zvi:** So, for polynomials, we have a formula for the half derivative, and therefore it is local. In fact, half derivatives are local in the same way that derivatives are local. If we know that the function is analytic and we know all its derivatives at a point, we can compute the function everywhere using the Taylor series.

**Claude:**

I'd disagree with the conclusion, and the reason is instructive: having a formula for polynomials doesn't make the operator local.

**Where the formula comes from.** The formula $`D^{1/2}x^{\beta}=\frac{\Gamma(\beta+1)}{\Gamma(\beta+1/2)}x^{\beta-1/2}`$ is for the half derivative *with base point $`0`$*. With base point $`a`$, the half derivative of $`x^n`$ is different: expand $`x^n`$ in powers of $`(x-a)`$ and apply the formula to each $`(x-a)^k`$. So "the half derivative of a polynomial" isn't one thing: it depends on the base point, which is the non-locality in disguise.

**A direct test of locality.** An operator $`T`$ is local if $`Tf(x)`$ depends only on $`f`$ near $`x`$. Take two functions that agree on $`(x-\varepsilon,x+\varepsilon)`$ but differ on $`[0,x-\varepsilon]`$. For the ordinary derivative, $`f'(x)=g'(x)`$. For the half derivative,
```math
D^{1/2}_0 f(x)-D^{1/2}_0 g(x)=\frac{1}{\sqrt\pi}\frac{d}{dx}\int_0^{x-\varepsilon}\frac{f(t)-g(t)}{\sqrt{x-t}}\,dt\ \neq\ 0
```
in general. So the half derivative is not local.

**Analytic functions and Taylor series.** You're right that for an analytic function, all its derivatives at one point determine it everywhere (on a connected domain), so in principle one point determines $`D^{1/2}f`$ everywhere. But that's a property of the *class of functions* (rigidity of analytic functions), not of the *operator*. Any operator whatsoever, local or not, is determined on analytic functions by their Taylor coefficients at a point, because the function itself is. Locality is about what the operator needs to look at for general functions, and the half derivative needs the whole interval $`[a,x]`$.

A good way to see the difference: polynomials and analytic functions are too rigid to detect non-locality. Smooth functions with compact support, which are zero near $`x`$ but nonzero elsewhere, have zero ordinary derivative at $`x`$ and nonzero half derivative.


## Prompt 5

**Zvi:** According to Cauchy's integral formula, we can compute the derivative of a function using contour integrals. So, we can say that derivatives are also not local. Perhaps this means that there is no definition for half derivatives using the limit operation. But again, I am not sure about that.

**Claude:**

Interesting observation, but Cauchy's formula actually shows that derivatives *are* local, and it also explains why fractional derivatives aren't.

**Cauchy's formula.** For $`f`$ analytic inside and on a closed contour $`\Gamma`$ around $`z_0`$,
```math
f^{(n)}(z_0)=\frac{n!}{2\pi i}\oint_\Gamma\frac{f(z)}{(z-z_0)^{n+1}}\,dz .
```
The integral uses values of $`f`$ on the contour, which can be far from $`z_0`$. But by Cauchy's theorem, the contour can be shrunk to an arbitrarily small circle around $`z_0`$ without changing the value. So $`f^{(n)}(z_0)`$ depends only on $`f`$ in an arbitrarily small neighborhood: the derivative is local, and the contour integral is a convenient way of computing it, not a sign of non-locality.

**Why fractional orders differ.** Replace $`n`$ by a non-integer $`\alpha`$: the kernel $`(z-z_0)^{-\alpha-1}`$ is multi-valued, with a branch point at $`z_0`$. The contour can no longer be closed around $`z_0`$; it must go around a branch cut, which has to end somewhere, at the base point $`a`$. That's exactly where the dependence on the whole interval comes from. Deforming the contour into a Hankel contour wrapped around the cut from $`a`$ to $`z_0`$ gives back the Riemann–Liouville integral. So Cauchy's formula reveals the difference between integer and fractional orders: for integers the contour closes and shrinks; for fractions it can't.

**On a limit definition.** There *is* a limit definition of the half derivative, the Grünwald–Letnikov formula:
```math
D^{1/2}_a f(x)=\lim_{h\to0^+}h^{-1/2}\sum_{k=0}^{\lfloor (x-a)/h\rfloor}(-1)^k\binom{1/2}{k}f(x-kh).
```
For an integer order $`n`$, the binomial coefficients $`\binom{n}{k}`$ vanish for $`k>n`$, so the sum has only $`n+1`$ terms, all near $`x`$: local. For $`\alpha=1/2`$, $`\binom{1/2}{k}\ne0`$ for all $`k`$, so the sum reaches all the way back to $`a`$: non-local. So the limit definition exists, and it displays the non-locality directly.


## Prompt 6

**Zvi:** Would you say that the second derivative is local?

**Claude:**

Yes. The second derivative is local: $`f''(x)`$ depends only on the values of $`f`$ in an arbitrarily small neighborhood of $`x`$.

Two ways to see it:
1. **Iteration.** $`f''=(f')'`$. Since $`f'(x)`$ depends only on $`f`$ near $`x`$, and $`f''(x)`$ depends only on $`f'`$ near $`x`$, $`f''(x)`$ depends only on $`f`$ near $`x`$. Compositions of local operators are local.
2. **Direct formula.** For twice differentiable $`f`$,
   ```math
   f''(x)=\lim_{h\to0}\frac{f(x+h)-2f(x)+f(x-h)}{h^2},
   ```
   which uses only $`f(x)`$ and values arbitrarily close to $`x`$.

In Grünwald–Letnikov terms, the coefficients for order 2 are $`\binom{2}{k}(-1)^k=1,-2,1`$ and then zero, so only three points near $`x`$ are involved.

**A theorem behind this.** Peetre's theorem says that any linear operator on smooth functions that is local (doesn't increase supports) is, locally, a differential operator of finite order: a finite combination $`\sum_k a_k(x)D^k`$. So integer-order derivatives and their combinations are essentially the *only* local linear operators. Fractional derivatives are necessarily non-local; that's not a defect of a particular definition but a consequence of this theorem.


## Prompt 7

**Zvi:** Can you explain the fundamental theorem of calculus?

**Claude:**

The fundamental theorem of calculus links differentiation and integration as inverse operations. It has two parts.

**Part 1.** If $`f`$ is continuous on $`[a,b]`$ and
```math
F(x)=\int_a^x f(t)\,dt,
```
then $`F`$ is differentiable and $`F'(x)=f(x)`$. Integrating and then differentiating returns the original function.

**Part 2.** If $`f`$ is integrable on $`[a,b]`$ and $`F`$ is any antiderivative of $`f`$ (so $`F'=f`$), then
```math
\int_a^b f(t)\,dt=F(b)-F(a).
```
Differentiating and then integrating returns the original function, up to its value at the base point.

**In operator form.** Let $`I_a f(x)=\int_a^x f(t)\,dt`$ and $`D=\frac{d}{dx}`$. Then
```math
D\,I_a f=f,\qquad I_a\,D f=f-f(a).
```
So $`D`$ is a left inverse of $`I_a`$, but not a right inverse: $`I_aD`$ loses the constant $`f(a)`$. This asymmetry, a lost "initial condition", is exactly what reappears in the fractional case.

**Why it matters.** It turns the computation of areas, a limit of sums, into finding antiderivatives, and it's the foundation of solving differential equations: the constant $`f(a)`$ is the initial condition.


## Prompt 8

**Zvi:** Can you extend the fundamental theorem of calculus to the half derivative and its inverse operation?

**Claude:**

Yes. Using the Riemann–Liouville fractional integral $`I^{1/2}_a`$ as the inverse operation, there are fractional analogues of both parts of the theorem.

**Setup** (base point $`a`$):
```math
I^{1/2}_a f(x)=\frac{1}{\sqrt\pi}\int_a^x\frac{f(t)}{\sqrt{x-t}}\,dt,\qquad
D^{1/2}_a f=D\,I^{1/2}_a f .
```
A key property is the semigroup law $`I^{1/2}_aI^{1/2}_a=I_a`$: half-integrating twice integrates once.

**Part 1: differentiate the half integral.** For continuous $`f`$,
```math
D^{1/2}_a\,I^{1/2}_a f=f .
```
Proof: $`D^{1/2}_aI^{1/2}_af=D\,I^{1/2}_aI^{1/2}_af=D\,I_af=f`$, by the semigroup law and the ordinary fundamental theorem.

**Part 2: half-integrate the half derivative.** For suitable $`f`$ (for example, $`I^{1/2}_af`$ absolutely continuous),
```math
I^{1/2}_a\,D^{1/2}_a f(x)=f(x)-\frac{\big(I^{1/2}_af\big)(a^+)}{\Gamma(1/2)}\,(x-a)^{-1/2}.
```
The correction term is the analogue of $`f(a)`$ in the ordinary theorem, but it involves the *half integral* at the base point and comes with the factor $`(x-a)^{-1/2}`$. For nice functions (bounded near $`a`$), $`\big(I^{1/2}_af\big)(a^+)=0`$ and the correction vanishes.

**With the Caputo derivative** the analogy is even closer to the classical one:
```math
I^{1/2}_a\,{}^{C}\!D^{1/2}_a f(x)=f(x)-f(a),
```
exactly like $`I_aDf=f-f(a)`$. That's why Caputo derivatives are preferred in applications: initial conditions are ordinary values $`f(a)`$.

**Summary**

| | Ordinary | Riemann–Liouville | Caputo |
|---|---|---|---|
| $`D\circ I=\mathrm{id}`$ | $`D I_a f=f`$ | $`D^{1/2}_aI^{1/2}_af=f`$ | $`{}^{C}\!D^{1/2}_aI^{1/2}_af=f`$ |
| $`I\circ D`$ | $`f-f(a)`$ | $`f-\frac{(I^{1/2}_af)(a^+)}{\sqrt\pi}(x-a)^{-1/2}`$ | $`f-f(a)`$ |


## Prompt 9

**Zvi:** Let $`\alpha,\beta,x\in \mathbb{R}^+`$. Can you write a function that takes a function $`f(x)=x^\beta`$ and computes

```math
D^{\alpha} (f(x))
```


**Claude:**

Here's a function in Wolfram Mathematica, with a Python version below. It uses the Riemann–Liouville (base point $`0`$) power rule
```math
D^{\alpha}x^{\beta}=\frac{\Gamma(\beta+1)}{\Gamma(\beta+1-\alpha)}\,x^{\beta-\alpha},
```
valid for $`\beta>-1`$. When $`\beta+1-\alpha`$ is a non-positive integer, $`1/\Gamma`$ vanishes and the result is $`0`$ (for example, the first derivative of a constant). Using `1/Gamma` in that form handles this automatically.

```mathematica
(* Riemann-Liouville fractional derivative of x^beta, base point 0 *)
fracDPower[alpha_?NonNegative, beta_ /; beta > -1, x_] :=
  Gamma[beta + 1] * (1/Gamma[beta + 1 - alpha]) * x^(beta - alpha)

(* Checks *)
fracDPower[1, 3, x]          (* 3 x^2 *)
fracDPower[1/2, 1, x]        (* 2 Sqrt[x]/Sqrt[Pi] *)
fracDPower[1/2, 1/2, x]      (* Sqrt[Pi]/2 *)
Simplify[fracDPower[1/2, 1/2, x] /. x -> 1]
(* applying 1/2 twice to x gives 1 *)
fracDPower[1/2, 1/2, x] * 2/Sqrt[Pi]   (* = D^(1/2) of (2/Sqrt[Pi]) x^(1/2) = 1 *)
```

```python
from math import gamma, isclose

def frac_d_power(alpha, beta, x):
    """Riemann-Liouville D^alpha of x^beta (base point 0), beta > -1, x > 0."""
    c = beta + 1 - alpha
    if c <= 0 and float(c).is_integer():
        return 0.0                      # 1/Gamma has a zero here
    return gamma(beta + 1) / gamma(c) * x ** (beta - alpha)

assert isclose(frac_d_power(1, 3, 2.0), 3 * 2.0**2)
assert isclose(frac_d_power(0.5, 1, 4.0), 2 / 3.141592653589793**0.5 * 2.0)
```

**Notes**
- For the Caputo derivative, the rule is the same for $`\beta>0`$ (and for $`\beta>\lceil\alpha\rceil-1`$ in general), but the derivative of a constant is $`0`$ for all $`\alpha>0`$.
- Mathematica also has a built-in `FractionalD[f, {x, alpha}]` (Riemann–Liouville) and `CaputoD` in recent versions, which you can use to check the function.


## Prompt 10

**Zvi:** Can you write the Taylor series for half derivatives of the function $`f`$?

**Claude:**

There's a generalized Taylor formula in powers of $`(x-a)^{1/2}`$, built from repeated half derivatives at the base point. It works best with the Caputo derivative.

**The formula.** Let $`D^{k/2}`$ denote $`k`$ successive applications of the Caputo half derivative $`{}^{C}\!D^{1/2}_a`$ (a "sequential" derivative). If these exist and are continuous on $`[a,b]`$, then
```math
f(x)=\sum_{k=0}^{N}\frac{\big(D^{k/2}f\big)(a)}{\Gamma\!\big(\tfrac{k}{2}+1\big)}\,(x-a)^{k/2}+R_N(x),
```
with a remainder of order $`(x-a)^{(N+1)/2}`$. This is the case $`\alpha=1/2`$ of the generalized Taylor formula of Odibat and Shawagfeh (2007), which states it for any $`0<\alpha\le1`$:
```math
f(x)=\sum_{k=0}^{N}\frac{(D^{k\alpha}f)(a)}{\Gamma(k\alpha+1)}(x-a)^{k\alpha}+R_N(x).
```

**Why it works.** The basis functions $`\varphi_k(x)=\frac{(x-a)^{k/2}}{\Gamma(k/2+1)}`$ satisfy
```math
{}^{C}\!D^{1/2}_a\varphi_k=\varphi_{k-1}\ (k\ge1),\qquad {}^{C}\!D^{1/2}_a\varphi_0=0,
```
just as $`\frac{d}{dx}\frac{x^k}{k!}=\frac{x^{k-1}}{(k-1)!}`$. So the half derivative shifts the series by one step, and the coefficients are the iterated half derivatives at $`a`$, exactly as in the classical Taylor series.

**Two observations**
- When $`f`$ is smooth, the odd-indexed coefficients $`\big(D^{(2j+1)/2}f\big)(a)`$ are typically zero, and the series reduces to the ordinary Taylor series. The half-integer powers capture functions that behave like $`\sqrt{x-a}`$ near the base point, which ordinary Taylor series can't represent.
- The expansion is tied to the base point $`a`$ of the fractional derivative, which reflects the non-locality again: the series is a natural object only at the point where the half derivative "starts".


## Prompt 11

**Zvi:** The function $`y=e^{x}`$ is a fixed point of the derivative operator. What is the fixed point of the half derivative operator?

**Claude:**

It depends on the definition and the base point, and the answer differs in an interesting way between them.

**With base point $`-\infty`$ (Weyl derivative):** $`e^x`$ is itself a fixed point. The Weyl fractional integral is $`W^{\alpha}f(x)=\frac{1}{\Gamma(\alpha)}\int_{-\infty}^x(x-t)^{\alpha-1}f(t)\,dt`$, and for $`f=e^{x}`$, substituting $`u=x-t`$ gives $`e^x\frac{1}{\Gamma(\alpha)}\int_0^\infty u^{\alpha-1}e^{-u}du=e^x`$. So $`W^{1/2}e^x=e^x`$ and then $`D^{1/2}e^x=e^x`$ for every order. More generally, $`D^{\alpha}e^{\lambda x}=\lambda^{\alpha}e^{\lambda x}`$ for $`\lambda>0`$, and that's the natural setting for exponentials and Fourier analysis.

**With base point $`0`$ (Riemann–Liouville or Caputo):** $`e^x`$ is *not* a fixed point. For example,
```math
D^{1/2}_0e^x=e^x\mathrm{erf}(\sqrt{x})+\frac{1}{\sqrt{\pi x}} .
```
The fixed point is a Mittag-Leffler function:
```math
E_{1/2}\big(x^{1/2}\big)=\sum_{k=0}^\infty\frac{x^{k/2}}{\Gamma\!\big(\frac k2+1\big)}=e^x\big(1+\mathrm{erf}\,\sqrt{x}\big),
```
which is a fixed point of the Caputo half derivative. For the Riemann–Liouville half derivative, the fixed point is slightly different (it includes a term $`x^{-1/2}/\sqrt\pi`$), as I can show if you'd like.

So: $`e^x`$ for the Weyl derivative, and $`e^x(1+\mathrm{erf}\,\sqrt{x})`$ for the Caputo derivative based at $`0`$.


## Prompt 12

**Zvi:** I think that the function $`f(x)=e^{x}`$ is not a fixed point of the half derivative; instead, it should be the following function:

```math
f(x)=\sum_{i=0}^\infty c_i x^{i/2}
```

which is a fixed point of the half-derivative operator for some $`c_i`$.

**Claude:**

Yes, with base point $`0`$ that's right, and the coefficients can be found exactly.

**Caputo half derivative.** Write $`f(x)=\sum_i c_i x^{i/2}`$. Using $`{}^{C}\!D^{1/2}x^{i/2}=\frac{\Gamma(i/2+1)}{\Gamma(i/2+1/2)}x^{(i-1)/2}`$ for $`i\ge1`$ and $`{}^{C}\!D^{1/2}1=0`$, the fixed-point equation $`{}^{C}\!D^{1/2}f=f`$ gives the recursion
```math
c_{i-1}=c_i\,\frac{\Gamma(i/2+1)}{\Gamma\big((i-1)/2+1\big)} ,
```
so $`c_i=\dfrac{c_0}{\Gamma(i/2+1)}`$. With $`c_0=1`$:
```math
f_{1/2}(x)=\sum_{i=0}^\infty\frac{x^{i/2}}{\Gamma(i/2+1)}=E_{1/2}\big(\sqrt x\big)=e^x\big(1+\mathrm{erf}\,\sqrt x\big).
```
The even terms give $`\sum x^k/k!=e^x`$, and the odd terms give $`e^x\mathrm{erf}\,\sqrt x`$. The fixed-point space is one-dimensional, spanned by this function.

**Riemann–Liouville half derivative.** Now $`D^{1/2}1=x^{-1/2}/\sqrt\pi`$, so the term $`i=0`$ doesn't disappear; it produces a $`x^{-1/2}`$ term. Allowing $`i=-1`$ in the series fixes this:
```math
g(x)=\sum_{i=-1}^{\infty}\frac{x^{i/2}}{\Gamma(i/2+1)}=\frac{1}{\sqrt{\pi x}}+e^x\big(1+\mathrm{erf}\,\sqrt x\big),
```
and since $`D^{1/2}x^{-1/2}=\frac{\Gamma(1/2)}{\Gamma(0)}x^{-1}=0`$, one checks $`D^{1/2}g=g`$. So for Riemann–Liouville, the fixed point has a singular term at $`0`$.

So your form $`\sum c_ix^{i/2}`$ is exactly right, with $`c_i=1/\Gamma(i/2+1)`$ for Caputo.

![Log-scale plot: orange curve for the fixed point lying above the dashed blue e^x curve, with series points on it.](fig/verification-fractional-derivatives-p12-1.svg)

*Figure 2. With base point 0, e$`^x`$ is not a fixed point of the half derivative; the series Σ x$`^{i/2}`$/Γ(i/2+1) = e$`^x`$(1 + erf √x) is, because each term is the half derivative of the next. The two agree in growth but differ by the factor 1 + erf √x, which tends to 2.*


## Prompt 13

**Zvi:** If we look at the operator “second derivative” $`f''`$, what is the dimension of the space of fixed functions?

**Claude:**

The space of solutions of $`f''=f`$ is two-dimensional:
```math
f(x)=Ae^{x}+Be^{-x},
```
or equivalently $`A'\cosh x+B'\sinh x`$.

**Why two.** It's a linear second-order ordinary differential equation, and by the existence and uniqueness theorem, a solution is determined by two initial values $`f(0)`$ and $`f'(0)`$, so the solution space has dimension 2. The characteristic equation $`\lambda^2=1`$ has the two roots $`\lambda=\pm1`$.

**In general,** the fixed points of $`D^n`$ form an $`n`$-dimensional space, spanned by $`e^{\omega x}`$ for the $`n`$-th roots of unity $`\omega`$ (giving real solutions such as $`\cos x`$, $`\sin x`$ combinations for $`n=4`$).


## Prompt 14

**Zvi:** If we look at the operator “$`r`$-fractional derivative”, where $`r>0`$, what is the dimension of the space of fixed functions? Do we get some fractal behavior?

**Claude:**

For the standard fractional derivatives with a base point, the dimension is $`\lceil r\rceil`$, a step function of $`r`$, so there's no fractal behavior. With the Weyl derivative on exponentials, the count of exponential solutions grows roughly like $`r`$, again without fractal structure. Here are the details.

**Caputo or Riemann–Liouville with base point $`0`$.** For $`n-1<r\le n`$, the equation $`D^r f=f`$ is a fractional differential equation that needs $`n=\lceil r\rceil`$ initial conditions:
- *Caputo:* $`f(0),f'(0),\dots,f^{(n-1)}(0)`$. The solutions are
  ```math
  f(x)=\sum_{j=0}^{n-1}c_j\,x^{j}E_{r,j+1}\big(x^r\big),
  ```
  where $`E_{\alpha,\beta}(z)=\sum_k \frac{z^k}{\Gamma(\alpha k+\beta)}`$ is the two-parameter Mittag-Leffler function.
- *Riemann–Liouville:* initial conditions on fractional integrals; solutions $`x^{r-j}E_{r,r-j+1}(x^r)`$, $`j=1,\dots,n`$.

So the dimension is $`1`$ for $`0<r\le1`$, $`2`$ for $`1<r\le2`$, and so on: it jumps at integers.

**Weyl derivative on exponentials.** On $`e^{\lambda x}`$, $`D^r e^{\lambda x}=\lambda^r e^{\lambda x}`$ (principal branch), so we need $`\lambda^r=1`$, that is $`\lambda=e^{2\pi i k/r}`$ with $`|\arg\lambda|<\pi`$, giving $`|k|<r/2`$. The number of such exponential solutions is $`2\lceil r/2\rceil-1`$, which grows linearly in $`r`$. For $`r=2`$ this gives $`\lambda=1`$ only, and the solution $`e^{-x}`$ of $`f''=f`$ is missed, because it blows up at $`-\infty`$ where the Weyl integral starts. That's a reminder that the function space matters as much as the operator.

**So: no fractal.** The dimension depends on $`r`$ only through $`\lceil r\rceil`$ (or a similar step function). Fractal behavior would need something like a dependence on the arithmetic of $`r`$ (rational versus irrational), and I don't see a mechanism for that in these definitions. If you have a different definition in mind, for instance with a branch structure chosen by $`r`$, that might change.


## Prompt 15

**Zvi:** Let $`f_{1/2}(x)`$ be the fixed-point function of the half-derivative operator, i.e.,

```math
f_{1/2}(x)=\sum_{i=0}^\infty c_i x^{i/2}
```

for some $`c_i`$. Clearly, this is a continuous function on the positive real numbers. So, there is a Taylor series $`T(x)`$ approximating $`f_{1/2}(x)`$. What is it? Please develop the Taylor series at the point 1 and not at 0.

**Claude:**

Let's compute the Taylor series of $`f_{1/2}(x)=e^x\big(1+\mathrm{erf}\,\sqrt{x}\big)`$ at $`x=1`$. There's a neat shortcut through a differential equation.

**A first-order equation for $`f_{1/2}`$.** Since $`\frac{d}{dx}\mathrm{erf}\,\sqrt{x}=\frac{e^{-x}}{\sqrt{\pi x}}`$,
```math
f_{1/2}'(x)=f_{1/2}(x)+\frac{1}{\sqrt{\pi x}} .
```
Differentiating repeatedly,
```math
f_{1/2}^{(k)}(x)=f_{1/2}(x)+\sum_{j=0}^{k-1}\frac{d^j}{dx^j}\frac{1}{\sqrt{\pi x}},\qquad
\frac{d^j}{dx^j}x^{-1/2}=(-1)^j\frac{(2j-1)!!}{2^j}x^{-1/2-j},
```
with $`(-1)!!=1`$. At $`x=1`$:
```math
f_{1/2}^{(k)}(1)=f_{1/2}(1)+\frac{1}{\sqrt\pi}\sum_{j=0}^{k-1}(-1)^j\frac{(2j-1)!!}{2^j},\qquad f_{1/2}(1)=e\,(1+\mathrm{erf}\,1)\approx5.00898 .
```

**The series.**
```math
T(x)=\sum_{k=0}^\infty a_k(x-1)^k,\qquad a_k=\frac{f_{1/2}^{(k)}(1)}{k!},
```
with numerical values

| $`k`$ | $`f^{(k)}(1)`$ | $`a_k`$ |
|---|---|---|
| 0 | 5.00898 | 5.00898 |
| 1 | 5.57317 | 5.57317 |
| 2 | 5.29107 | 2.64554 |
| 3 | 5.71422 | 0.95237 |
| 4 | 4.65636 | 0.19402 |
| 5 | 8.35886 | 0.06966 |
| 6 | −8.30237 | −0.01153 |

So
```math
T(x)\approx5.00898+5.57317(x-1)+2.64554(x-1)^2+0.95237(x-1)^3+0.19402(x-1)^4+\cdots
```

**Radius of convergence: 1.** The function has a branch point at $`x=0`$ (from $`\sqrt x`$), at distance 1 from the center, so the series converges for $`|x-1|<1`$, that is on $`(0,2)`$. The growing, alternating corrections in $`f^{(k)}(1)`$ for large $`k`$ reflect that singularity.

I computed these values numerically; it's worth confirming them with `Series[Exp[x](1 + Erf[Sqrt[x]]), {x, 1, 6}]` in Mathematica.


## Prompt 16

**Zvi:** Can you check by taking the half derivative of the function $`e^{x}(1+\operatorname{erf}(\sqrt{x}))`$?

**Claude:**

Let's check, using the series $`f(x)=e^x\big(1+\mathrm{erf}\,\sqrt x\big)=\sum_{i\ge0}\varphi_i(x)`$ with $`\varphi_i(x)=\dfrac{x^{i/2}}{\Gamma(i/2+1)}`$, base point $`0`$.

**The half derivative of each term.** By the power rule,
```math
D^{1/2}\varphi_i=\frac{1}{\Gamma(i/2+1)}\cdot\frac{\Gamma(i/2+1)}{\Gamma(i/2+1/2)}x^{(i-1)/2}=\varphi_{i-1}\quad(i\ge1).
```
For $`i=0`$: Caputo gives $`0`$, and Riemann–Liouville gives $`\varphi_{-1}=\frac{x^{-1/2}}{\sqrt\pi}`$.

**Caputo.**
```math
{}^{C}\!D^{1/2}f=\sum_{i\ge1}\varphi_{i-1}=\sum_{i\ge0}\varphi_i=f .
```
So $`f`$ is a fixed point. ✓

**Riemann–Liouville.**
```math
D^{1/2}f=\frac{1}{\sqrt{\pi x}}+f,
```
so $`f`$ is a fixed point only up to the singular term, consistent with the earlier remark.

**A closed-form cross-check.** Split $`f=e^x+e^x\mathrm{erf}\,\sqrt x`$. Known Riemann–Liouville results (base $`0`$) are
```math
D^{1/2}e^x=e^x\mathrm{erf}\,\sqrt x+\frac{1}{\sqrt{\pi x}},\qquad D^{1/2}\big(e^x\mathrm{erf}\,\sqrt x\big)=e^x .
```
Adding them gives $`D^{1/2}f=f+\frac{1}{\sqrt{\pi x}}`$, matching the series computation. Note how the two pieces swap roles, like $`\cosh`$ and $`\sinh`$ under $`d/dx`$.


## Prompt 17

**Zvi:** No, we need to examine the neighborhood of the point 1, not of 0, because this is $`T(x)`$ and not $`f(x)`$.

**Claude:**

You're right: $`T`$ is a different object from $`f`$, and the question about $`T`$ is about the neighborhood of $`1`$. Let me redo it properly, because the answer is subtle.

**What $`T`$ is.** $`T(x)=\sum_k a_k(x-1)^k`$ is the Taylor series of $`f`$ at $`1`$. On its disk of convergence, $`0<x<2`$, it *equals* $`f`$: $`T(x)=f(x)`$ there. So on $`(0,2)`$, any operator applied to $`T`$ gives the same result as applied to $`f`$, as long as the operator only uses values in $`(0,2)`$.

**Which half derivative?** That's the key choice.
1. **Base point $`0`$**, evaluated at points $`x\in(0,2)`$. The half derivative uses the values on $`[0,x]\subset[0,2)`$, where $`T=f`$ (on $`(0,2)`$, with the endpoint $`0`$ handled as a limit). So $`{}^{C}\!D^{1/2}_0T(x)=f(x)=T(x)`$: in this sense $`T`$ is a fixed point on $`(0,2)`$. But it's not visible term by term: each power $`(x-1)^k`$ has a complicated half derivative based at $`0`$, and only the infinite sum recombines.
2. **Base point $`1`$**, the center of $`T`$, which is natural if you think of $`T`$ as "living" at $`1`$". Then each term transforms simply:
   ```math
   {}^{C}\!D^{1/2}_1(x-1)^k=\frac{\Gamma(k+1)}{\Gamma(k+1/2)}(x-1)^{k-1/2},
   ```
   so $`{}^{C}\!D^{1/2}_1T`$ is a series in half-integer powers $`(x-1)^{k-1/2}`$, which is certainly not $`T`$. So with base point $`1`$, $`T`$ is *not* a fixed point.

**The lesson.** The fixed-point property of $`f`$ belongs to the half derivative based at $`0`$, where $`f`$ has its branch point. Re-expanding at $`1`$ gives a perfectly good representation of the same function, but the half derivative based at $`1`$ is a different operator. In the ordinary case, $`\frac{d}{dx}`$ doesn't care about the base point, so $`e^x`$ is a fixed point whichever point you expand around; in the fractional case the base point is part of the operator, and the fixed point is tied to it.


## Prompt 18

**Zvi:** Can you summarize the formula for the fixed-point function from the Caputo rule?

**Claude:**

Here is the summary for the Caputo half derivative with base point $`0`$.

**Fixed-point equation:** $`{}^{C}\!D^{1/2}_0f=f`$, with initial value $`f(0)=c`$.

**Solution:**
```math
f(x)=c\,E_{1/2}\big(x^{1/2}\big)=c\sum_{k=0}^\infty\frac{x^{k/2}}{\Gamma\!\big(\frac k2+1\big)}=c\,e^{x}\big(1+\mathrm{erf}\,\sqrt x\big)=c\,e^x\mathrm{erfc}\big(-\sqrt x\big).
```

**Properties**
- The solution space is one-dimensional, parametrized by $`f(0)`$.
- Termwise: $`{}^{C}\!D^{1/2}\varphi_k=\varphi_{k-1}`$ and $`{}^{C}\!D^{1/2}\varphi_0=0`$, where $`\varphi_k=\frac{x^{k/2}}{\Gamma(k/2+1)}`$.
- It satisfies the ordinary equation $`f'=f+\frac{c}{\sqrt{\pi x}}`$.
- Large $`x`$: $`f(x)\approx2c\,e^{x}`$, since $`\mathrm{erf}\,\sqrt x\to1`$.

**General order $`0<r\le1`$:** the Caputo fixed point with $`f(0)=c`$ is $`f(x)=c\,E_r(x^r)`$, where $`E_r(z)=\sum_k\frac{z^k}{\Gamma(rk+1)}`$. For $`r=1`$ this is $`e^x`$; for $`r=1/2`$ it's the function above. More generally, $`{}^{C}\!D^{r}f=\lambda f`$ has solution $`c\,E_r(\lambda x^r)`$, which is the fractional analogue of $`e^{\lambda x}`$.


## Prompt 19

**Zvi:** Can you develop the formula for a function that solves the harmonic equation

```math
D^{1/2}D^{1/2} f= -f
```

I'd like the solution to be of the form

```math
f(x)=\sum_{i=0}^\infty c_ix^{i/2}
```

Note that there are two solutions.

**Claude:**

Let's solve it with the series you suggest, using the sequential Caputo half derivative with base point $`0`$. Write
```math
f(x)=\sum_{i\ge0}a_i\varphi_i(x),\qquad \varphi_i(x)=\frac{x^{i/2}}{\Gamma(i/2+1)} .
```

**Applying $`D^{1/2}`$ twice.** Since $`D^{1/2}\varphi_i=\varphi_{i-1}`$ for $`i\ge1`$ and $`D^{1/2}\varphi_0=0`$,
```math
D^{1/2}f=\sum_{i\ge1}a_i\varphi_{i-1},\qquad D^{1/2}D^{1/2}f=\sum_{i\ge2}a_i\varphi_{i-2}=\sum_{i\ge0}a_{i+2}\varphi_i .
```

**The equation** $`D^{1/2}D^{1/2}f=-f`$ gives $`a_{i+2}=-a_i`$. So $`a_0`$ and $`a_1`$ are free, which is why there are two solutions:

1. $`a_0=1,\ a_1=0`$:
   ```math
   f_1(x)=\sum_{k\ge0}(-1)^k\varphi_{2k}=\sum_{k\ge0}\frac{(-1)^kx^k}{k!}=e^{-x}.
   ```
2. $`a_0=0,\ a_1=1`$:
   ```math
   f_2(x)=\sum_{k\ge0}(-1)^k\varphi_{2k+1}=\sum_{k\ge0}\frac{(-1)^kx^{k+1/2}}{\Gamma(k+3/2)}=e^{-x}\mathrm{erfi}\,\sqrt{x}=\frac{2}{\sqrt\pi}\,F\big(\sqrt x\big),
   ```
   where $`\mathrm{erfi}`$ is the imaginary error function and $`F(z)=\frac{\sqrt\pi}{2}e^{-z^2}\mathrm{erfi}(z)`$ is Dawson's function.

**The analogy with $`\cos`$ and $`\sin`$.**
```math
D^{1/2}f_2=f_1,\qquad D^{1/2}f_1=-f_2,
```
exactly as $`\frac{d}{dx}\sin=\cos`$ and $`\frac{d}{dx}\cos=-\sin`$. And $`f_1+if_2=E_{1/2}\big(i\sqrt x\big)`$, the analogue of $`e^{ix}=\cos x+i\sin x`$.

**A difference from the classical case.** Here $`D^{1/2}D^{1/2}`$ is not the ordinary second derivative in disguise: $`e^{-x}`$ satisfies $`f''=f`$, not $`f''=-f`$. The fractional "harmonic oscillator" $`D^{1/2}D^{1/2}f=-f`$ behaves like a first-order relaxation equation: on these series, $`D^{1/2}D^{1/2}f=f'-\frac{a_1}{\sqrt{\pi x}}`$, so the equation reads $`f'=-f+\frac{a_1}{\sqrt{\pi x}}`$, and its solutions decay instead of oscillating.

![Blue decaying exponential and an orange curve rising to a peak near x = 1 and then decaying slowly.](fig/verification-fractional-derivatives-p19-1.svg)

*Figure 3. The two series solutions of the half-derivative "harmonic" equation with the sequential Caputo derivative. The even series is e$`^{−x}`$ (the ordinary equation f′ = −f); the odd series equals e$`^{−x}`$ erfi(√x) (a multiple of Dawson's function of √x): it rises and then decays slowly like 1/√(πx) instead of oscillating.*


## Prompt 20

**Zvi:** Let $`f_1(x)=e^{-x}`$ and $`f_2(x)=\frac{\sqrt{\pi}}{2}\,e^{-x}\operatorname{erfi}(\sqrt{x})`$.

I am looking for a relationship between $`f_1(x)`$  and $`f_2(x)`$ similar to

```math
\sin^2(x)+\cos^2(x)=1
```


**Claude:**

Good question. With your normalization, $`f_2=\frac{\sqrt\pi}{2}e^{-x}\mathrm{erfi}(\sqrt x)`$, which is Dawson's function $`F(\sqrt x)`$. It's $`\frac{\sqrt\pi}{2}`$ times the $`f_2`$ I wrote above, so it's the same solution up to scaling. I'll write $`g_2=e^{-x}\mathrm{erfi}\,\sqrt x`$ for my normalization, so that $`D^{1/2}g_2=f_1`$ and $`D^{1/2}f_1=-g_2`$.

**The Pythagorean identity doesn't carry over.** Compute $`f_1^2+g_2^2=e^{-2x}\big(1+\mathrm{erfi}^2\sqrt x\big)`$:

| $`x`$ | 0 | 0.5 | 1 | 2 | 5 | 10 |
|---|---|---|---|---|---|---|
| $`f_1^2+g_2^2`$ | 1 | 0.702 | 0.504 | 0.279 | 0.085 | 0.036 |

It starts at 1 and decays to 0, roughly like $`\frac{1}{\pi x}`$ for large $`x`$. No rescaling of $`g_2`$ makes it constant, since $`f_1\to0`$ much faster than $`g_2`$.

**Why it fails.** For $`\sin`$ and $`\cos`$, $`\frac{d}{dx}(\sin^2+\cos^2)=2\sin\cos-2\cos\sin=0`$ uses the product rule. Fractional derivatives don't obey the ordinary product (Leibniz) rule: $`D^{1/2}(fg)\ne(D^{1/2}f)g+f(D^{1/2}g)`$. So the argument has no fractional analogue, and the "energy" isn't conserved. In complex form, $`f_1+ig_2=E_{1/2}(i\sqrt x)`$, and $`|E_{1/2}(i\sqrt x)|^2=f_1^2+g_2^2`$, which isn't 1 because $`E_{1/2}(z)E_{1/2}(-z)\ne1`$, unlike $`e^{z}e^{-z}=1`$.

**Identities that do hold**
1. The derivative relations: $`D^{1/2}g_2=f_1`$, $`D^{1/2}f_1=-g_2`$.
2. The complex form: $`f_1+ig_2=E_{1/2}(i\sqrt x)=e^{-x}\mathrm{erfc}(-i\sqrt x)`$.
3. Ordinary-derivative relations: $`f_1'=-f_1`$ and, from Dawson's equation $`F'(z)=1-2zF(z)`$, $`g_2'=-g_2+\frac{1}{\sqrt{\pi x}}`$, which links them through the same $`\frac{1}{\sqrt{\pi x}}`$ term that appeared in the fixed-point problem.

So the analogue of the trigonometric *derivative* structure survives, but the analogue of $`\sin^2+\cos^2=1`$ doesn't, and the reason is precisely the failure of the Leibniz rule for fractional derivatives.


## Prompt 21

**Zvi:** Let us assume that $`y=x^2`$. Can you write the solutions as functions of $`y`$?

**Claude:**

Taken literally, $`y=x^2`$ means $`x=\sqrt y`$, and the solutions become
```math
f_1=e^{-\sqrt y},\qquad g_2=e^{-\sqrt y}\mathrm{erfi}\big(y^{1/4}\big),
```
which is less natural, since fourth roots appear.

I suspect the more useful substitution is the reverse, $`x=y^2`$, that is $`y=\sqrt x`$, because the series are in powers of $`\sqrt x`$. Then everything becomes an ordinary power series in $`y`$:
```math
f_1=e^{-y^2},\qquad g_2=e^{-y^2}\mathrm{erfi}(y)=\frac{2}{\sqrt\pi}F(y),
```
where $`F`$ is Dawson's function, and your normalization $`\frac{\sqrt\pi}{2}g_2`$ is exactly $`F(y)`$.

**Why this is nice.** In the variable $`y`$:
- $`f_1=e^{-y^2}`$ is the Gaussian, even in $`y`$; $`F(y)`$ is odd. They're the "cosine" and "sine" of the half-derivative oscillator, and their parity matches $`\cos`$ and $`\sin`$.
- The half derivative in $`x`$ becomes an ordinary-looking shift operator on the coefficients of the power series in $`y`$: it sends $`\frac{y^{i}}{\Gamma(i/2+1)}`$ to $`\frac{y^{i-1}}{\Gamma((i-1)/2+1)}`$.
- Dawson's function satisfies $`F'(y)=1-2yF(y)`$, and the Gaussian satisfies $`\big(e^{-y^2}\big)'=-2ye^{-y^2}`$. So the pair $`(e^{-y^2},F(y))`$ is related to the Hilbert transform: $`F`$ is, up to a constant factor, the Hilbert transform of the Gaussian, which is a classical relation in signal processing and spectroscopy.

So with $`x=y^2`$, the solutions of $`D^{1/2}D^{1/2}f=-f`$ are the Gaussian and Dawson's function, a pair that plays the role of cosine and sine, linked by the Hilbert transform rather than by a Pythagorean identity.
