# Fractional Derivatives

*Abstraction and Verification — Fractional Derivatives*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you define the derivatives of a function $f$?

**ChatGPT:**

The derivative at an interior point is the limit of $(f(x+h)-f(x))/h$ as $h\to0$, when that limit exists. Higher derivatives are obtained by repeating the operation.

## Prompt 2

**Zvi:** Can you define the half derivative of a function $f$?

**ChatGPT:**

For absolutely continuous $f$ choose lower terminal zero. The Caputo half derivative is $D_C^{1/2}f(x)=\pi^{-1/2}\int_0^x f'(t)(x-t)^{-1/2}\,dt$ when the integral exists. It sends constants to zero.

## Prompt 3

**Zvi:** Can you give a formula for the following expression when $2n\in \mathbb{N}$?

$$

        \frac{\Gamma(n+1)}{\Gamma(n+1/2)}
    
$$

**ChatGPT:**

For integer $n=m\ge0$ the quotient is $4^m(m!)^2/((2m)!\sqrt\pi)$. For $n=m+1/2$ it is $(2m+2)!\sqrt\pi/[4^{m+1}(m+1)!m!]$. Both follow from the gamma recurrence.

## Prompt 4

**Zvi:** So, for polynomials, we have a formula for the half derivative, and therefore it is local. In fact, half derivatives are local in the same way that derivatives are local. If we know that the function is analytic and we know all its derivatives at a point, we can compute the function everywhere using the Taylor series.

**ChatGPT:**

A finite formula on polynomials does not establish locality. Add a nonnegative smooth bump strictly between zero and $x$. This leaves all derivatives near $x$ intact but can change the weighted derivative integral. Analytic functions have a uniqueness property, although a Taylor series at one point can have finite radius.

## Prompt 5

**Zvi:** According to Cauchy's integral formula, we can compute the derivative of a function using contour integrals. So, we can say that derivatives are also not local. Perhaps this means that there is no definition for half derivatives using the limit operation. But again, I am not sure about that.

**ChatGPT:**

Locality asks whether agreement near $x$ forces agreement of the result there. A contour formula gives another way of computing an ordinary derivative. A fractional derivative can also be a limit: Grünwald–Letnikov differences use weighted samples at $x-jh$ where the number of samples grows as $h$ shrinks.

## Prompt 6

**Zvi:** Would you say that the second derivative is local?

**ChatGPT:**

Yes. If two twice differentiable functions agree on a neighborhood of $x$, they have the same second derivative at $x$. Computing it by a nonlocal representation would leave that property intact.

## Prompt 7

**Zvi:** Can you explain the fundamental theorem of calculus?

**ChatGPT:**

For continuous $g$, the derivative of $x\mapsto\int_a^xg(t)\,dt$ equals $g(x)$. In the other direction, integrating the derivative of a continuously differentiable $f$ gives $f(b)-f(a)$.

## Prompt 8

**Zvi:** Can you extend the fundamental theorem of calculus to the half derivative and its inverse operation?

**ChatGPT:**

Define $I^\alpha g(x)=\Gamma(\alpha)^{-1}\int_0^x(x-t)^{\alpha-1}g(t)\,dt$. For suitable functions and $0<\alpha<1$, $D_C^\alpha I^\alpha g=g$ and $I^\alpha D_C^\alpha f=f-f(0)$. The endpoint term records the lost constant.

## Prompt 9

**Zvi:** Let $\alpha,\beta,x\in \mathbb{R}^+$. Can you write a function that takes a function $f(x)=x^\beta$ and computes

$$

        D^{\alpha} (f(x))
    
$$

**ChatGPT:**

For $m-1<\alpha\le m$ and $\beta>m-1$, return $\Gamma(\beta+1)x^{\beta-\alpha}/\Gamma(\beta+1-\alpha)$. For a nonnegative integer power below $m$, return zero. Outside those cases, check existence of the defining Caputo integral before using the gamma quotient.

## Prompt 10

**Zvi:** Can you write the Taylor series for half derivatives of the function $f$?

**ChatGPT:**

If $f(x)=\sum_{j\ge0}a_jx^j$ near zero, termwise Caputo differentiation gives $\sum_{j\ge1}a_j\Gamma(j+1)x^{j-1/2}/\Gamma(j+1/2)$ within the convergence interval. The constant disappears.

## Prompt 11

**Zvi:** The function $y=e^{x}$ is a fixed point of the derivative operator. What is the fixed point of the half derivative operator?

**ChatGPT:**

For terminal zero and $f(0)=1$ the solution is $E_{1/2}(\sqrt x)=\sum_{j\ge0}x^{j/2}/\Gamma(1+j/2)$. Applying the half derivative shifts every nonconstant term down one position.

## Prompt 12

**Zvi:** I think that the function $f(x)=e^{x}$ is not a fixed point of the half derivative; instead, it should be the following function:

$$

        f(x)=\sum_{i=0}^\infty c_i x^{i/2}
    
$$

which is a fixed point of the half-derivative operator for some $c_i$.

**ChatGPT:**

Your ansatz works. Equating coefficients gives $c_{j+1}\Gamma(1+(j+1)/2)/\Gamma(1+j/2)=c_j$. Therefore $c_j=c_0/\Gamma(1+j/2)$.

## Prompt 13

**Zvi:** If we look at the operator “second derivative” $f''$, what is the dimension of the space of fixed functions?

**ChatGPT:**

Two. The solutions of $f''=f$ form the span of $e^x$ and $e^{-x}$. The two initial values $f(0)$ and $f'(0)$ determine both coefficients.

## Prompt 14

**Zvi:** If we look at the operator “$r$-fractional derivative”, where $r>0$, what is the dimension of the space of fixed functions? Do we get some fractal behavior?

**ChatGPT:**

For the standard Caputo initial-value problem $D_C^rf=f$ with $m-1<r\le m$ there are $m$ independent initial data. A basis is $x^j E_{r,j+1}(x^r)$ for $0\le j<m$. The solution-space dimension changes in integer steps.

## Prompt 15

**Zvi:** Let $f_{1/2}(x)$ be the fixed-point function of the half-derivative operator, i.e.,

$$

        f_{1/2}(x)=\sum_{i=0}^\infty c_i x^{i/2}
    
$$

for some $c_i$. Clearly, this is a continuous function on the positive real numbers. So, there is a Taylor series $T(x)$ approximating $f_{1/2}(x)$. What is it? Please develop the Taylor series at the point 1 and not at 0.

**ChatGPT:**

Write $h=x-1$ and $A=e(1+\operatorname{erf}(1))$. The normalized solution satisfies $f'=f+1/\sqrt{\pi x}$. Its Taylor expansion is $A+(A+1/\sqrt\pi)h+(A+1/(2\sqrt\pi))h^2/2+O(h^3)$. For higher coefficients repeatedly differentiate that first-order identity. Continuity alone would not have implied analyticity.

## Prompt 16

**Zvi:** Can you check by taking the half derivative of the function $e^{x}(1+\operatorname{erf}(\sqrt{x}))$?

**ChatGPT:**

Expand $e^x(1+\operatorname{erf}\sqrt{x})$ in normalized half powers $u_j=x^{j/2}/\Gamma(1+j/2)$. The coefficients are all one. Since $D_C^{1/2}u_j=u_{j-1}$ for $j\ge1$ and $D_C^{1/2}u_0=0$, reindexing gives the original function.

## Prompt 17

**Zvi:** No, we need to examine the neighborhood of the point 1, not of 0, because this is $T(x)$ and not $f(x)$.

**ChatGPT:**

The Taylor series centered at one equals $f$ on $|x-1|<1$. The derivative's terminal is still zero. At $x>1$ its integral contains the history on $[0,1]$ as well as the interval $[1,x]$. Changing the expansion center and changing the operator's terminal are separate choices.

## Prompt 18

**Zvi:** Can you summarize the formula for the fixed-point function from the Caputo rule?

**ChatGPT:**

With terminal zero, order $0<\alpha\le1$ and $f(0)=c$, the fixed functions are $cE_\alpha(x^\alpha)$. At half order this specializes to $ce^x(1+\operatorname{erf}\sqrt{x})$.

## Prompt 19

**Zvi:** Can you develop the formula for a function that solves the harmonic equation

$$

       D^{1/2}D^{1/2} f= -f
   
$$

I'd like the solution to be of the form

$$

       f(x)=\sum_{i=0}^\infty c_ix^{i/2}
   
$$

Note that there are two solutions.

**ChatGPT:**

Write $f=\sum a_ju_j$ using the normalized powers above. The sequential equation gives $a_{j+2}=-a_j$, leaving $a_0,a_1$ free. The even and odd basis sums are $e^{-x}$ and $e^{-x}\operatorname{erfi}(\sqrt{x})$.

## Prompt 20

**Zvi:** Let $f_1(x)=e^{-x}$ and $f_2(x)=\frac{\sqrt{\pi}}{2}\,e^{-x}\operatorname{erfi}(\sqrt{x})$. 
 I am looking for a relationship between $f_1(x)$  and $f_2(x)$ similar to

$$

       \sin^2(x)+\cos^2(x)=1
   
$$

**ChatGPT:**

A constant sum of their squares cannot hold: both approach zero as $x\to\infty$, while $f_1(0)=1$. A useful identity involving both is $(f_2/f_1)'=e^x/(2\sqrt x)$, equivalently $f_1f_2'-f_1'f_2=e^{-x}/(2\sqrt x)$.

## Prompt 21

**Zvi:** Let us assume that $y=x^2$. Can you write the solutions as functions of $y$?

**ChatGPT:**

On $x\ge0$, substitute $x=\sqrt y$. The solutions become $e^{-\sqrt y}$ and $(\sqrt\pi/2)e^{-\sqrt y}\operatorname{erfi}(y^{1/4})$. This substitution gives their values; transforming the fractional differential equation also requires transforming its kernel.

[Dialogue index](README.md)
