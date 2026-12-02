# Discrete Calculus

*Recursion and Induction — Discrete Calculus*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Assume that $n\in \mathbb{N}$, let $\alpha_i\in \mathbb{R}$, and let $p(x)$ be the polynomial

$$

        p(x)=\sum_{i=0}^{n} \alpha_i x^i.
    
$$

I have the function

$$

        a_m= \sum_{i=1}^m p(i).
    
$$

I'd like to find a formula for $a_m$.

**ChatGPT:**

Use the Newton basis about one. With $c_j=\Delta^jp(1)$ we have $p(i)=\sum_jc_j\binom{i-1}{j}$. Summing over $i=1,\ldots,m$ gives $a_m=\sum_jc_j\binom{m}{j+1}$, including $a_0=0$.

## Prompt 2

**Zvi:** I'd like to find an algorithm that computes the formula for this recursive sequence. Can you help me?

**ChatGPT:**

Evaluate $p$ at $1,\ldots,n+1$. Write these values in a row and repeatedly replace the row by adjacent differences. Store the first element of each row as $c_j$. The previous binomial sum is the resulting formula.

## Prompt 3

**Zvi:** What is the time complexity of this algorithm?

**ChatGPT:**

Horner evaluation at $n+1$ points costs $O(n^2)$ arithmetic operations, as does the full triangular difference table. Over large integers or rationals the cost per operation depends on operand size.

## Prompt 4

**Zvi:** What is the time complexity of computing the coefficients $\beta_j$?

**ChatGPT:**

To obtain monomial coefficients $\beta_j$, form successive binomial polynomials by multiplying by $(m-k)/(k+1)$, maintaining their coefficient arrays. Updating and accumulating each polynomial costs $O(k)$, hence $O(n^2)$ in total.

## Prompt 5

**Zvi:** So the time complexity of computing the formula is $O(n^2)$?

**ChatGPT:**

Yes, for the stated direct algorithm in the arithmetic-operation model. This is an upper bound and need not be optimal. It is independent of the evaluation index $m$ when the goal is the symbolic polynomial.

## Prompt 6

**Zvi:** Can you write the code? Be careful: the code can be wrong, and you need to check it.

**ChatGPT:**

Here is Python for the Newton coefficients and an exact check including a nonzero constant term. 
~~~python
from math import comb
def sum_coefficients(alpha):
    values = [sum(a*x**j for j,a in enumerate(alpha)) for x in range(1,len(alpha)+1)]
    out = []
    while values:
        out.append(values[0])
        values = [b-a for a,b in zip(values,values[1:])]
    return out
c = sum_coefficients([3,2])
assert c == [5,2]
assert all(sum(a*comb(m,j+1) for j,a in enumerate(c)) == 3*m+m*(m+1) for m in range(20))
~~~
The identity holds because $5m+2\binom m2=3m+m(m+1)$.

## Prompt 7

**Zvi:** I noticed that the formula for $a_m$ is a polynomial in $m$ of degree $n+1$. So we can write a linear system of equations and compute the coefficients.

**ChatGPT:**

Yes. The sum polynomial has degree at most $n+1$ and constant term zero. Its values at $m=1,\ldots,n+1$ give $n+1$ independent equations for its remaining coefficients. Distinct points guarantee uniqueness.

## Prompt 8

**Zvi:** At this point in our conversation, the LLM got it wrong: it assumed that 

$$

        \alpha_0=0.
    
$$

**ChatGPT:**

The input's constant coefficient $\alpha_0$ can take any value. It contributes $\alpha_0m$ to the sum. The zero constant coefficient belongs to the output polynomial, because the empty sum at $m=0$ is zero.

## Prompt 9

**Zvi:** What is the time complexity of solving the linear system?

**ChatGPT:**

Dense elimination takes $O(n^3)$ arithmetic operations. The interpolation system has special structure: on equally spaced nodes a difference table plus conversion of the Newton basis takes $O(n^2)$. These are exact arithmetic counts, separate from numerical conditioning.

[Dialogue index](README.md)
