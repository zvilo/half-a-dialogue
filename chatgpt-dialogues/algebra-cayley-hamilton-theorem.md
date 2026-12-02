# Cayley–Hamilton Theorem

*Algebra — Cayley–Hamilton Theorem*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain the Cayley–Hamilton theorem?

**ChatGPT:**

Every square matrix $A$ satisfies its characteristic polynomial. For a $2\times2$ matrix this says $A^2-(\operatorname{tr}A)A+(\det A)I=0$. For example, the Fibonacci matrix $A=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ has trace one and determinant minus one, so $A^2=A+I$. Multiplying by $A^n$ now turns that single quadratic identity into a recurrence for *every* matrix power.

## Prompt 2

**Zvi:** Suppose I have a square matrix $A$ of real numbers, and I wish to compute a formula for the general powers of $A$, i.e., we wish to compute

$$

        A^n
    
$$

for general $n\in \mathbb{R}$ if it exists. Can you explain how to do it and what the relationship is with the Cayley–Hamilton theorem?

**ChatGPT:**

Separate real exponents from integer exponents. For nonnegative integer $n$, divide $x^n$ by the minimal polynomial $m_A(x)$ and evaluate the remainder at $A$. For real $s$, a particularly clean case is a real symmetric positive definite $A=Q\Lambda Q^\top$: define $A^s=Q\,\mathrm{diag}(\lambda_j^s)Q^\top$. More generally, a choice of logarithm gives $A^s=\exp(s\log A)$. Such choices need not be unique or real: the $1\times1$ matrix $[-1]$ has no real square root. Cayley–Hamilton reduces algebra once a power is defined; it cannot select a branch.

## Prompt 3

**Zvi:** So, if I have a linear recurrence $V_n=A V_{n-1}$, where

$$

        V_n=(v_{1,n},\dots,v_{k,n})
    
$$

and $A$ is a $k\times k$ matrix, then we can use the Cayley–Hamilton theorem to solve the recurrence.

**ChatGPT:**

Exactly. The explicit solution is $V_n=A^nV_0$. If $p_A(x)=x^k+c_{k-1}x^{k-1}+\cdots+c_0$, multiply $p_A(A)=0$ by $A^nV_0$. Every coordinate satisfies the same scalar recurrence of order at most $k$. Some starting vectors need fewer terms: an eigenvector initial state gives a first-order scalar rule even for a very large $A$.

## Prompt 4

**Zvi:** Now I'd like to solve the recurrence

$$

        V_n=A V_{n-1}+B V_{n-2}
    
$$

So the  Cayley–Hamilton theorem does not exactly fit. We need to extend it. Can you do that?

**ChatGPT:**

Keep the previous two vectors as one state: $W_n=(V_n,V_{n-1})^\top$. Then $W_n=M W_{n-1}$ with $M=\begin{pmatrix}A&B\\I&0\end{pmatrix}$. The lower row remembers the previous value and the upper row calculates the new one. The original theorem applies directly to this $2k\times2k$ matrix, even when $A$ and $B$ do not commute.

![Two inputs contribute to the next vector. The lower register copies the previous vector so the next step has both inputs again.](figures/companion-state.svg)

*Two inputs contribute to the next vector. The lower register copies the previous vector so the next step has both inputs again.*

## Prompt 5

**Zvi:** Can you give a reference for this extension?

**ChatGPT:**

The relevant term is **companion linearization of a matrix polynomial**. A standard reference is I. Gohberg, P. Lancaster and L. Rodman, *Matrix Polynomials*. In that notation the quadratic polynomial here is $x^2I-xA-B$ and the matrix $xI-M$ is its larger linear representation.

## Prompt 6

**Zvi:** Can you extend it to a general case?

$$

        V_n=A_1 V_{n-1}+A_2 V_{n-2}+...+A_r V_{n-r}
    
$$

**ChatGPT:**

Stack $W_n=(V_n,V_{n-1},\ldots,V_{n-r+1})^\top$. Use the block row $[A_1\,A_2\,\cdots\,A_r]$ followed by identity blocks immediately below the diagonal and zeros elsewhere. One multiplication advances all $r$ registers. From initial vectors up to $V_{r-1}$, use $W_n=M^{n-r+1}W_{r-1}$ for $n\ge r-1$ and read its first block.

## Prompt 7

**Zvi:** Will the following reduction work?

$$

        p(x)=\det(x^r I -\sum_{j=1}^{r} A_{j} x^{r-j})
    
$$

then find the roots of $p(x)=0$?

**ChatGPT:**

Yes, the determinant you wrote is the characteristic polynomial of the block companion matrix. To see the mechanism try a mode $V_n=x^nv$: the required equation is $Q(x)v=0$, where $Q(x)=x^r I-\sum_j A_jx^{r-j}$. A root identifies a possible mode. For a full solution you also need its vector directions, the initial conditions and generalized eigenvectors in defective cases. Repeated roots alone do not determine the Jordan blocks.

## Prompt 8

**Zvi:** Solving systems of differential equations and solving systems of recursive equations use the same ideas. Can you translate the general Cayley–Hamilton theorem  
$$

        p(x)=\det(x^r I -\sum_{j=1}^{r} A_{j} x^{r-j})
    
$$

to the area of solving linear systems of differential equations?

**ChatGPT:**

For $V^{(r)}=A_1V^{(r-1)}+\cdots+A_rV$, stack the derivatives in descending order. One obtains $\dot W=MW$ with the same block matrix. Substitute $V(t)=e^{xt}v$ to get $Q(x)v=0$. Discrete propagation uses $M^n$, continuous propagation uses $e^{tM}$. A Jordan chain gives polynomial factors in the index or in time, respectively.

## Prompt 9

**Zvi:** What are the eigenvalues and eigenvectors of $M$?

**ChatGPT:**

The eigenvalues of $M$ are the roots of $\det Q(x)$. For any $v\ne0$ in $\ker Q(x)$, a matching eigenvector is $(x^{r-1}v,x^{r-2}v,\ldots,v)^\top$. The identity subdiagonal gives the lower equations immediately and the top equation is exactly $Q(x)v=0$. This even works for $x=0$.

## Prompt 10

**Zvi:** The kernel for ordinary differential equations is $e^{At}$, while the kernel for solving recursive equations is $A^n$. I'd like to know what happens if I use the kernel

$$

        \frac{1}{1-A}= \sum_{n=0}^{\infty} A^n
    
$$

**ChatGPT:**

If $\rho(A)<1$, the series converges in finite dimensions to $(I-A)^{-1}$. Multiply a finite sum by $I-A$ to get $I-A^{N+1}$ and pass to the limit. It sums the contribution of *all* step counts rather than propagating for one fixed count. The generating function $(I-zA)^{-1}$ retains each count as the coefficient of $z^n$.

## Prompt 11

**Zvi:** So the kernel

$$

        \frac{1}{1-A}= \sum_{n=0}^{\infty} A^n
    
$$

allows us to write recursive equations on the tail of the sequence?

**ChatGPT:**

Yes. For $V_j=A^jV_0$ and $\rho(A)<1$, define the tail sum $T_n=\sum_{j=n}^\infty V_j$. Then $T_n=(I-A)^{-1}V_n$, $T_n-T_{n+1}=V_n$, and $T_{n+1}=AT_n$. At eigenvalue one the series can diverge, so convergence is essential to this interpretation.

## Prompt 12

**Zvi:** Is the kernel

$$

        \frac{1}{1-A}= \sum_{n=0}^{\infty} A^n
    
$$

related to hyperbolic geometry?

**ChatGPT:**

A resolvent does not by itself determine a hyperbolic metric. One concrete connection is an operator $A$ describing a random walk on a graph modeling hyperbolic space. The entries of $\sum z^nA^n$ then aggregate walks between vertices; their decay with hyperbolic distance is a geometric question. The same resolvent construction also works on a flat grid.

## Prompt 13

**Zvi:** What does a hyperbolic differential equation look like?

**ChatGPT:**

The wave equation $u_{tt}=c^2u_{xx}$ is a basic example. In one dimension its solutions include $F(x-ct)+G(x+ct)$, so data propagate along characteristics $x\pm ct=\mathrm{constant}$. Hyperbolicity here describes a PDE's propagation structure. An equation can be hyperbolic on flat Euclidean space.

## Prompt 14

**Zvi:** So if the recurrence contains polynomials in $n$, can we work with the kernels

$$

        \frac{\partial\frac{1}{1-A}}{\partial A } = \sum_{n=0}^{\infty} n A^{n-1} = \frac{1}{(1-A)^2}
    
$$

**ChatGPT:**

For a scalar indeterminate $z$, differentiating $(I-zA)^{-1}$ yields $(I-zA)^{-1}A(I-zA)^{-1}=\sum_{n\ge1}nz^{n-1}A^n$. If you differentiate with respect to the *matrix* $A$, specify a direction $H$: the derivative of $(I-A)^{-1}$ is $(I-A)^{-1}H(I-A)^{-1}$. Taking $H=I$ recovers the squared resolvent in your example. Repeated scalar differentiation generates polynomial weights on the sequence.

## Prompt 15

**Zvi:** What about the following case?

$$

        V_n=P_1(n)A_1 V_{n-1}+P_2(n)A_2 V_{n-2}+...+P_r(n)A_r V_{n-r}
    
$$

**ChatGPT:**

Now the evolution matrix itself changes with the index. Use a block companion $M_n$ whose top blocks are $P_j(n)A_j$. The exact propagator is the ordered product $M_nM_{n-1}\cdots M_r$. Each factor generally has a different characteristic polynomial, so a single constant Cayley–Hamilton recurrence no longer follows. Generating functions offer another route: multiplication by $n$ corresponds to $z\,d/dz$, with index shifts and initial terms tracked explicitly. The scalar example $v_n=nv_{n-1}$ gives $n!v_0$, illustrating how much the sequence class has expanded.

[Dialogue index](README.md)
