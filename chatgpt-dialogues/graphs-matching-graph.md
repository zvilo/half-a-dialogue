# Matching in a Graph

*Graph Algorithms — Matching in a Graph*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you define a finite bijection?

**ChatGPT:**

Imagine three students and three numbered seats. Give each student exactly one seat. If nobody shares a seat and no seat remains empty, the seating plan is a bijection. You can read it in either direction. Ask a student where she sits, or point to a seat and ask who occupies it. Both questions have unique answers.

Formally, a function $f:A\to B$ between finite sets is a bijection if for every $b\in B$ there exists exactly one $a\in A$ with $f(a)=b$. Existence gives surjectivity and uniqueness gives injectivity. The rule sending $b$ to that unique $a$ defines $f^{-1}$.

For finite sets of equal size, you can save yourself one check. If all $n$ students occupy distinct seats, they occupy $n$ of the $n$ seats. That last inference uses finiteness. On the nonnegative integers, $k\mapsto k+1$ is injective and leaves seat zero empty.

## Prompt 2

**Zvi:** Can you tell me the number of bijections?

**ChatGPT:**

If the two finite sets have different sizes, there are zero bijections. If both have size $n$, there are $n!$.

Line up the students in a fixed order. The first has $n$ choices, the second has $n-1$ remaining choices, and so on down to one. Multiplying gives $n(n-1)\cdots 1$. Why don’t we divide by the number of ways to line up the students? We fixed that order before we began. Every seating plan generates exactly one sequence of choices in it.

For three students the six sequences are $123,132,213,231,312,321$, where the second digit gives the second student's seat. This convention will be useful when we impose restrictions. Even the empty case fits the formula. There is exactly one function from the empty set to itself, the empty assignment, so $0!=1$.

## Prompt 3

**Zvi:** Assume that I have some restrictions. For example, even elements must be mapped to the even elements, and the odd elements must be mapped to the odd elements. Can you count the bijections with restrictions?

**ChatGPT:**

Suppose both sides are labeled $1,\ldots,5$. First seat students $2$ and $4$ in seats $2$ and $4$. Either they keep their numbers or they swap. For each choice, the three odd students can occupy the odd seats in six ways. The answer is $2!\,3!=12$, out of $5!=120$ unrestricted plans.

Generally the even counts on the two sides must agree, and likewise the odd counts. If they do, call the counts $e$ and $o$. The answer is $e!o!$. On $1,\ldots,n$ this becomes

$$
\lfloor n/2\rfloor!\,\lceil n/2\rceil!.
$$

The multiplication works because an even student's choice never takes a seat away from an odd student. With overlapping choices, that independence disappears. Suppose the allowed seats for students 1, 2 and 3 are respectively $\{1,2\},\{2,3\},\{3,1\}$. If student 1 takes seat 1, student 3 must take 3, forcing student 2 into 2. If student 1 takes 2, student 2 must take 3, leaving 1 for student 3. We get only $123$ and $231$, although each student individually had two choices.

## Prompt 4

**Zvi:** Can you explain to me what a permanent is? How hard is it to compute it?

**ChatGPT:**

Write a 1 for an allowed seat and a 0 for a forbidden one. Our last example gives

$$
M=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}.
$$

The permanent of any square matrix is

$$
\mathrm{per}(M)=\sum_{\sigma\in S_n}\prod_{i=1}^n M_{i,\sigma(i)}.
$$

Each permutation selects one entry in every row and every column. For a zero-one matrix the product is 1 precisely when every selected entry is allowed. Our two plans therefore give $\mathrm{per}(M)=2$. The determinant inserts a sign for each permutation. For the two-by-two all-ones matrix the two plans cancel in the determinant, while the permanent counts both.

Exact computation for general zero-one matrices is #P-complete (Valiant, 1979). Finding one perfect matching, or deciding whether one exists, takes polynomial time. Counting them all exactly is the harder problem in the sense that a polynomial-time counting algorithm would also solve every problem in #P in polynomial time.

Here is an exact algorithm you can derive from the seating plan. Let $D(S)$ count ways to seat the first $|S|$ students using exactly the seats in $S$. Condition on the last student's seat.

$$
D(\varnothing)=1,\qquad
D(S)=\sum_{j\in S} M_{|S|,j}\,D(S\setminus\{j\})\quad(S\ne\varnothing).
$$

The answer is $D(\{1,\ldots,n\})$. There are $2^n$ subsets and at most $n$ terms per subset, hence $O(n2^n)$ arithmetic operations. This is an upper bound. #P-completeness by itself supplies no exponential lower bound.

## Prompt 5

**Zvi:** Assume that we are given a set $A,B$ such that $|A|=|B|=n\in \mathbb{N}$ and some restrictions on the bijection function

$$

     f:A\rightarrow B
    
$$

which is described by a bipartite graph $G(V=A\cup B,E)$. Clearly, any bijection function $f$ has an inverse function

$$

     f^{-1}:B\rightarrow A
    
$$

which is also a bijection. I would like you to construct an equation saying that the number of bijection functions from $A$ to $B$ with the restriction described by the graph $G(V=A\cup B,E)$ is equal to the number of bijections from $B$ to $A$ with the restriction described by the graph $G(V=A\cup B,E)$. Clearly, the way to prove this equation is described in the prompt. But without knowing the prompt, this equation becomes very hard to prove.

**ChatGPT:**

Your proof suggests a stronger statement. We can pair the individual terms on the two sides, even if each edge carries its own weight. Label the parts $a_1,\ldots,a_n$ and $b_1,\ldots,b_n$. Put $M_{ij}=0$ on forbidden pairs and give each allowed pair weight $M_{ij}$. Then

$$
\sum_{\sigma\in S_n}\prod_i M_{i,\sigma(i)}
=
\sum_{\tau\in S_n}\prod_j M_{\tau(j),j}.
$$

This is $\mathrm{per}(M)=\mathrm{per}(M^{\mathsf T})$. For a given $\sigma$, put $\tau=\sigma^{-1}$ and rename $j=\sigma(i)$. Each factor survives unchanged, and inversion pairs every summand exactly once. Setting every allowed weight to one recovers your counting equation.

![The same three edges read from students to seats and from seats to students](figures/matching-inverse.svg)

*Read the blue matching from left to right to obtain 231. Read it from right to left to obtain 312. The gray edges complete the allowed graph.*

There is a subtlety here. The reverse list $312$ would be forbidden if we used it as a forward plan in the original matrix. Inversion changes which side indexes the rows. We can use the very same undirected graph because we exchange its two parts. The matrix itself need not be symmetric.

## Prompt 6

**Zvi:** Can you remove the permanent from your equation and replace it with a formula? For simplicity, assume that 
$$
 A=B=\{1,2,...n\} 
$$
 One way to do it is to write a generative function that counts the number of bijections for an $i$ element in $A$. We can write the polynomial for fix $i\in A$ 
$$
 p_i[x_i]=\sum_{(i,j)\in E} x_{i}^{j} 
$$
 Now we can compute the leading coefficient of $\Pi_{i=1}^n x_i$ in the polynomial 
$$
 P[x_1,x_2,...x_n]=\Pi_{i=1}^{n} p_i[x_i] 
$$
 We can repeat the same process for a bijection from $B$ to $A$. In this case, we will have the polynomial for fixing $j\in B$ 
$$
 q_i[y_j]=\sum_{(i,j)\in E } y_{j}^{i} 
$$
 Now we can compute the leading coefficient of $\Pi_{j=1}^n y_i$ in the polynomial 
$$
 Q[y_1,y_2,...y_n]=\Pi_{j=1}^{n} q_i[y_j] 
$$
 Since both numbers are equal we get an equation

**ChatGPT:**

Your powers encode the whole function beautifully. The problem is the particular coefficient you ask us to read. In

$$
P(x)=\prod_i\left(\sum_{j:(i,j)\in E}x_i^j\right),
$$

the exponent of $x_i$ tells me where student $i$ sits. Thus $[x_1x_2\cdots x_n]P$ asks whether **everyone sits in seat 1**. For $n>1$ that assignment cannot be a bijection.

We can keep your encoding. Write $Q(y)=\prod_j\left(\sum_{i:(i,j)\in E}y_j^i\right)$. With brackets denoting coefficient extraction, the repaired equation is

$$
\sum_{\sigma\in S_n}
\left[\prod_i x_i^{\sigma(i)}\right]P
=
\sum_{\tau\in S_n}
\left[\prod_j y_j^{\tau(j)}\right]Q.
$$

Each side selects exactly those exponent lists in which every number from 1 through $n$ occurs once. In our example the forward monomials are $x_1x_2^2x_3^3$ and $x_1^2x_2^3x_3$. The reverse monomials are $y_1y_2^2y_3^3$ and $y_1^3y_2y_3^2$.

There is a price for preserving all that information. We have written a sum over $n!$ possible lists. If we want a single coefficient, we should ask what information we can afford to forget.

## Prompt 7

**Zvi:** Compare the previous version of the question with the following one: “
Can you remove the permanent from your equation and replace it with a formula? For simplicity, assume that

$$

        A=B=\{1,2,...n\}
    
$$

One way to do it is to write a generative function that counts the number of bijections for an $i$ element in $A$. We can write the polynomial $p_i[x_i]$ for fix $i\in A$

$$

        p_i[x_1,x_2...,x_n]=\sum_{(i,j)\in E } x_j
    
$$

Note that the polynomial $p_i[x_i]$ in code to which number is.
Now we can compute the leading coefficient of $\Pi_{i=1}^n x_i$ in the polynomial

$$

        p_i[y_1,y_2...,y_n]=\sum_{(i,j)\in E } y_i
    
$$

We can repeat the same process for a bijection from $B$ to $A$. In this case, we will have the polynomial for fixing $j\in B$

$$

        q_i[y_j]=\sum_{(i,j)\in E } y_{j}^{i}
    
$$
 Now we can compute the leading coefficient of $\Pi_{j=1}^n y_i$ in the polynomial

$$

        Q[y_1,y_2,...y_n]=\Pi_{j=1}^{n} q_i[y_j]
    
$$
 Since both numbers are equal, we get an equation.”
Can you say which version is better and why?

**ChatGPT:**

I prefer the second version for counting. You made the decisive change in the first factor. When student $i$ chooses seat $j$, write $x_j$. Now every student choosing seat 2 contributes to the **same** exponent of $x_2$. That exponent measures occupancy.

Complete the change in both directions, keeping two labeled copies of $\{1,\ldots,n\}$ even when the labels agree. The equation becomes

$$
[x_1\cdots x_n]\prod_{i=1}^n
\left(\sum_{j:(i,j)\in E}x_j\right)
=
[y_1\cdots y_n]\prod_{j=1}^n
\left(\sum_{i:(i,j)\in E}y_i\right).
$$

On the left, every student makes one choice because we take one term from each factor. Every seat is used once because we select the monomial with all exponents one. On the right, seats choose students by the same rule. A matching contributes once to each side.

Try expanding $(x_1+x_2)(x_2+x_3)(x_3+x_1)$. Choosing the first term in each factor gives $x_1x_2x_3$. Choosing the second in each gives $x_2x_3x_1$. Commutativity merges these contributions, producing coefficient 2. The first version kept them separate, so I would still use it if I wanted to recover the actual plans.

One terminology correction matters. A *leading* term depends on a monomial order. We want a *specified* coefficient. Under lexicographic order with $x_1>x_2>x_3$, the leading monomial here is $x_1^2x_2$, which describes a collision.

## Prompt 8

**Zvi:** Check again both versions and try to find a mistake

**ChatGPT:**

I checked again, and there are two different tests we should run. Does the proposed expression count bijections? And do its two sides even agree?

**First version.** Take the allowed matrix

$$
M=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

There is exactly one bijection. Student 2 must take seat 2. Your power encoding gives

$$
P=(x_1+x_1^2)x_2^2,\qquad Q=y_1(y_2+y_2^2).
$$

Consequently $[x_1x_2]P=0$ and $[y_1y_2]Q=1$. Even the equality fails. The forward test asks whether column 1 consists entirely of ones. The reverse test asks the same about row 1. Those are different properties.

**Second version.** The opening sum over $x_j$ is right. The next displayed sum holds $i$ fixed and repeats $y_i$ once per neighbor. That produces $d_i y_i$, where $d_i$ is the row degree. Multiplying these expressions would count all independent choices, including collisions. The later formula for $q$ also returns to powers. On the complete two-by-two graph the corrected forward product $(x_1+x_2)^2$ gives coefficient 2, while the reverse power product $(y_1+y_1^2)(y_2+y_2^2)$ gives coefficient 1.

For the reverse direction, fix **$j$**, call the factor $q_j$, sum **$y_i$** over its neighbors, then extract **$\prod_j y_j$** from the product of all factors. The triangular example now gives $(x_1+x_2)x_2$ and $y_1(y_1+y_2)$, both with the desired coefficient 1.

The reason to keep both test graphs is worth remembering. On the complete graph the first version gives the same wrong number on both sides. An asymmetric graph exposes the error that symmetry hid.

[Dialogue index](README.md)
