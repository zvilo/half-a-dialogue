# Symmetric Polynomials

*Algebra — Symmetric Polynomials*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I am interested in groups. Can you describe what a group is and why it is important?

**ChatGPT:**

Imagine labeling the corners of a square, then turning it a quarter turn or reflecting it across a diagonal. Each move rearranges the labels, and any sequence of moves gives another symmetry of the square. The moves form a **group**. The operation is composition, which is associative. Doing nothing gives the identity, and every move has an inverse. Order can matter. Reflecting and then rotating can send a corner to a different place than rotating and then reflecting.

Why introduce this language when we are heading toward polynomials? A polynomial can have several roots and there is no preferred order in which to list them. A group lets us ask exactly which rearrangements preserve the information we know, and which quantities survive every such rearrangement.

## Prompt 2

**Zvi:** What are symmetric polynomials? Can you explain the connections between symmetric polynomials and groups?

**ChatGPT:**

A polynomial is symmetric if permuting the variables leaves it unchanged. For three variables, the elementary examples are $e_1=x+y+z$, $e_2=xy+xz+yz$ and $e_3=xyz$. Every permutation sends the terms of each sum to terms of the same sum. For instance, the apparently different invariant $x^2+y^2+z^2$ equals $e_1^2-2e_2$.

The symmetric group $S_n$ acts by permuting the $n$ variables. The fundamental theorem of symmetric polynomials says that every polynomial fixed by this action can be written uniquely as a polynomial in $e_1,\ldots,e_n$, where $e_k$ sums all products of $k$ distinct variables. Expanding $\prod_i(t-x_i)$ explains the choice of these generators. A contribution to $t^{n-k}$ comes from picking the negative variable in exactly $k$ factors, so its coefficient is $(-1)^ke_k$.

## Prompt 3

**Zvi:** A polynomial can be represented in two ways: as a sum of monomials $x^i$ or as a product over its roots:

$$

        p(x)=(x-\alpha_1)(x-\alpha_2)...(x-\alpha_n)
    
$$

While symmetric polynomials appear naturally in the first representation, the roots appear naturally in the second. Can you describe Galois theory from the perspective of the second representation?

**ChatGPT:**

Suppose our base field is $\mathbb Q$. In the factorization of $t^4-2$, label the roots $a,-a,ia,-ia$ with $a=\sqrt[4]{2}>0$. The splitting field is $\mathbb Q(a,i)$. A field automorphism fixing the rationals must send a root to a root, because applying it to $a^4=2$ preserves the equation. It must also respect relations among the roots. Once it sends $a$ to $ia$, for instance, it must send $-a$ to $-ia$. An arbitrary permutation of the four labels can violate that rule.

The resulting group has eight elements. There are four choices for the image of $a$ and two for the image of $i$. To check the count, $t^4-2$ is irreducible by Eisenstein at two, and adjoining $i$ doubles the degree of the real field $\mathbb Q(a)$. The eight symmetries act like the rotations and reflections of the square of roots. Galois theory asks which root expressions stay fixed under which subgroups. For example, fixing $a^2=\sqrt2$ rules out the quarter-turn $a\mapsto ia$.

## Prompt 4

**Zvi:** Let's assume that we study a polynomial

$$

        q(x)=a_0 +a_1 x+ \dots+a_n x^n \in \mathbb{Z}_{p}[x],
    
$$

where all the coefficients are in $\mathbb{Z}_{p}$ and $n<p$. When we extend the field $\mathbb{F}_p=\mathbb{Z}_{p}$, we add all the roots of the polynomial $q(x)$ to the field. Denote the roots of $q(x)$ by $\alpha_1,\dots,\alpha_n$; they become numbers as well. So instead of looking at polynomials of higher degree, I'd like to add monomials like $x^{\alpha_i}$. Do we get the same theory as Galois theory?

**ChatGPT:**

There is a way to give your exponents a precise meaning. Let $K$ be the splitting field and introduce a formal symbol $X^u$ for every $u\in K$, with $X^u X^v=X^{u+v}$. Finite linear combinations over $\mathbb F_p$ form the group algebra of the additive group of $K$. Frobenius acts on the labels by $X^u\mapsto X^{u^p}$, so the Galois action really does appear in your construction.

What changes is the algebra of the symbols. Since $pu=0$, every $(X^u)^p$ equals $X^0=1$. In characteristic $p$, $(X^u-1)^p=0$, even though $X^u-1$ is nonzero for $u\ne0$. A field cannot contain such an element. Thus adjoining formal exponents gives an algebra carrying a Galois action. Adjoining the roots as scalars gives the splitting field itself. The degree bound $n<p$ does not remove this distinction.

## Prompt 5

**Zvi:** But we started at $\mathbb{F}_p=\mathbb{Z}_p$ So there are no other numbers except $0,1,\dots,p-1$. So the polynomial $x^{p+1}$ does not exist since $p+1=1$, so if we are starting at $\mathbb{Z}_{p}$, the natural numbers do not exist.

**ChatGPT:**

In $\mathbb F_p$ the sum of $p+1$ copies of one is indeed one. Try a different experiment. Put $p+1$ copies of the symbol $x$ side by side and multiply them. The polynomial ring keeps track of how many factors were multiplied, separately from how coefficients add. For example in $\mathbb F_3[x]$ we have $4x=x$ but $xxxx=x^4$. At $x=2$ the fourth power is $1$ while the first power is $2$.

There is also a distinction between expressions and observations. On $\mathbb F_p$, every input satisfies $a^p=a$, so $x^{p+1}$ and $x^2$ define the same function there. They remain different formal polynomials. On a larger field even that functional coincidence can disappear.

## Prompt 6

**Zvi:** But if I am a creature living in $\mathbb{Z}_{p}$ and I do not know the natural numbers, I will not be able to write $x^{p+1}$ since I do not have the number $p+1$!

**ChatGPT:**

Let us give your creature only a multiplication gate and a supply of wires, with no symbol for an integer outside its field. In the three-element world it can form $u=x\cdot x$ and then $v=u\cdot u$. We call the output $x^4$. The creature can build the circuit without naming four. But if it can only observe the output at the three possible inputs, the circuits for $v$ and $u$ are indistinguishable.

We can model that observational limit exactly by the quotient $\mathbb F_p[x]/(x^p-x)$. Every class has a representative of degree below $p$ by division. Two such representatives that agree everywhere have a difference with $p$ roots and degree below $p$, hence coincide. This describes what your creature can recover from every possible experiment on its own field. Remembering the circuit would give it extra information.

## Prompt 7

**Zvi:** I'd like to write $\|(a_1,\dots,a_n)\|_{p}^{p}$ using symmetric polynomials and Newton's identities.

**ChatGPT:**

Here $p$ plays a new role as the exponent of a norm. For a positive integer $p$, put $b_i=|a_i|$, let $e_j$ be the elementary symmetric functions of the $b_i$, and set $s_k=\sum_i b_i^k$. Then $\|a\|_p^p=s_p$. Newton's identities give $s_1=e_1$, $s_2=e_1^2-2e_2$ and $s_3=e_1^3-3e_1e_2+3e_3$. For $a=(-1,2,3)$ we get $e_1=6,e_2=11,e_3=6$, hence $s_3=216-198+18=36$, agreeing with $1+8+27$.

The absolute values matter for signed inputs and odd powers. For even integer $p$ and real entries we may use the $a_i$ directly. A general noninteger power already fails to be polynomial on the positive half-line in one variable.

## Prompt 8

**Zvi:** Can you write the final formula for $s_k$?

**ChatGPT:**

For $k\ge1$ put $e_j=0$ when $j>n$. The recurrence is
$$
s_k=\sum_{j=1}^{k-1}(-1)^{j-1}e_j s_{k-j}+(-1)^{k-1}k e_k.
$$
A direct formula, with $m=m_1+\cdots+m_n$, is
$$
s_k=\sum_{\sum_{j=1}^n j m_j=k}(-1)^{k-m}
\frac{k(m-1)!}{m_1!\cdots m_n!}\prod_{j=1}^n e_j^{m_j},
$$
where the sum runs over nonnegative integer multiplicities. To derive it, take the formal logarithm of $\prod_i(1-b_i t)=1-e_1t+e_2t^2-\cdots$. Its negative logarithm is $\sum_{k\ge1}s_k t^k/k$. Expanding the right side by the logarithm series and collecting equal monomials gives the factorials above. For $k=4$ you obtain $e_1^4-4e_1^2e_2+2e_2^2+4e_1e_3-4e_4$.

## Prompt 9

**Zvi:** I'd like to ask about the Newton inequalities for symmetric polynomials.

**ChatGPT:**

For nonnegative numbers $b_i$, normalize by the number of terms, $E_k=e_k/\binom nk$, with $E_0=1$. Newton's inequalities state $E_k^2\ge E_{k-1}E_{k+1}$ for $1\le k<n$. For example, at $k=1$ the gap is
$$
E_1^2-E_2=\frac{\sum_{i<j}(b_i-b_j)^2}{n^2(n-1)}.
$$
This exhibits exactly how unequal entries create a gap. For a general index, differentiate $\prod_i(1+b_it)$ exactly $k-1$ times. The resulting polynomial has only real roots by Rolle's theorem. For positive inputs its roots are negative, so after dividing by its constant term it factors as $\prod_\ell(1+c_\ell t)$ with positive $c_\ell$. The first two normalized coefficients are $E_k/E_{k-1}$ and $E_{k+1}/E_{k-1}$. Applying the displayed first-index inequality gives the general one. Zero inputs follow by continuity.

## Prompt 10

**Zvi:** I'd like to use log-concavity (unimodality) to get stronger inequalities, for example

$$

    E_k^4\geq E_{k+2}E_{k+1}E_{k-1}E_{k-2}

$$

**ChatGPT:**

Your inequality follows by pairing terms at equal distances from the center. For positive inputs let $r_j=E_j/E_{j-1}$. Newton's inequalities say that these ratios decrease weakly. Therefore
$$
\frac{E_{k+2}}{E_k}=r_{k+1}r_{k+2}\le r_{k-1}r_k=\frac{E_k}{E_{k-2}}.
$$
Multiply $E_{k+2}E_{k-2}\le E_k^2$ by the nearest-neighbor inequality to obtain your fourth-power bound for $2\le k\le n-2$. The same proof works for any collection of symmetric pairs within the index range. Allow zeros by a limit. Unimodality alone is weaker. The sequence $1,2,3,10,11$ increases throughout, yet its central fourth power is $81$ and the four surrounding terms multiply to $220$.

## Prompt 11

**Zvi:** I'd like to define a symmetric polynomial when the symmetric group is not $G=S_n$. For example, 
$$

    G=S_{n_1} \times S_{n_2}

$$

Note that in this case, the number of variables is

$$

    n=n_1+n_2

$$

**ChatGPT:**

Split the variables into $X=(x_1,\ldots,x_{n_1})$ and $Y=(y_1,\ldots,y_{n_2})$. Permit independent permutations inside each block. Then $e_1(X)-e_1(Y)$ is invariant, although exchanging an individual $x$ and $y$ generally changes it. The full invariant ring over a field $K$ is
$$
K[e_1(X),\ldots,e_{n_1}(X),e_1(Y),\ldots,e_{n_2}(Y)].
$$
First apply the symmetric polynomial theorem in $X$ with coefficients in $K[Y]$. Uniqueness implies each coefficient in that expansion must be invariant under permutations of $Y$. Apply the theorem again to those coefficients. Mixed terms are allowed, for instance $e_2(X)e_1(Y)$. The independent permutations tell you exactly what information about membership in a block survives.

## Prompt 12

**Zvi:** What is the equivalent of Vieta's formulas for two variables, and is it related to the symmetric polynomial of the group $ G=S_{n_1} \times S_{n_2}$?

**ChatGPT:**

For two separate lists of roots take $F(x,y)=\prod_i(x-\alpha_i)\prod_j(y-\beta_j)$. Multiplying the two Vieta expansions gives the coefficient of $x^{n_1-r}y^{n_2-s}$ as $(-1)^{r+s}e_r(\alpha)e_s(\beta)$. This is exactly the independent block symmetry of your preceding question.

If your data consist of paired points $(a_i,b_i)$, the symmetry changes. The polynomial $\prod_i(t-u a_i-v b_i)$ records the projected roots for every choice of $u,v$. For two points the coefficient of $uv$ in the constant term is $a_1b_2+a_2b_1$. Interchanging just the two $b$ coordinates can change it. Relabeling entire pairs preserves it. This distinction between two unordered lists and one unordered list of pairs determines which group acts.

## Prompt 13

**Zvi:** But this works only if the polynomial is separable. What happens to the Vieta's formula if the polynomial is general, especially when I am interested in the group structure?

**ChatGPT:**

In field theory, “separable” concerns repeated roots. Vieta's identities hold with multiplicities, including for $(t-a)^2$. I take your question here to concern a polynomial that cannot be separated into $f(x)g(y)$. Regard it as a polynomial in $y$ over $K(x)$, writing $F=\sum_{j=0}^d a_j(x)y^j$. In a splitting field its roots $y_i$ satisfy
$$
e_r(y_1,\ldots,y_d)=(-1)^r a_{d-r}(x)/a_d(x).
$$
At a particular $x$ these identities specialize whenever the leading coefficient stays nonzero. The field automorphisms fixing $K(x)$ permute the roots while preserving their algebraic relations. For $y^2=x$ over $\mathbb C(x)$ the two roots are exchanged by a sign change. They have sum zero and product $-x$. This gives a group and Vieta formulas even for a curve that does not split into separate coordinate factors.

## Prompt 14

**Zvi:** Let's assume that the polynomial $p(x,y)$ is not separable, so there is no Vieta's formula. However, the variety of the polynomial $p(x,y)$ is continuous, and we can talk about the differential forms of the variety. Now, does the differential form of the variety have the Vieta's formula? Does moving from the variety to the differential form of the variety fix the problem?

**ChatGPT:**

At a smooth point the equation $F_x\,dx+F_y\,dy=0$ describes the tangent direction. Where $F_y\ne0$, a branch satisfies $y'=-F_x/F_y$. On a region with distinct differentiable branches we can differentiate the Vieta identities themselves. For example,
$$
\sum_i y_i'(x)=-\frac{d}{dx}\left(\frac{a_{d-1}(x)}{a_d(x)}\right).
$$
For $y^2=x$ the slopes are opposite and sum to zero away from the branch point. But $y^2=x+c$ has the same differential relation $2y\,dy=dx$ for every $c$, whereas its root product is $-(x+c)$. Differentiation reveals how the branches move and loses the integration constant that specifies the original curve. An initial point restores it.

## Prompt 15

**Zvi:** Consider the following example.

$$

    x^2+y^2=1

$$

In this case, the analog of Vieta's formula is

$$

    \sin^2(x)+ \cos^2(x)=1

$$

The differential form of the circle is

$$

    \frac{\partial^2 f}{\partial x^2 }= -f

$$

and the characteristic polynomial of the differential equation is

$$

    x^2=-1

$$

and this polynomial does have Vieta's formula.

**ChatGPT:**

Let $t$ denote the angle and use $x=\cos t$, $y=\sin t$. The one-form obtained directly from the circle is $x\,dx+y\,dy=0$. Choosing the velocity $(x',y')=(-y,x)$ fixes a particular speed and orientation along that tangent line. Differentiating once more gives $x''=-x$ and $y''=-y$. Each coordinate therefore has characteristic equation $r^2+1=0$, with roots $i,-i$, sum zero and product one.

There are two useful pairs of roots here. A vertical cut at $x=c$ gives the two heights with sum zero and product $c^2-1$. The differential equation gives two frequencies with product one. Traversing the same circle twice as fast replaces the characteristic equation by $r^2+4=0$ and the frequency product by four. The geometric cut remains exactly the same.

## Prompt 16

**Zvi:** I disagree. Taking the differential form reduces the dimension of the problem from 2 to 1. This is a general technique since we describe the relationship between the roots $x$ and $y$, and therefore the differential equation reduces the dimension of the problem from 2 to 1. And now we are back to a standard Vieta's condition.

**ChatGPT:**

Your reduction to one parameter works locally. One regular equation in two coordinates leaves one degree of freedom, and the implicit function theorem tells us when $x$ itself can serve as that parameter. At a vertical tangent one can often switch to $y$. The extra step worth testing is whether the resulting scalar function satisfies a linear differential equation with constant coefficients.

For example, $xy=1$ gives the single function $y=1/x$ on $x>0$. Its derivatives are $(-1)^j j!/x^{j+1}$. If a finite constant linear combination vanished, multiplying through by the highest denominator would give a polynomial identity with distinct powers of $x$. Every coefficient would have to vanish. So dimension reduction succeeds here while the ordinary characteristic-polynomial method fails in this parameter. Choosing $x=e^t$ changes the situation completely, since then $y=e^{-t}$. Your proposal raises a precise further question about which parameter makes the motion linear.

## Prompt 17

**Zvi:** But I am talking about two-dimensional formulas, and in this case, the general form of the polynomial is

$$

    p(x,y)=\prod_{i=1}^{n_1}(x-\alpha_i)\prod_{j=1}^{n_2}(y-\beta_j)\prod_{k=1}^{n_3}(\gamma_{k}x-\gamma_{k}'y)

$$

**ChatGPT:**

For your family, assume $\gamma_k\ne0$, set $s_k=\gamma'_k/\gamma_k$ and put $C=\prod_k\gamma_k$. The oblique part becomes
$$
C\prod_k(x-s_k y)=C\sum_{h=0}^{n_3}(-1)^h e_h(s)x^{n_3-h}y^h.
$$
Multiplying by the vertical and horizontal factors, the triple $(r,j,h)$ contributes
$$
C(-1)^{r+j+h}e_r(\alpha)e_j(\beta)e_h(s)
x^{n_1-r+n_3-h}y^{n_2-j+h}.
$$
Sum the contributions with matching exponents. Reordering each of the three lists independently gives the symmetry $S_{n_1}\times S_{n_2}\times S_{n_3}$. A factor with $\gamma_k=0$ and nonzero $\gamma'_k$ can be absorbed as a horizontal factor at zero, with its scalar collected outside. The family describes unions of vertical lines, horizontal lines and lines through the origin. A line such as $x+y=1$ already lies beyond this particular factorization.

## Prompt 18

**Zvi:** Is there an analog for Vieta's formula in $r^2=-1$ in the case of Weierstrass elliptic functions?

**ChatGPT:**

For the Weierstrass function put $X=\wp(t)$ and $Y=\wp'(t)$. Its differential equation is $Y^2=4X^3-g_2X-g_3$. The analogue of the two characteristic roots can be sought among the three values of $X$ where $Y=0$. Call them $e_1,e_2,e_3$ here, using the conventional elliptic-function notation. Expanding $4(X-e_1)(X-e_2)(X-e_3)$ gives
$$
e_1+e_2+e_3=0,\quad e_1e_2+e_1e_3+e_2e_3=-g_2/4,\quad e_1e_2e_3=g_3/4.
$$
For $g_2=4,g_3=0$ the roots are $-1,0,1$, an immediate check on the signs. Differentiating also gives $X''=6X^2-g_2/2$. This equation is nonlinear, so the three roots describe the cubic's branch values in the $X$ coordinate. They do not play the role of exponential frequencies of a linear oscillator.

## Prompt 19

**Zvi:** What is the differential form of

$$

x^4+ y^4=1

$$

If we try to solve the differential 1-form, is there a polynomial in two variables?

**ChatGPT:**

Differentiating and dividing by four gives $x^3\,dx+y^3\,dy=0$. Wherever $y\ne0$, $dy/dx=-x^3/y^3$. Integrating the one-form recovers $x^4+y^4=C$, and the point $(1,0)$ fixes $C=1$. To traverse the curve without dividing by a coordinate, choose $x'=y^3$ and $y'=-x^3$. Substitution shows that the derivative of $x^4+y^4$ vanishes identically.

Your question also admits a polynomial in a coordinate and its velocity. Write $v=x'$. Since $v=y^3$, elimination gives $v^4=(1-x^4)^3$. On the first-quadrant arc starting at $(0,1)$ we have $t=\int_0^x(1-u^4)^{-3/4}\,du$. The polynomial relation is explicit even though recovering $x$ from elapsed time requires inverting an integral.

## Prompt 20

**Zvi:** So what is the Vieta's formula in this case?

**ChatGPT:**

Choose which quantities you want to regard as roots. At $x=c$ put $a^4=1-c^4$. The four complex heights are $a,-a,ia,-ia$. Their monic polynomial is $Y^4+c^4-1$, so the first three elementary symmetric sums vanish and the product is $c^4-1$. At $c=1$ all four coincide at zero. For the velocity polynomial from the previous answer the same three sums vanish, while the product is $-(1-c^4)^3$.

![Real quartic with a vertical cut at x equal to one half and the four associated roots in the complex height plane.](figures/quartic-fiber.svg)

*At $c=1/2$ the real curve shows two intersections. The complex plane supplies the other two roots. Their joint product is $-15/16$.*

One can also recover the circle analogy by setting $u=x^2$ and $v=y^2$. Then $u^2+v^2=1$. On the real curve only the first-quadrant arc occurs, and each interior point on it has four sign choices for $(x,y)$. Squaring simplifies the equation while identifying several original points.

## Prompt 21

**Zvi:** If we increase the dimension from 2 to 5, does it make the problem easy, i.e.,

$$

x_1^4+x_2^4+x_3^4+x_4^4+x_5^4=1

$$

**ChatGPT:**

The same squaring trick becomes more symmetric in five coordinates. Put $u_j=x_j^2$. The real image lies on the nonnegative part of the unit sphere in $\mathbb R^5$, and a point with all coordinates positive has $2^5=32$ lifts. The original hypersurface has four degrees of freedom, since its gradient cannot vanish on level one. A single scalar parameter now traces only a chosen path on it.

Vieta's calculation stays just as short. Fix $x_1,\ldots,x_4$ and set $S=\sum_{j=1}^4x_j^4$. The four complex possibilities for $x_5$ are roots of $T^4+S-1$, with first three elementary sums zero and product $S-1$. There are two real choices for $S<1$, one for $S=1$, and none for $S>1$. For a group-theoretic description, independent sign changes and coordinate permutations act together as $(\mathbb Z/2\mathbb Z)^5\rtimes S_5$. Their polynomial invariants over the reals are symmetric polynomials in the five squares, since sign invariance forces each exponent to be even. In this language your constraint is precisely $e_1(u)^2-2e_2(u)=1$, bringing us back to Newton's identities.

[Dialogue index](README.md)
