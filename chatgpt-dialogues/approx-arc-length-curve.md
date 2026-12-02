# Arc Length of a Curve

*Approximation — Arc Length of a Curve*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain the way we compute the length of a curve?

**ChatGPT:**

Approximate a trip along $\gamma(t)$ by straight segments joining consecutive sampled positions. The supremum of their summed lengths over partitions is the curve length. For a continuously differentiable curve this equals $\int_a^b\|\gamma'(t)\|_2\,dt$. Traversing a piece twice counts it twice, so length of a parametrized trip can differ from length of the underlying image.

## Prompt 2

**Zvi:** The definition of the length of the curve assumes we are working with $L_2$, but there is no reason to prefer $L_2$ to a general norm. Can you extend the definition for a general norm?

**ChatGPT:**

Replace the Euclidean norm in both definitions by the chosen norm. On the segment from $(0,0)$ to $(1,1)$, for example, $L_1=2$, $L_2=\sqrt2$ and $L_\infty=1$. Under $L_1$ both coordinate variations contribute additively. Under $L_\infty$ moving both coordinates simultaneously costs only the larger instantaneous speed.

![Diagonal of the unit square and its horizontal and vertical displacements](figures/length-in-three-norms.svg)

*The solid segment is the trip. The dotted legs show the two coordinate displacements used to compute its length in each norm.*

## Prompt 3

**Zvi:** We wanted to calculate the arc length of a curve according to $L_1$ or $L_\infty$ for the following functions: 
 -

$$

        r(t)=\left(\cos(m t),\sin(n t)\right)
    
$$
 
 -

$$

        r(t)=\left(t,t^n\right)
    
$$
 
 Usually, when we compute the length of a curve

$$

    r(t)=\left(x_1(t),..,x_n(t)\right)

$$

the formula is

$$

    L = \int_a^b \|\mathbf{r}'(t)\|_{2}\, dt.

$$
 
 However, it is possible to compute the length of a curve in any norm. The formula for computing the length of the curve $r(t)$ in the $L_p$ norm is

$$

    L = \int_a^b \|\mathbf{r}'(t)\|_{p}\, dt

$$
 
 We wanted to calculate the arc length of a curve according to $L_1$ or $L_\infty$ for the following functions: 
 -

$$

        r(t)=\left(\cos(m t),\sin(n t)\right)
    
$$
 
 -

$$

        r(t)=\left(t,t^n\right)
    
$$
 Can you solve the equation

$$

    m |\sin{m t}|= n |\cos{n t}|
    
$$

You can assume that $m\mid n$. 
 
 
 In previous prompts, we discussed the length of a curve. I'd like to extend it to the area of a surface. First, I'd like you to define a surface and then write a formula for computing it, similar to the length of a curve. 
 
 
 If I would like to extend this definition to a general dimension, i.e., instead of having length and area, we would have a volume of dimension $d$, the cross product is no longer useful. Can you define it in general dimension using a generalization of the cross product?

**ChatGPT:**

For the trigonometric curve take one period $[0,2\pi]$ with positive integer frequencies. Its $L_1$ length is $4(m+n)$. Write $n=km$ and $u=mt$. The switching equation for $L_\infty$ reduces, on squaring, to $1-c^2=k^2T_k(c)^2$, where $c=\cos u$ and $T_k$ is the Chebyshev polynomial. Keep real solutions in $[-1,1]$, lift to times in the interval, and integrate the larger absolute velocity between switches, splitting also at sign changes. For $m=n=1$ this gives $4\sqrt2$. For $(t,t^n)$ on $[0,1]$, $L_1=2$ for $n\ge1$. If $n>1$, $L_\infty=1+t_*-t_*^n$ with $t_*=n^{-1/(n-1)}$; for $n=1$ it is one. Different parameter intervals change these numbers. 

For a regular parametrized surface $\Phi(u,v)$ in Euclidean space the area element is $\sqrt{\det(J^\top J)}\,du\,dv$, where $J$ has the two tangent vectors as columns. For dimension $d$, use all $d$ columns: the square root of their Gram determinant is the Euclidean norm of their exterior product. This works in any ambient dimension at least $d$. For a non-Euclidean norm, length alone does not select a unique higher-dimensional volume convention; specify a volume measure before generalizing the formula.

[Dialogue index](README.md)
