# Roots of Quadratic Polynomials

*Approximation — Roots of Quadratic Polynomials*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I'd like to understand what $\sqrt{2}$ is.

**ChatGPT:**

Draw a square of side one and cut it along a diagonal. Four copies of one of the resulting triangles make a square whose sides are the original diagonals. Its area is $4\cdot\tfrac12=2$. The length of that diagonal is the positive number we call $\sqrt2$. We can specify it exactly even though no fraction equals it. Indeed, if $p/q$ in lowest terms squared to two, $p^2=2q^2$ would make $p$ even. Substituting $p=2r$ would make $q$ even too, contradicting lowest terms. The geometric construction gives us the length. Your next question asks how to compute it using only fractions.

## Prompt 2

**Zvi:** I am interested in the computational issue of $\sqrt{2}$. I'd like to interpret the formula that you presented as a two-step algorithm. The idea is to approximate the square whose area of the square is 2 and the perimeter is $4 \sqrt{2}$ by a sequence of rectangles which have the area of 2 and in each step the length of the rectangles becomes closer to $\sqrt{2}$. Can you develop this idea?

**ChatGPT:**

Start at $(a,b)=(2,1)$. Average the two side lengths to get $a'=(a+b)/2$. Now *restore the area* by setting $b'=2/a'$. The first rectangles have sides
$$
(2,1),\quad (3/2,4/3),\quad (17/12,24/17),\quad (577/408,816/577).
$$
Every pair brackets the answer because its product is two. The arithmetic mean is at least the geometric mean, so after each update $a'\ge\sqrt2\ge b'$. Moreover $a'-b'=(a-b)^2/[2(a+b)]$. The width of your bracket is squared at each step and divided by a positive length. The perimeter falls too, since $2(a'+b')\le4a'=2(a+b)$, with equality only for a square. This gives a stopping test involving only rational arithmetic. Stop when the difference of the sides is below the desired absolute error.

![Three rectangles with area two, shown to the same scale as a dashed square of side square root of two.](figures/rectangle-root.svg)

*The area stays fixed. The gap between the two side lengths drops from one to $1/6$ and then to $1/204$.*

## Prompt 3

**Zvi:** So the product of two numbers (for example, $a\times b$) is the area of a rectangle with sides $a$ and $b$. And finding the square root of a number translates, in geometric language, into finding a square whose area is $x$ and whose perimeter is $4\sqrt{x}$. We will try to translate the search for the square root of a number into an algorithm that looks for such a square. The idea is to start with a rectangle with sides $x$ and $y=1$. Notice that the area of the rectangle is $x$ and its perimeter is $2 (x + 1)$. We now try to make the rectangle a bit more square by changing the lengths of its sides as follows:

$$


    x\leftarrow \frac{1+x}{2},\qquad
    y\leftarrow \frac{2x}{1+x}.

$$

Let us call these two transformations $\mathit{myroot}(x,y)$.
Note that the product of the new sides is

$$

    x \times y= \frac{1+x}{2} \times \frac{2x}{1+x}=x

$$

So the area of the rectangle after applying the displayed rescaling rule remains $x$, and the sides become more nearly equal, so the process converges to $\sqrt{x}$.
Now we may compose $\mathit{myroot}$ with itself, i.e.,

$$

    \mathit{myroot}^{2}(x,y)=\mathit{myroot}(\mathit{myroot}(x,y)).

$$

In general, we can define the $n$th power of $\mathit{myroot}$ by induction:

$$

\mathit{myroot}^{n+1}(x,y)=\mathit{myroot}(\mathit{myroot}^{n}(x,y)).

$$

We can then define

$$

    \sqrt{x}=\lim_{n\rightarrow \infty} \mathit{myroot}^{n}(x,1).

$$

Using this definition, can you solve the quadratic equation

$$

    x^2 + b x +c =0

$$

You may assume that both roots are real.

**ChatGPT:**

To compose your operation, we need a rule that accepts the **current** two sides. Write
$$
\mathit{myroot}(a,b)=\left(\frac{a+b}{2},\frac{2ab}{a+b}\right).
$$
On input $(x,1)$ this is exactly your first step. On subsequent steps both entries change. The product stays $ab$, and the limit is a pair of equal sides. Let $R(A)$ denote the limiting first coordinate starting from $(A,1)$ for $A>0$, and set $R(0)=0$.

For a quadratic with real roots, the midpoint of the roots is $h=-b/2$ since their sum is $-b$. Write them as $h-d,h+d$. Their product $c=h^2-d^2$ tells us which area to use. Start the rectangles at $(h^2-c,1)$ and take $d=R(h^2-c)$. At every step the two side lengths bound the distance of either root from the midpoint. When the area is zero the two roots coincide at $h$.

## Prompt 4

**Zvi:** No! I don't want you to use the famous quadratic formula. I want you to develop this formula using the idea above. The idea is to shift the parabola so that it is symmetric about the vertical axis, i.e., to cancel the linear term of

$$

    x^2 + b x +c

$$

and transform the equation to

$$

    z^2=\frac{b^2}{4}-c

$$

**ChatGPT:**

Let's find the symmetry axis directly from the graph, without assuming we know anything about its roots. Translate by writing $x=h+z$. The height becomes
$$
z^2+(2h+b)z+h^2+bh+c.
$$
Equal heights at $z$ and $-z$ require $2h+b=0$. Choosing $h=-b/2$ leaves $z^2+c-b^2/4$. The vertical distance from the vertex to the horizontal axis is therefore the area $A=b^2/4-c$ when the vertex is on or below the axis. The horizontal distance from the vertex to either crossing is the side of the square of area $A$.

For example, $x^2-6x+7$ becomes $z^2-2$ after moving the origin to three. The first improved rectangle brackets the positive distance between $4/3$ and $3/2$. Thus the left crossing lies in $[3/2,5/3]$ and the right one in $[13/3,9/2]$.

## Prompt 5

**Zvi:** Can you now replace the notation

$$

    \lim_{n\rightarrow \infty } \mathit{myroot}^{n}(x,1)

$$

to get the famous quadratic formula?

**ChatGPT:**

The limit of the first coordinate is $\sqrt A$, since both sides approach the same nonnegative number and their product is $A$. Undo the translation and use both signs of the distance:
$$
x=-\frac b2\pm\sqrt{\frac{b^2}{4}-c}
=\frac{-b\pm\sqrt{b^2-4c}}2.
$$
For $ax^2+bx+c=0$ with $a\ne0$, divide by $a$ first. The distance is $\sqrt{b^2-4ac}/(2|a|)$. Since we take both signs, the unordered pair can be written $(-b\pm\sqrt{b^2-4ac})/(2a)$ even when $a<0$. The two signs coincide if the discriminant is zero.

## Prompt 6

**Zvi:** Can you develop the continued fraction of $\sqrt{2}$ in our context?

**ChatGPT:**

Set $u=\sqrt2-1$. Removing a unit square from a rectangle of sides $\sqrt2$ and one leaves a strip of width $u$. Its long-to-short ratio is $1/u=\sqrt2+1=2+u$. Removing two squares from the rescaled strip therefore returns exactly the same remainder. This gives $\sqrt2=[1;\overline{2}]$ with convergents $1,3/2,7/5,17/12,41/29,\ldots$.

Your averaging algorithm visits a special subsequence. If the upper side is $p/q$, its next value is $(p^2+2q^2)/(2pq)$. These are the two coefficients in $(p+q\sqrt2)^2$. Starting at $3/2$, successive squarings of $(1+\sqrt2)^2$ give $17/12$ and $577/408$. The rectangle algorithm effectively doubles the exponent at each step.

## Prompt 7

**Zvi:** Can you generalize the continued fraction to general quadratic roots?

**ChatGPT:**

For a real irrational root $\alpha$, take its integer part $a_0=\lfloor\alpha\rfloor$, replace the remaining fraction by its reciprocal, and repeat. For a quadratic irrational over the rationals the sequence eventually repeats by Lagrange's theorem. Rational roots terminate. For example the positive root of $x^2-3x-1=0$ satisfies $x=3+1/x$ and lies between three and four. Its continued fraction is $[3;\overline3]$.

The converse explains the role of quadratics. Each digit acts on a tail by $t\mapsto a+1/t$. One whole period composes to $(At+B)/(Ct+D)$. A repeating tail must satisfy $Ct^2+(D-A)t-B=0$. The finite prefix acts by another fractional linear map, preserving quadratic irrationality. The rational-coefficient hypothesis matters because arbitrary real coefficients could encode any desired root.

## Prompt 8

**Zvi:** I'd like to understand how continued fractions of complex roots behave.

**ChatGPT:**

A sequence of finite real convergents can only have a real finite limit. For complex limits one may instead choose Gaussian integer digits, rounding the real and imaginary parts and taking the reciprocal of the complex remainder. The rounding rule, including ties, is then part of the definition. For a concrete convergent example take the repeated digit $3i$. Starting from $3i$, iteration of $z\mapsto3i+1/z$ keeps $z=iy$ with $y\ge2$. The real update $y\mapsto3-1/y$ has derivative at most $1/4$ there, so it converges to $(3+\sqrt5)/2$. The complex limit is $i(3+\sqrt5)/2$. A periodic expression by itself still needs a convergence argument.

## Prompt 9

**Zvi:** Can you develop the continuous fraction of $i \sqrt{2}$, without using $i$? Try to solve the equation

$$

    x^2=-2

$$

**ChatGPT:**

Write the equation as $x=-2/x$. Formal substitution gives a nested fraction with numerator $-2$ at every level and all partial denominators zero. To specify finite approximants, close the tail with a real $t\ne0$ and apply $T(t)=-2/t$. With tail one the successive values are $1,-2,1,-2,\ldots$. The fixed-point equation is correct, but these approximants do not select a root.

There is a real representation that works exactly. Use the matrix with rows $(0,-2)$ and $(1,0)$. Its square is $-2I$, so it realizes the requested algebraic relation using real entries. Multiplication on coordinate pairs sends $(a,b)$ to $(-2b,a)$. This enlarges the space where the answer lives while retaining real arithmetic.

## Prompt 10

**Zvi:** Great, but now I think the continuous fraction does not converge?

**ChatGPT:**

Correct. For any nonzero real tail, $T(T(t))=t$. The even approximants are all $t$ and the odd ones are all $-2/t$. These subsequences could meet only if $t^2=-2$. An unmodified truncation ending in a zero denominator also runs into division by zero. On the extended real line zero and infinity exchange places. This example has an exact two-cycle. It supplies no ordinary convergent expansion of a complex number from real truncations.

## Prompt 11

**Zvi:** So, if we restrict ourselves to real numbers and try to express imaginary numbers through them, the continued fraction does not converge but instead spirals around. So when we see a spiraling continued fraction, does it indicate an imaginary number?

**ChatGPT:**

Oscillation alone is inconclusive. The update $t\mapsto1/t$ alternates between two and one half from the seed two, yet has the real fixed points $1$ and $-1$. Even the ordinary convergents of $\sqrt2$ alternate above and below their limit.

For a real fractional linear map $T(t)=(at+b)/(ct+d)$ with nonzero determinant and $c\ne0$, a decisive test is the discriminant $(a-d)^2+4bc$ of its fixed-point quadratic. A negative value means two conjugate nonreal fixed points. Geometrically the action on the real projective line is then conjugate to a rotation. Its orbit can be periodic or dense depending on the rotation angle. For $-2/t$ the discriminant is $-8$ and the projective orbit repeats after two steps. A spiral would require specifying a plane and how the plotted points encode the real iterates.

## Prompt 12

**Zvi:** I'd like to express the operation below using the same geometric idea, but with volume, area, and length instead of only area and length:

$$

    \sqrt[3]{x}

$$

**ChatGPT:**

Take a box with square base of side $a$ and height $h=x/a^2$, so its volume is $x>0$. Average the three edges and restore volume by
$$
a'=\frac{2a+h}{3},\qquad h'=\frac{x}{(a')^2}.
$$
Start with $a=1,h=x$. The base has area $a^2$, and the surface area is $2a^2+4x/a$. Differentiating this expression shows its unique minimum occurs when $a^3=x$, precisely the cube. After one step the arithmetic–geometric mean inequality puts $a'$ above or at the target $r=\sqrt[3]x$. From then on the base side decreases toward $r$ and the height increases toward it. In fact $a'-r=(a-r)^2(2a+r)/(3a^2)$, proving quadratic convergence near the cube. For volume two the first two updated base sides are $4/3$ and $91/72$.

## Prompt 13

**Zvi:** It is well known that quadratic irrationals have periodic continued fractions. I'd like to extend the concept of a continued fraction to a two-dimensional continued fraction in such a way that cube roots have periodic two-dimensional continued fractions. Can you do that?

**ChatGPT:**

We can build a periodic two-coordinate representation for every positive integer $n$ by allowing a repeated matrix as the digit. Let $r=\\sqrt[3]{n}$ and act on homogeneous coordinates $(1,u,v)$ by the matrix with rows $(1,1,0),(0,1,1),(n,0,1)$. Divide by the new first coordinate. The resulting pair is
$$
T_n(u,v)=\\left(\\frac{u+v}{1+u},\\frac{n+v}{1+u}\\right).
$$
The fixed-point equations give $v=u^2$ and $uv=n$. Repeating this one matrix converges from positive coordinates because its square is strictly positive and its dominant eigenvector is $(1,r,r^2)$. Equivalently its eigenvalues are $1+r,1+r\\omega,1+r\\omega^2$ for a primitive cube root of unity $\\omega$, with the first strictly largest in modulus.

This construction puts $n$ into the digit itself. A more demanding question asks whether an algorithm extracting integer pairs from the number spontaneously repeats. For the cube root of two we can prove this for a particular Jacobi–Perron convention.

## Prompt 14

**Zvi:** Can you develop a two-dimensional continued fraction of the number $\sqrt[3]{2}$?

**ChatGPT:**

Let $r=\\sqrt[3]2$. Start with $(X,Y)=(r^2,r)$ and record the pair $(a,b)=(\\lfloor X\\rfloor,\\lfloor Y\\rfloor)$. Move to
$$
(X',Y')=\\left(\\frac1{Y-b},\\frac{X-a}{Y-b}\\right).
$$
Solving backward gives $X=a+Y'/X'$ and $Y=b+1/X'$. These nested quotients make the rule a two-dimensional continued fraction.

The first digit is $(1,1)$. Since $(r-1)(r^2+r+1)=1$, the next state is $(r^2+r+1,r+1)$, giving $(3,2)$. The second update gives $(r^2+r+1,r+2)$, because $(r^2+r-2)/(r-1)=r+2$. Numerically this state is approximately $(3.8473221,3.2599210)$. Its digit is $(3,3)$.

## Prompt 15

**Zvi:** Can you explain exactly what the period of the two-dimensional continued fraction of the number $\sqrt[3]{2}$ is?

**ChatGPT:**

The preperiod has length two and the minimal period has length one **in pairs**. The digit stream is $(1,1),(3,2),\\overline{(3,3)}$. Here is the proof that a displayed repetition persists. From the last state in the previous answer, subtract $(3,3)$ to get $(r^2+r-2,r-1)$. These are exactly the remainders obtained one step earlier. Thus the next state is again $(r^2+r+1,r+2)$. The two preceding digits differ from the repeating digit, so the preperiod cannot be shortened.

One can also check convergence of finite backward expansions. The inverse step for $(3,3)$ sends $(X,Y)$ to $(3+Y/X,3+1/X)$. In homogeneous coordinates $(X,Y,1)$ it has matrix rows $(3,1,0),(3,0,1),(1,0,0)$. Its third power is strictly positive. Iteration from a positive tail therefore approaches the unique positive projective fixed point. Undoing the first two digits returns $(r^2,r)$. Other coordinate conventions can give different digit sequences.

## Prompt 16

**Zvi:** Can you write a program in Wolfram Mathematica that takes numbers $n,m$ and computes the period of the two-dimensional continued fraction of the root of $x^3=n$, using an $m$-step approximation?

**ChatGPT:**

Use exact algebraic numbers and test repetition of the full state before taking the next digit. The bound $m$ limits the number of digit pairs computed. A repeated state certifies a cycle, while reaching the bound alone gives no proof of aperiodicity.

```wolfram
ClearAll[TwoDContinuedFractionPeriod];
TwoDContinuedFractionPeriod[n_Integer?Positive, m_Integer?Positive] :=
 Module[{r = Surd[n, 3], state, digits = {}, states = {},
   pair, rem, hit, start, status = "Step limit", period = {},
   prefix = Missing["Undetermined"]},
  state = RootReduce /@ {r^2, r};
  Do[
   hit = FirstPosition[states, state, Missing["New"], {1}];
   If[ListQ[hit],
    start = First[hit];
    prefix = start - 1;
    period = Drop[digits, prefix];
    status = "Certified cycle";
    Break[]];
   If[j == m, Break[]];
   AppendTo[states, state];
   pair = Floor /@ state;
   AppendTo[digits, pair];
   rem = RootReduce /@ (state - pair);
   If[Last[rem] == 0, status = "Zero denominator"; Break[]];
   state = RootReduce /@ {1/Last[rem], First[rem]/Last[rem]},
   {j, 0, m}];
  <|"Digits" -> digits, "PreperiodLength" -> prefix,
    "Period" -> period, "Status" -> status|>
 ]
TwoDContinuedFractionPeriod[2, 100]
```

For two the stored digits are {{1,1},{3,2},{3,3}} and the period is {{3,3}}. With a bound of two there is insufficient evidence to certify that cycle. For eight the starting pair is integral and the first denominator vanishes, which ends this rule exactly.

## Prompt 17

**Zvi:** At some point I get a single number instead of two numbers; see the following output:

```wolfram
In[195]:= TwoDContinuedFractionPeriod[2, 100] Out[195]= <|"Digits" -> {{1, 1}, {3, 2}, {1, 0}, {5, 1}, {1, 1}, {1, 0}, {4, 1}, {1, 1}, {1, 0}, {8, 0}, {1, 0}, {14, 2}, {1, 0}, {10, 5}, {2, 2}, {1, 0}, {4, 2}, {12, 0}, {2, 1}, {3, 3}, {2, 0}, {1, 0}, {3, 2}, {4, 1}, {1, 1}, {1, 0}, {2, 0}, {14, 1}, {3, 2}, {12, 4}, {1, 0}, {15, 5}, {3, 3}, {1, 0}, {4, 2}, {534, 458}, {1, 0}, {1, 0}, {5, 1}, {1, 1}, {1, 0}, {121, 18}, {1, 1}, {2, 0}, {2, 1}, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4}, "PreperiodLength" -> 100, "Period" -> {}|
```

**ChatGPT:**

The first two pairs in your output agree with this convention. The **third** pair already differs. This is earlier than the change from pairs to scalar fours, so the first diagnostic is to compare the update equations and the order of the coordinates. In this convention both coordinates must be updated simultaneously from the same two old remainders. The original output alone cannot tell us which line of the earlier code produced the scalar.

To locate the first malformed entry in an existing result called `out`, evaluate
```wolfram
FirstPosition[out["Digits"], Except[{_Integer, _Integer}],
  Missing["AllPairs"], {1}, Heads -> False]
```
In the displayed list the first scalar is at position 46. If you still have the earlier loop, put `If[!MatchQ[pair, {_Integer, _Integer}], Print[{j, state, pair}]; Abort[]]` just before saving the digit. This distinguishes a malformed state from a later formatting problem. Small remainders can magnify numerical errors, which is why the replacement uses exact arithmetic. A run of scalar fours supplies no evidence of a period in an algorithm whose digits must be pairs.

[Dialogue index](README.md)
