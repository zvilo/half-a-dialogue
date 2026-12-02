# Matching in a Graph

*Graph Algorithms — Matching in a Graph*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you define a finite bijection?

**Claude:**

A **finite bijection** is a function $`f:A\to B`$ between finite sets that is
- **injective** (one-to-one): $`f(a)=f(a')\Rightarrow a=a'`$, and
- **surjective** (onto): every $`b\in B`$ equals $`f(a)`$ for some $`a`$.

Equivalently, $`f`$ pairs the elements of $`A`$ with the elements of $`B`$ perfectly, and it has an inverse $`f^{-1}:B\to A`$. A bijection between finite sets exists iff $`|A|=|B|`$; this is the definition of "having the same number of elements." A bijection from a set to itself is a **permutation**.

In graph language, a bijection $`f:A\to B`$ is a **perfect matching** in the complete bipartite graph $`K_{A,B}`$: each $`a`$ is joined to exactly one $`b`$, and vice versa.


## Prompt 2

**Zvi:** Can you tell me the number of bijections?

**Claude:**

If $`|A|=|B|=n`$, there are
```math
n!=n\cdot(n-1)\cdots2\cdot1
```
bijections: $`f(a_1)`$ has $`n`$ choices, $`f(a_2)`$ has $`n-1`$ (it must differ from $`f(a_1)`$), and so on. If $`|A|\ne|B|`$ there are none.

For comparison: there are $`n^n`$ functions $`A\to B`$ in total, so a random function is a bijection with probability $`n!/n^n\approx\sqrt{2\pi n}\,e^{-n}`$ (Stirling's formula), which is tiny for large $`n`$.


## Prompt 3

**Zvi:** Assume that I have some restrictions. For example, even elements must be mapped to the even elements, and the odd elements must be mapped to the odd elements. Can you count the bijections with restrictions?

**Claude:**

Yes. With the rule "even elements go to even elements and odd to odd" on $`A=B=\{1,\dots,n\}`$, the bijection splits into two independent bijections: one on the even numbers and one on the odd numbers. There are $`\lfloor n/2\rfloor`$ even and $`\lceil n/2\rceil`$ odd numbers, so
```math
\#=\Big\lfloor\frac n2\Big\rfloor!\cdot\Big\lceil\frac n2\Big\rceil! .
```
For $`n=4`$: $`2!\cdot2!=4`$; for $`n=5`$: $`2!\cdot3!=12`$.

**In general,** restrictions are described by a 0/1 matrix $`M`$ with $`m_{ij}=1`$ if $`i`$ may be mapped to $`j`$ (equivalently, a bipartite graph). The number of allowed bijections is
```math
\sum_{\sigma\in S_n}\prod_{i=1}^nm_{i\sigma(i)}=\mathrm{per}(M),
```
the **permanent** of $`M`$. When the restrictions split into independent blocks (as in the even/odd example, where $`M`$ is block diagonal after reordering), the permanent is the product of the blocks' permanents. In general there's no such simplification, and that's the subject of your next question.


## Prompt 4

**Zvi:** Can you explain to me what a permanent is? How hard is it to compute it?

**Claude:**

The **permanent** of an $`n\times n`$ matrix $`M`$ is
```math
\mathrm{per}(M)=\sum_{\sigma\in S_n}\prod_{i=1}^nm_{i\sigma(i)},
```
the same formula as the determinant but **without the signs** $`\mathrm{sgn}(\sigma)`$. For a 0/1 matrix it counts perfect matchings of the corresponding bipartite graph (the restricted bijections).

**How hard is it?** Surprisingly, much harder than the determinant.
- The determinant takes $`O(n^3)`$ by Gaussian elimination, because the signs allow cancellation and row operations.
- **Valiant (1979)** proved that computing the permanent of a 0/1 matrix is **#P-complete**: as hard as counting the solutions of any NP problem. So no polynomial algorithm is expected.
- The best exact algorithm is **Ryser's formula** (1963), via inclusion–exclusion:\
$`\displaystyle \mathrm{per}(M)=(-1)^n\sum_{S\subseteq\{1,\dots,n\}}(-1)^{|S|}\prod_{i=1}^n\sum_{j\in S}m_{ij},`$\
computable in $`O(2^nn)`$ time with Gray-code ordering; feasible up to $`n\approx30`$–$`40`$.
- **Approximation is easy for non-negative matrices:** Jerrum, Sinclair and Vigoda (2004) gave a randomized polynomial-time approximation scheme (an FPRAS), using Markov chain Monte Carlo.
- **Deciding** whether the permanent of a 0/1 matrix is non-zero (whether a perfect matching exists) is easy: bipartite matching, in polynomial time.

So counting matchings is hard, finding one is easy, and approximating the count is easy: a striking example of how counting differs from deciding.


## Prompt 5

**Zvi:** Assume that we are given a set $`A,B`$ such that $`|A|=|B|=n\in \mathbb{N}`$ and some restrictions on the bijection function

```math
f:A\rightarrow B
```

which is described by a bipartite graph $`G(V=A\cup B,E)`$. Clearly, any bijection function $`f`$ has an inverse function

```math
f^{-1}:B\rightarrow A
```

which is also a bijection. I would like you to construct an equation saying that the number of bijection functions from $`A`$ to $`B`$ with the restriction described by the graph $`G(V=A\cup B,E)`$ is equal to the number of bijections from $`B`$ to $`A`$ with the restriction described by the graph $`G(V=A\cup B,E)`$. Clearly, the way to prove this equation is described in the prompt. But without knowing the prompt, this equation becomes very hard to prove.

**Claude:**

Here's an equation of that kind. The natural identity is $`\mathrm{per}(M)=\mathrm{per}(M^T)`$: bijections $`A\to B`$ allowed by the graph correspond to bijections $`B\to A`$ (their inverses) allowed by the same graph, and $`M^T`$ is the restriction matrix seen from $`B`$. Stated as permanents it's too transparent, so write both sides with **Ryser's formula**: summing over subsets of columns on one side and subsets of rows on the other,
```math
\sum_{S\subseteq[n]}(-1)^{|S|}\prod_{i=1}^n\Big(\sum_{j\in S}m_{ij}\Big)\;=\;\sum_{S\subseteq[n]}(-1)^{|S|}\prod_{j=1}^n\Big(\sum_{i\in S}m_{ij}\Big).
```
The left side multiplies **row sums restricted to column sets**; the right side multiplies **column sums restricted to row sets**. Neither side is obviously symmetric, and expanding the products creates huge numbers of terms that must cancel in different ways on the two sides. Without knowing that both sides equal $`(-1)^n`$ times the number of restricted bijections, one direction and its inverse, it's quite hard to see why they agree.

Numerical check with a random $`4\times4`$ restriction matrix: both sides give $`(-1)^4\cdot7`$, i.e. 7 restricted bijections in each direction, matching brute-force enumeration.

![Bipartite graph with four nodes on each side, grey allowed edges and one orange perfect matching.](fig/graphs-matching-graph-p05-1.svg)

*Figure 1. Allowed pairs (grey) between two sets of four elements, here i → j allowed when i and j have the same parity or differ by at most 1. The bijections that respect the restrictions are the perfect matchings of this bipartite graph (one in orange), and their number is the permanent of the 0–1 matrix, which is #P-hard to compute in general.*


## Prompt 6

**Zvi:** Can you remove the permanent from your equation and replace it with a formula? For simplicity, assume that 
```math
A=B=\{1,2,...n\}
```
 One way to do it is to write a generative function that counts the number of bijections for an $`i`$ element in $`A`$. We can write the polynomial for fix $`i\in A`$ 
```math
p_i[x_i]=\sum_{(i,j)\in E} x_{i}^{j}
```
 Now we can compute the leading coefficient of $`\Pi_{i=1}^n x_i`$ in the polynomial 
```math
P[x_1,x_2,...x_n]=\Pi_{i=1}^{n} p_i[x_i]
```
 We can repeat the same process for a bijection from $`B`$ to $`A`$. In this case, we will have the polynomial for fixing $`j\in B`$ 
```math
q_i[y_j]=\sum_{(i,j)\in E } y_{j}^{i}
```
 Now we can compute the leading coefficient of $`\Pi_{j=1}^n y_i`$ in the polynomial 
```math
Q[y_1,y_2,...y_n]=\Pi_{j=1}^{n} q_i[y_j]
```
 Since both numbers are equal we get an equation

**Claude:**

The idea of extracting a coefficient from a product of polynomials is exactly right, but the encoding needs one change: the variable should record **which element is hit**, not **which element is mapping**.

**The problem with $`p_i[x_i]=\sum_{(i,j)\in E}x_i^{\,j}`$.** Each factor uses its own variable $`x_i`$, and the target $`j`$ is stored in the exponent. Expanding $`\prod_ip_i`$, a function $`f`$ contributes the monomial $`\prod_ix_i^{f(i)}`$, so the coefficient of $`x_1x_2\cdots x_n`$ counts functions with $`f(i)=1`$ for **every** $`i`$: everything mapped to element 1. Injectivity is never tested, because different $`i`$'s use different variables. For example, with
```math
M=\begin{pmatrix}1&1&0&1\\1&1&1&1\\0&1&1&1\\1&1&0&0\end{pmatrix},
```
there are 7 restricted bijections, but this coefficient is 0.

**The fix: index variables by the target.** For each $`i\in A`$ let
```math
p_i(x_1,\dots,x_n)=\sum_{j:(i,j)\in E}x_j ,\qquad P=\prod_{i=1}^np_i .
```
Expanding $`P`$ chooses one target $`j=f(i)`$ for each $`i`$ and produces $`\prod_ix_{f(i)}`$, which equals $`x_1x_2\cdots x_n`$ iff $`f`$ hits every target exactly once, i.e. $`f`$ is a bijection. So
```math
[x_1x_2\cdots x_n]\ \prod_{i=1}^n\Big(\sum_{j:(i,j)\in E}x_j\Big)=\#\{\text{restricted bijections }A\to B\}=\mathrm{per}(M).
```
In the other direction, with $`q_j(y)=\sum_{i:(i,j)\in E}y_i`$,
```math
[y_1y_2\cdots y_n]\ \prod_{j=1}^n\Big(\sum_{i:(i,j)\in E}y_i\Big)=\#\{\text{restricted bijections }B\to A\}=\mathrm{per}(M^T),
```
and the equation is that these two coefficients are equal.

(If you want to keep a single variable per factor with targets in exponents, use the Kronecker substitution $`x^{2^j}`$: the coefficient of $`x^{2+4+\dots+2^n}`$ in $`\prod_i\sum_jx^{2^j}`$ counts bijections, because a sum of $`n`$ powers of 2 has $`n`$ binary ones only if they're distinct.)


## Prompt 7

**Zvi:** Compare the previous version of the question with the following one: “
Can you remove the permanent from your equation and replace it with a formula? For simplicity, assume that

```math
A=B=\{1,2,...n\}
```

One way to do it is to write a generative function that counts the number of bijections for an $`i`$ element in $`A`$. We can write the polynomial $`p_i[x_i]`$ for fix $`i\in A`$

```math
p_i[x_1,x_2...,x_n]=\sum_{(i,j)\in E } x_j
```

Note that the polynomial $`p_i[x_i]`$ in code to which number is.
Now we can compute the leading coefficient of $`\Pi_{i=1}^n x_i`$ in the polynomial

```math
p_i[y_1,y_2...,y_n]=\sum_{(i,j)\in E } y_i
```

We can repeat the same process for a bijection from $`B`$ to $`A`$. In this case, we will have the polynomial for fixing $`j\in B`$

```math
q_i[y_j]=\sum_{(i,j)\in E } y_{j}^{i}
```
 Now we can compute the leading coefficient of $`\Pi_{j=1}^n y_i`$ in the polynomial

```math
Q[y_1,y_2,...y_n]=\Pi_{j=1}^{n} q_i[y_j]
```
 Since both numbers are equal, we get an equation.”
Can you say which version is better and why?

**Claude:**

The second version is better in its key idea, but neither is correct as written.

**What the second version gets right.** It defines
```math
p_i(x_1,\dots,x_n)=\sum_{(i,j)\in E}x_j ,
```
with variables indexed by the **target** $`j`$. That's the correct encoding: in the product $`\prod_ip_i`$, the monomial $`x_1\cdots x_n`$ appears exactly once for each restricted bijection. The first version stores the target in an exponent of a variable indexed by the **source**, which doesn't test injectivity and gives the wrong count.

**What's wrong with the second version.**
- After defining $`p_i`$ correctly, it says to take the coefficient of $`\prod x_i`$ in "$`p_i[y_1,\dots,y_n]=\sum_{(i,j)\in E}y_i`$", which is a different polynomial (the summand doesn't even depend on $`j`$). It should be the coefficient in $`P=\prod_{i=1}^np_i(x_1,\dots,x_n)`$.
- The reverse direction goes back to the exponent encoding, $`q_i[y_j]=\sum_{(i,j)\in E}y_j^{\,i}`$, which has the same flaw as the first version. It should be $`q_j(y_1,\dots,y_n)=\sum_{(i,j)\in E}y_i`$.
- The sentence "Note that the polynomial $`p_i[x_i]`$ in code to which number is" is garbled; presumably it means "the polynomial $`p_i`$ encodes the possible images of $`i`$."

So: version 2 has the right idea for one direction and needs the same idea applied consistently to both.


## Prompt 8

**Zvi:** Check again both versions and try to find a mistake

**Claude:**

Here are all the mistakes I find, going through both versions carefully.

**Version 1**
1. **Wrong encoding.** $`p_i[x_i]=\sum_{(i,j)\in E}x_i^{\,j}`$ puts the target in the exponent of a variable indexed by the source. The coefficient of $`x_1\cdots x_n`$ in $`\prod p_i`$ then counts functions with all $`f(i)=1`$, not bijections (0 instead of 7 in my example).
2. **"Leading coefficient"** is the wrong term. All monomials of $`\prod p_i`$ (in the corrected encoding) have the same total degree $`n`$, so "leading" depends on a monomial order and generally picks a different monomial. What's needed is "the coefficient of the monomial $`x_1x_2\cdots x_n`$."
3. **The reverse direction** $`q_i[y_j]=\sum y_j^{\,i}`$ has the same encoding flaw, and the indices are inconsistent: the factor is called $`q_i`$ but should be indexed by $`j\in B`$, and the target monomial is written $`\prod_jy_i`$ instead of $`\prod_jy_j`$.

**Version 2**
4. The definition $`p_i=\sum_{(i,j)\in E}x_j`$ is correct, but it's labeled $`p_i[x_i]`$, which suggests a single variable.
5. The polynomial whose coefficient is taken is given as $`p_i[y_1,\dots,y_n]=\sum y_i`$, which is wrong (wrong variables, and the summand doesn't depend on $`j`$); it should be $`\prod_{i=1}^np_i`$.
6. The reverse direction repeats Version 1's exponent encoding (mistake 1) and its index inconsistency (mistake 3).
7. "Leading coefficient" again (mistake 2), and the garbled sentence about what $`p_i`$ encodes.

**The corrected statement:**
```math
[x_1\cdots x_n]\prod_{i=1}^n\Big(\sum_{j:(i,j)\in E}x_j\Big)\;=\;[y_1\cdots y_n]\prod_{j=1}^n\Big(\sum_{i:(i,j)\in E}y_i\Big),
```
both sides being the number of restricted bijections (the permanent of the restriction matrix and of its transpose). Equivalently, in the Ryser form from before, it's an identity between two inclusion–exclusion sums that look quite different.
