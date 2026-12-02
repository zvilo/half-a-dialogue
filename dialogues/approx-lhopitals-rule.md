# L'Hôpital's Rule

*Approximation — L'Hôpital's Rule*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain to me what L'Hôpital's rule is?

**Claude:**

**L'Hôpital's rule** evaluates limits of the indeterminate forms $`\frac00`$ and $`\frac\infty\infty`$ by replacing functions with their derivatives.

**Statement.** Let $`f,g`$ be differentiable near $`a`$ (except possibly at $`a`$), with $`g'(x)\ne0`$ near $`a`$, and suppose either $`f,g\to0`$ or $`|f|,|g|\to\infty`$ as $`x\to a`$. If
```math
\lim_{x\to a}\frac{f'(x)}{g'(x)}=L
```
exists (finite or infinite), then $`\displaystyle\lim_{x\to a}\frac{f(x)}{g(x)}=L`$. The same holds for one-sided limits and for $`a=\pm\infty`$.

**Examples**
- $`\displaystyle\lim_{x\to0}\frac{\sin x}{x}=\lim_{x\to0}\frac{\cos x}{1}=1`$.
- $`\displaystyle\lim_{x\to0}\frac{1-\cos x}{x^2}=\lim\frac{\sin x}{2x}=\lim\frac{\cos x}{2}=\frac12`$, two applications.
- $`\displaystyle\lim_{x\to\infty}\frac{x^2}{e^x}=\lim\frac{2x}{e^x}=\lim\frac{2}{e^x}=0`$.

**Why it works.** Near $`a`$, if $`f(a)=g(a)=0`$, then $`f(x)\approx f'(a)(x-a)`$ and $`g(x)\approx g'(a)(x-a)`$, so the ratio is about $`f'(a)/g'(a)`$. The rigorous proof uses Cauchy's mean value theorem.

**Cautions**
- The rule needs the limit of $`f'/g'`$ to *exist*. For $`f=x+\sin x\cos x`$ and $`g=e^{\sin x}(x+\sin x\cos x)`$ as $`x\to\infty`$, $`f'/g'`$ can approach 0 while $`f/g`$ has no limit (Stolz's example, discussed by Boas), because $`g'`$ has zeros.
- Applying it to something that isn't indeterminate gives wrong answers.

**How many applications?** A useful way to think about it: each application lowers the order of vanishing of numerator and denominator by one. For $`1-\cos x`$ (order 2) over $`x^2`$ (order 2), you need two. You can measure the order with logarithms, since $`f(x)\approx c(x-a)^k`$ gives $`\log|f|\approx k\log|x-a|+\log|c|`$. The other forms, $`0\cdot\infty`$, $`1^\infty`$, $`0^0`$, $`\infty^0`$, $`\infty-\infty`$, are converted to $`\frac00`$ or $`\frac\infty\infty`$ first, often by taking logarithms.

**History.** The rule appeared in Guillaume de l'Hôpital's *Analyse des infiniment petits* (1696), the first calculus textbook, but it was discovered by Johann Bernoulli, whom l'Hôpital paid for his mathematical results.


## Prompt 2

**Zvi:** I want an algorithm that tells me how many times L'Hôpital's rule needs to be applied to obtain the limit. In other words, your idea of using the logarithm leads to a very natural definition:


```math
\boxed{ \operatorname{ord}_a(f) = \lim_{x\to a} \frac{\log|f(x)|}{\log|x-a|} }
```


Or, in appropriate cases,


```math
\boxed{ \operatorname{ord}_a(f) = \lim_{x\to a} (x-a)\frac{f'(x)}{f(x)} }.
```


Then, for the quotient $`\frac{f}{g}`$, we obtain


```math
\boxed{ \operatorname{ord}_a\left(\frac fg\right) = \operatorname{ord}_a(f)-\operatorname{ord}_a(g) }.
```


**Claude:**

Yes, this is a natural definition, and it turns L'Hôpital's rule into an algorithm in the analytic case. Let me make it precise.

**Definition.** For $`f`$ with $`f(x)\to0`$ or $`\to\infty`$ as $`x\to a`$,
```math
\mathrm{ord}_a(f)=\lim_{x\to a}\frac{\log|f(x)|}{\log|x-a|},
```
when the limit exists. If $`f(x)=c(x-a)^k(1+o(1))`$ with $`c\ne0`$, then $`\mathrm{ord}_a(f)=k`$. Positive order means a zero; negative order means a pole.

**The logarithmic-derivative form.** If $`f(x)=(x-a)^kh(x)`$ with $`h(a)\ne0`$ and $`h`$ differentiable, then
```math
(x-a)\frac{f'(x)}{f(x)}=k+(x-a)\frac{h'(x)}{h(x)}\to k .
```
This is the "appropriate case." By L'Hôpital applied to $`\frac{\log|f|}{\log|x-a|}`$ (an $`\frac\infty\infty`$ form), the two definitions agree whenever the second limit exists.

**Quotients.** Since $`\log|f/g|=\log|f|-\log|g|`$, if both orders exist,
```math
\mathrm{ord}_a\Big(\frac fg\Big)=\mathrm{ord}_a(f)-\mathrm{ord}_a(g).
```
So $`\mathrm{ord}_a`$ is a valuation, like the order of a zero of a polynomial or the $`p`$-adic valuation of a rational number.

**The algorithm, for $`f,g`$ analytic at $`a`$ with $`f(a)=g(a)=0`$.** Let $`k=\mathrm{ord}_a f`$, $`m=\mathrm{ord}_a g`$.
- $`k=m`$: the limit is $`\dfrac{f^{(k)}(a)}{g^{(k)}(a)}`$, after $`k`$ applications.
- $`k>m`$: the limit is 0.
- $`k<m`$: the limit is $`\pm\infty`$ (or doesn't exist, if the sign depends on the side).

**When it fails**
- The order can fail to exist: $`f(x)=x\,(2+\sin(1/x))`$ is fine, but $`f(x)=x^{2+\sin(1/x)}`$ (for $`x>0`$) has no order at 0.
- It can be non-integer ($`\sqrt x`$) or infinite ($`e^{-1/x}`$), which you'll want to look at next.


## Prompt 3

**Zvi:** Interestingly, the algorithm suggests that if $`\operatorname{ord}(f)>\operatorname{ord}(g)`$, then the limit is $`0`$, and the number of times L'Hôpital's rule needs to be applied is $`\operatorname{ord}(f)`$. Conversely, if $`\operatorname{ord}(f)<\operatorname{ord}(g)`$, then the limit is infinite, and the number of applications required is $`\operatorname{ord}(g)`$.

Thus, we can determine in advance how many times L'Hôpital's rule needs to be applied to evaluate the limit.

**Claude:**

The first half is right, but the count isn't: the number of applications is the **smaller** order, not the larger one.

**Check with examples.**
- $`f=x^3`$, $`g=x`$ ($`\mathrm{ord}\,f=3>\mathrm{ord}\,g=1`$): one application gives $`\dfrac{3x^2}{1}\to0`$. Done after 1 step, not 3. After one step the denominator is non-zero at 0, so the form is no longer indeterminate.
- $`f=x`$, $`g=x^3`$ ($`\mathrm{ord}\,f=1<\mathrm{ord}\,g=3`$): one application gives $`\dfrac{1}{3x^2}\to\infty`$. Again 1 step, not 3: the numerator stops vanishing.

**The rule.** Each application lowers both orders by 1, and the form stops being $`\frac00`$ as soon as one of them reaches 0. So the number of applications is
```math
N=\min\big(\mathrm{ord}_a f,\ \mathrm{ord}_a g\big),
```
and after $`N`$ steps:
- if $`k=m`$: both are non-zero, limit $`=f^{(k)}(a)/g^{(k)}(a)`$;
- if $`k>m`$: the numerator is still 0 and the denominator isn't, limit $`=0`$;
- if $`k<m`$: the numerator is non-zero and the denominator is 0, limit $`=\infty`$.

So your main point holds: the orders determine both the value type and the number of steps **in advance**, before differentiating anything. If you only need to know whether the limit is $`0`$, finite or infinite, you don't need to apply the rule at all; you only differentiate when $`k=m`$, to get the constant.


## Prompt 4

**Zvi:** What happens when $`\operatorname{ord}=1/2`$?

**Claude:**

Then L'Hôpital's rule can no longer count down to a determinate form, and that's the interesting part.

**Example.** At $`a=0^+`$, take $`f=\sqrt x`$ and $`g=2\sqrt x+x`$ (both of order $`\frac12`$). One application:
```math
\frac{f'}{g'}=\frac{\frac{1}{2\sqrt x}}{\frac1{\sqrt x}+1}=\frac{1}{2+2\sqrt x}\to\frac12 .
```
It worked, but notice what happened: after one step, both derivatives have order $`-\frac12`$; the form became $`\frac\infty\infty`$, not determinate. The answer appeared only because the leading terms simplified.

**In general,** with orders $`\alpha`$ and $`\beta`$, $`N`$ applications give orders $`\alpha-N`$ and $`\beta-N`$. If $`\alpha=\beta=\frac12`$, there's no $`N`$ at which both are $`0`$: the form goes from $`\frac00`$ to $`\frac\infty\infty`$ and stays indeterminate forever. The "number of applications" isn't defined; you're relying on simplification.

**Two fixes**
1. **Change variables.** Put $`t=\sqrt{x-a}`$. Then $`f`$ and $`g`$ have integer order 1 in $`t`$, and L'Hôpital in $`t`$ terminates after one step. In general, if $`f`$ and $`g`$ have expansions in powers of $`(x-a)^{1/q}`$ (Puiseux series), the substitution $`t=(x-a)^{1/q}`$ makes all orders integers.
2. **Divide by the scale.** $`\lim\dfrac fg=\lim\dfrac{f/(x-a)^{1/2}}{g/(x-a)^{1/2}}`$, and both quotients have finite non-zero limits.

So fractional orders are where L'Hôpital's rule stops being the right tool and the choice of scale, $`(x-a)^\alpha`$, takes over.


## Prompt 5

**Zvi:** Would applying L'Hôpital's rule using a half derivative (a fractional derivative of order $`1/2`$) yield the correct limit in this case?

**Claude:**

Yes, under natural conditions, and it's a pleasing generalization: **a derivative of order $`\mathrm{ord}`$, applied once, replaces $`\mathrm{ord}`$ applications.**

**Why.** Use the Riemann–Liouville derivative based at $`a`$. For powers,
```math
D^{\alpha}_a(x-a)^\beta=\frac{\Gamma(\beta+1)}{\Gamma(\beta+1-\alpha)}(x-a)^{\beta-\alpha}.
```
For $`\alpha=\beta=\frac12`$: $`D^{1/2}_a(x-a)^{1/2}=\Gamma(\tfrac32)=\dfrac{\sqrt\pi}{2}`$, a non-zero constant. Higher terms go to 0: $`D_a^{1/2}(x-a)=\dfrac{(x-a)^{1/2}}{\Gamma(3/2)}\to0`$.

**The statement.** If $`f=\sum_{k\ge1}c_k(x-a)^{k/2}`$ and $`g=\sum_{k\ge1}d_k(x-a)^{k/2}`$ (convergent, $`d_1\ne0`$), then
```math
\lim_{x\to a^+}\frac{D_a^{1/2}f}{D_a^{1/2}g}=\frac{c_1\Gamma(3/2)}{d_1\Gamma(3/2)}=\frac{c_1}{d_1}=\lim_{x\to a^+}\frac fg .
```
More generally, if both have order $`\alpha`$ with expansions in powers $`(x-a)^{\alpha+j/q}`$, one application of $`D_a^\alpha`$ gives the limit, because $`D_a^\alpha(x-a)^\alpha=\Gamma(\alpha+1)`$. For integer $`\alpha=k`$, this is $`k!`$, matching $`k`$ applications of the ordinary rule.

**Three cautions**
- **The base point must be $`a`$.** Fractional derivatives are non-local; with another base point, $`D^{1/2}(x-a)^{1/2}`$ isn't constant.
- **No constant term is allowed.** $`D_a^{1/2}1=\dfrac{(x-a)^{-1/2}}{\sqrt\pi}`$ blows up, which is fine because $`f(a)=0`$.
- **I don't know a general theorem.** For functions without such expansions (oscillating ones, for instance), I don't know of a standard "fractional L'Hôpital rule" with hypotheses as clean as Cauchy's mean value theorem gives in the integer case; the argument above relies on the expansions.

There's also a simpler operator that does the same job: $`\dfrac{d}{dt}`$ with $`t=(x-a)^{1/2}`$, i.e. $`2(x-a)^{1/2}\dfrac{d}{dx}`$, which is local and satisfies the ordinary Leibniz rule.


## Prompt 6

**Zvi:** What happens if $`\operatorname{ord}(f)=\operatorname{ord}(g)=\infty`$?

**Claude:**

Then L'Hôpital's rule can't help at all, because no number of derivatives changes an infinite order.

**Example.** $`f(x)=e^{-1/x}`$ at $`0^+`$: every derivative is $`e^{-1/x}`$ times a polynomial in $`1/x`$, so all derivatives tend to 0. The function is **flat**: it vanishes faster than every power, $`\mathrm{ord}_0(f)=\infty`$. For $`\dfrac{e^{-1/x}}{(1+x)e^{-1/x}}`$, repeated differentiation produces ever more complicated expressions of the same type, and the process never reaches a non-zero denominator.

Sometimes one application happens to work, by simplification: for $`f=e^{-1/x}`$, $`g=e^{-2/x}`$, $`\dfrac{f'}{g'}=\dfrac{e^{1/x}}{2}\to\infty`$. But the counting interpretation is gone.

**What replaces the order.** Powers of $`(x-a)`$ are the wrong measuring scale for flat functions. Use a finer scale:
- Second-level order: $`\displaystyle\lim_{x\to0^+}x\log|f(x)|`$, which is $`-1`$ for $`e^{-1/x}`$ and $`-2`$ for $`e^{-2/x}`$.
- Directly: $`\displaystyle\lim\frac fg=\exp\Big(\lim(\log f-\log g)\Big)`$, which reduces to comparing exponents.

**The general theory.** Hardy's *Orders of Infinity* (1910) organized scales like $`x^a`$, $`e^{-b/x}`$, $`e^{-e^{1/x}}`$, …, and modern **transseries** (Écalle and others) give systematic expansions in such multi-level scales. The idea is that each level of flatness needs its own "order," and L'Hôpital's rule works only within one level.


## Prompt 7

**Zvi:** I want to define an infinite fractional derivative. So that

```math
\operatorname{ord}(f)=\operatorname{ord}(g)=\infty\Rightarrow \lim_{x\rightarrow0}\frac{f(x)}{g(x)} =\lim_{x\rightarrow 0 }\frac{D_{\infty}(f)}{D_{\infty}(g)}.
```

For now, we can assume that $`\lim_{x\rightarrow0}\frac{f(x)}{g(x)}=c\neq 0`$ and that the singularity behaves like $`e^{-1/x}`$.

**Claude:**

Here's a construction that does exactly that: **differentiate with respect to the scale.**

**The idea.** Fractional orders became integers after the change of variable $`t=(x-a)^\alpha`$. For the singularity $`e^{-1/x}`$, use
```math
t=e^{-1/x}\qquad(x\to0^+\iff t\to0^+).
```
A function with $`f(x)\sim c\,e^{-1/x}`$ becomes $`F(t)=f(x)\sim ct`$, a function of order 1 in $`t`$.

**Definition.**
```math
D_\infty:=\frac{d}{dt}=\frac{1}{dt/dx}\frac{d}{dx}=x^2e^{1/x}\,\frac{d}{dx}.
```
Then
```math
D_\infty e^{-1/x}=x^2e^{1/x}\cdot\frac{e^{-1/x}}{x^2}=1,
```
the same normalization as $`D(x-a)=1`$ and $`D^\alpha_a(x-a)^\alpha=\Gamma(\alpha+1)`$.

**The rule.** If $`f`$ and $`g`$ have infinite order at $`0^+`$ of type $`e^{-1/x}`$, meaning $`F(t)=f(x)`$ and $`G(t)=g(x)`$ vanish at $`t=0`$ and $`\lim F'/G'`$ exists, then by L'Hôpital's rule in the variable $`t`$:
```math
\lim_{x\to0^+}\frac{f(x)}{g(x)}=\lim_{t\to0^+}\frac{F(t)}{G(t)}=\lim_{t\to0^+}\frac{F'(t)}{G'(t)}=\lim_{x\to0^+}\frac{D_\infty f(x)}{D_\infty g(x)} .
```
For $`f\sim c_1e^{-1/x}`$ and $`g\sim c_2e^{-1/x}`$ with regular $`F,G`$, this gives $`c_1/c_2`$ in one step.

**Example.** $`f=e^{-1/x}(1+x)`$, $`g=e^{-1/x}`$: $`D_\infty g=1`$, and
```math
D_\infty f=x^2e^{1/x}\Big(\frac{e^{-1/x}(1+x)}{x^2}+e^{-1/x}\Big)=1+x+x^2\to1,
```
so the limit is 1, as it should be.

**The pattern.** $`\frac{d}{dx}`$, $`D^\alpha`$ and $`D_\infty`$ are all "derivative with respect to the leading scale": $`\varphi=x-a`$, $`\varphi=(x-a)^\alpha`$, $`\varphi=e^{-1/x}`$. In general $`D_\varphi=\dfrac{1}{\varphi'}\dfrac{d}{dx}`$, $`\mathrm{ord}_\varphi(f)=\lim\dfrac{\log|f|}{\log|\varphi|}`$, and integer orders in $`\varphi`$ count applications of $`D_\varphi`$. For $`e^{-k/x}=t^k`$, the order is $`k`$, and you'd apply $`D_\infty`$ $`k`$ times.


## Prompt 8

**Zvi:** What is the inverse operator of $`D_\infty`$? Is there a fundamental theorem analogous to the Newton–Leibniz theorem (the Fundamental Theorem of Calculus) that relates $`D_\infty`$ to its inverse?

**Claude:**

Because $`D_\infty`$ is $`\dfrac{d}{dt}`$ in disguise, its inverse is integration in $`t`$, and the Fundamental Theorem of Calculus carries over exactly.

**The inverse.** With $`t=e^{-1/x}`$ and $`dt=\dfrac{e^{-1/x}}{x^2}dx`$, define
```math
(I_\infty h)(x)=\int_0^xh(y)\,\frac{e^{-1/y}}{y^2}\,dy=\int_0^xh(y)\,d\big(e^{-1/y}\big).
```
It's a Stieltjes integral with respect to the scale function $`\varphi(y)=e^{-1/y}`$.

**Fundamental theorem for $`D_\infty`$**
1. $`D_\infty I_\infty h=h`$ (for continuous $`h`$): $`x^2e^{1/x}\cdot h(x)\dfrac{e^{-1/x}}{x^2}=h(x)`$.
2. $`I_\infty D_\infty f(x)=f(x)-f(0^+)`$:
   ```math
   \int_0^x\big(y^2e^{1/y}f'(y)\big)\frac{e^{-1/y}}{y^2}dy=\int_0^xf'(y)\,dy=f(x)-f(0^+).
   ```

So Newton–Leibniz holds with the measure $`d\varphi=e^{-1/y}y^{-2}dy`$ in place of $`dy`$.

**Interpretation.** The measure $`e^{-1/y}y^{-2}dy`$ is extremely small near 0: it gives almost no weight to the region where functions are flat. That's the integral counterpart of $`D_\infty`$ amplifying tiny changes there by the factor $`x^2e^{1/x}`$.


## Prompt 9

**Zvi:** What is $`D_\infty (f g)`$?

**Claude:**

$`D_\infty`$ satisfies the ordinary Leibniz rule:
```math
D_\infty(fg)=(D_\infty f)\,g+f\,(D_\infty g).
```
**Proof.** $`D_\infty=a(x)\frac{d}{dx}`$ with $`a(x)=x^2e^{1/x}`$, so $`D_\infty(fg)=a(f'g+fg')=(af')g+f(ag')`$. Every operator of the form $`a(x)\frac{d}{dx}`$ (a vector field) is a derivation.

**Examples.** $`D_\infty\big(e^{-1/x}\cdot e^{-1/x}\big)=D_\infty e^{-2/x}=2e^{-1/x}`$, matching $`\frac{d}{dt}t^2=2t`$. And the chain rule holds: $`D_\infty(F\circ f)=F'(f)\,D_\infty f`$.

**Contrast with fractional derivatives.** The Riemann–Liouville derivative $`D^{1/2}`$ has no such rule; its Leibniz formula is an infinite series, $`D^\alpha(fg)=\sum_k\binom\alpha k(D^{\alpha-k}f)(D^kg)`$. That's a strong argument for the change-of-variable operators: they keep all the rules of calculus, because they *are* ordinary calculus in a new coordinate.


## Prompt 10

**Zvi:** Let's assume I want to look at power series in terms of infinite derivatives.

```math
\sum_{i=0}^\infty a_i\exp(-1/x^i)
```


**Claude:**

The series $`\sum a_ie^{-1/x^i}`$ is different from what $`D_\infty`$ handles naturally, and it's worth separating two kinds of series.

**(A) $`\sum a_ie^{-i/x}`$: a power series in $`t=e^{-1/x}`$.** Since $`e^{-i/x}=t^i`$,
```math
\sum_{i\ge0}a_ie^{-i/x}=\sum_{i\ge0}a_it^i=F(t),
```
and $`D_\infty`$ acts as $`\dfrac{d}{dt}`$: $`D_\infty\sum a_it^i=\sum ia_it^{i-1}`$. So the coefficients are recovered by a Taylor formula,
```math
a_i=\frac{1}{i!}\lim_{x\to0^+}\big(D_\infty^if\big)(x).
```
This is the true analogue of a power series for the operator $`D_\infty`$.

**(B) $`\sum a_ie^{-1/x^i}`$: a tower of different flatness levels.** Here each term is infinitely smaller than the previous one as $`x\to0^+`$: $`e^{-1/x^2}=o(e^{-k/x})`$ for every $`k`$. In terms of $`t`$, $`e^{-1/x^2}=\exp\big(-(\log t)^2\big)`$, which is flatter than every power of $`t`$. So:
- the series isn't a power series in any single variable;
- $`D_\infty`$ kills all levels beyond the first in the limit: $`D_\infty e^{-1/x^2}=\dfrac{2}{x}e^{1/x-1/x^2}\to0`$;
- each level needs its own operator, $`D_{(i)}=\dfrac{x^{i+1}}{i}e^{1/x^i}\dfrac{d}{dx}`$, with $`D_{(i)}e^{-1/x^i}=1`$.

Series like (B) are typical of transseries, which mix scales of different levels. Series like (A) are what you'd use to build a "Taylor theory" for $`D_\infty`$, and they lead directly to the physics in your next question.


## Prompt 11

**Zvi:** What is the connection between the series

```math
\sum_{i=0}^\infty a_i\exp(-i/x)
```

and blackbody radiation or the photoelectric effect?

**Claude:**

A direct one: the series $`\sum a_ie^{-i/x}`$ with $`x=\dfrac{kT}{h\nu}`$ is exactly the form of **Boltzmann factors** in quantum statistics, and the flat singularity $`e^{-1/x}`$ at $`x\to0`$ is the "freezing out" of quantum degrees of freedom at low temperature.

**Blackbody radiation.** An oscillator of frequency $`\nu`$ has energies $`ih\nu`$, $`i=0,1,2,\dots`$ (Planck, 1900). With $`t=e^{-h\nu/kT}=e^{-1/x}`$:
```math
Z=\sum_{i\ge0}e^{-i/x}=\frac{1}{1-t},\qquad\langle E\rangle=\frac1Z\sum_{i\ge0}ih\nu\,e^{-i/x}=\frac{h\nu\,t}{1-t}=\frac{h\nu}{e^{h\nu/kT}-1}.
```
Planck's average energy is a power series in $`t=e^{-1/x}`$ with all coefficients equal to $`h\nu`$:
```math
\langle E\rangle=h\nu\,(t+t^2+t^3+\dots).
```
- Its **first term**, $`h\nu\,e^{-h\nu/kT}`$, is **Wien's law**, the leading "$`D_\infty`$-order 1" behavior at low temperature (high frequency).
- The opposite limit $`x\to\infty`$ gives the classical Rayleigh–Jeans value $`kT`$.

**Heat capacities.** Einstein (1907) applied this to solids: the heat capacity behaves like $`(h\nu/kT)^2e^{-h\nu/kT}`$ as $`T\to0`$. All derivatives with respect to $`T`$ vanish at $`T=0`$: the classical value (equipartition) fails because the function is flat at zero temperature.

**The photoelectric effect and thermionic emission.** Einstein's photoelectric law (1905) has a sharp threshold, $`h\nu>W`$. At finite temperature, the threshold is smeared, and Fowler's theory (1931) gives emission slightly below threshold proportional to Boltzmann factors $`e^{-(W-h\nu)/kT}`$. Thermionic emission (Richardson) has current $`\propto T^2e^{-W/kT}`$. Both are leading terms $`e^{-1/x}`$ with $`x=kT/(\text{energy gap})`$, the same flat singularity. The Arrhenius law for reaction rates, $`e^{-E_a/kT}`$, is another instance.

So "infinite order at 0" is the mathematical signature of an **energy gap**: anything that needs a finite energy quantum is exponentially suppressed, and invisible to every finite order of a Taylor expansion in $`T`$.

![Three S-shaped curves starting perfectly flat at zero, compared with the cubic x cubed.](fig/approx-lhopitals-rule-p11-1.svg)

*Figure 1. Functions like e$`^{−1/x}`$ tend to 0 faster than any power of x, so every derivative vanishes at 0 and L'Hôpital's rule never terminates against them: their "order" at 0 is infinite. They are the natural building blocks for the dialogue's series in e$`^{−i/x}`$ and its infinite-order derivative.*


## Prompt 12

**Zvi:** What is the zeta function of the operator $`D_\infty`$?

**Claude:**

Because $`D_\infty`$ is $`\frac{d}{dt}`$ after the change of variables $`t=e^{-1/x}`$, its spectral zeta function is that of $`\frac{d}{dt}`$ on the corresponding interval, with whatever boundary conditions you impose. A change of variables doesn't change a spectrum.

**Setting.** The interval $`x\in(0,X]`$ corresponds to $`t\in(0,L]`$ with $`L=e^{-1/X}`$ (and $`x\in(0,\infty)`$ to $`t\in(0,1)`$). The natural Hilbert space is $`L^2(dt)=L^2\big(e^{-1/x}x^{-2}dx\big)`$, the measure from the inverse operator.

**Periodic boundary conditions** ($`F(0)=F(L)`$). The operator $`-iD_\infty`$ is self-adjoint with eigenfunctions $`\exp\big(2\pi ik\,e^{-1/x}/L\big)`$ and eigenvalues $`2\pi k/L`$, $`k\in\mathbb{Z}`$. Excluding $`k=0`$:
```math
\zeta_{-iD_\infty}(s)=\sum_{k\ne0}\Big|\frac{2\pi k}{L}\Big|^{-s}=2\Big(\frac{L}{2\pi}\Big)^s\zeta(s).
```

**The "Laplacian" $`-D_\infty^2`$ with Dirichlet conditions** ($`F(0)=F(L)=0`$). Eigenfunctions $`\sin\big(\pi k\,e^{-1/x}/L\big)`$, eigenvalues $`(\pi k/L)^2`$:
```math
\zeta_{-D_\infty^2}(s)=\Big(\frac L\pi\Big)^{2s}\zeta(2s).
```

So the zeta function of $`D_\infty`$ is the Riemann zeta function, rescaled by the length of the interval in the $`t`$-variable. The interesting information is all in the dictionary: eigenfunctions like $`\sin\big(\pi k\,e^{-1/x}\big)`$ oscillate infinitely slowly near $`x=0`$, where the whole region $`x\in(0,\varepsilon)`$ is compressed into a tiny $`t`$-interval.


## Prompt 13

**Zvi:** What is the fixed point of the operator $`D_\infty`$?

**Claude:**

The fixed points are the solutions of $`D_\infty f=f`$, i.e. $`\frac{dF}{dt}=F`$, so $`F=Ce^t`$:
```math
f(x)=C\exp\big(e^{-1/x}\big).
```
**Check.** $`f'(x)=C\exp(e^{-1/x})\dfrac{e^{-1/x}}{x^2}`$, so $`D_\infty f=x^2e^{1/x}f'(x)=C\exp(e^{-1/x})=f`$. ✓

**Behavior.** As $`x\to0^+`$, $`f\to C`$; as $`x\to\infty`$, $`t\to1`$ and $`f\to Ce`$. So the "exponential function" of the $`D_\infty`$-calculus increases from $`C`$ to $`Ce`$ over the whole positive axis, extremely slowly near 0.

More generally, $`D_\infty f=\lambda f`$ gives $`f=C\exp\big(\lambda e^{-1/x}\big)`$: these are the eigenfunctions used for the zeta function.


## Prompt 14

**Zvi:** Is the solution of the operator equation

```math
D^2_\infty f =- f
```

given by $`f=c_1 e^{\sqrt{-1}/x} + c_2 e^{-\sqrt{-1}/x}`$?

**Claude:**

Not quite: the exponent needs one more exponential. The solutions are
```math
f(x)=c_1\exp\big(i\,e^{-1/x}\big)+c_2\exp\big(-i\,e^{-1/x}\big)=a\cos\big(e^{-1/x}\big)+b\sin\big(e^{-1/x}\big),
```
since $`D_\infty^2f=-f`$ means $`F''(t)=-F(t)`$ with $`t=e^{-1/x}`$.

**Checking your candidate.** For $`f=e^{i/x}`$:
```math
D_\infty e^{i/x}=x^2e^{1/x}\cdot\Big(-\frac{i}{x^2}\Big)e^{i/x}=-i\,e^{(1+i)/x},
```
which isn't a multiple of $`e^{i/x}`$, so $`e^{i/x}`$ isn't an eigenfunction of $`D_\infty`$.

**What your candidate does solve.** $`e^{\pm i/x}`$ are the solutions of $`\mathcal D^2f=-f`$ for the operator $`\mathcal D=x^2\frac{d}{dx}`$, which is $`\frac{d}{du}`$ with $`u=-1/x`$. Since $`t=e^u`$, your answer belongs to the level one step below $`D_\infty`$: $`\mathcal D`$ differentiates with respect to $`-1/x`$, and $`D_\infty`$ differentiates with respect to $`e^{-1/x}`$. The two levels give
```math
\mathcal D:\ e^{\pm iu}=e^{\mp i/x},\qquad D_\infty:\ e^{\pm it}=\exp\big(\pm i\,e^{-1/x}\big).
```


## Prompt 15

**Zvi:** What about an Itô equation for $`D_\infty`$?

**Claude:**

There's a clean answer: **Itô's formula holds verbatim with $`D_\infty`$ in place of $`\frac{d}{dx}`$**, provided the driving process lives in the $`t`$-variable.

**Itô's formula in $`t`$.** Let $`T_s`$ be a semimartingale (say $`dT_s=\mu\,ds+\sigma\,dW_s`$), and define the process $`X_s`$ by $`T_s=e^{-1/X_s}`$. For $`f(x)=F(t)`$, the ordinary Itô formula for $`F(T_s)`$ gives
```math
df(X_s)=(D_\infty f)(X_s)\,dT_s+\tfrac12(D_\infty^2f)(X_s)\,d\langle T\rangle_s,
```
since $`F'=D_\infty f`$ and $`F''=D_\infty^2f`$. So the "Itô equation for $`D_\infty`$" is Itô's formula written in the scale coordinate.

**The same process in $`x`$-coordinates.** With $`\psi(t)=-1/\log t`$ (so $`X=\psi(T)`$), $`\psi'(t)=x^2e^{1/x}`$ and $`\psi''(t)=-x^2e^{2/x}(1-2x)`$, so
```math
dX_s=X_s^2e^{1/X_s}\,dT_s-\tfrac12\sigma^2X_s^2e^{2/X_s}(1-2X_s)\,ds .
```
The second term is the Itô correction: in $`x`$-coordinates, a driftless Brownian motion in $`t`$ acquires a drift.

**The generator.** Brownian motion in $`t`$ has generator $`\frac12\frac{d^2}{dt^2}`$, which in $`x`$-coordinates is $`\frac12D_\infty^2=\frac12x^2e^{1/x}\frac{d}{dx}\Big(x^2e^{1/x}\frac{d}{dx}\Big)`$. Near $`x=0`$ the diffusion coefficient $`x^4e^{2/x}`$ is enormous: tiny changes of $`t`$ there are huge changes of $`x`$, because the flat region of $`x`$ is compressed into a tiny $`t`$-interval.

**Stratonovich form.** In Stratonovich calculus the ordinary chain rule holds, so $`dX=X^2e^{1/X}\circ dT`$ with no correction. That's the natural form if you want $`D_\infty`$-calculus to keep all classical rules, as it does for products and compositions.
