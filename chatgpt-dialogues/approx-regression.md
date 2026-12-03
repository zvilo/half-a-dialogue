# Regression

*Approximation — Regression*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Who was the first to use regression?

**ChatGPT:**

Francis Galton used the term *regression* in studying how children's heights relate to their parents' heights. In his 1886 paper on hereditary stature, groups of unusually tall parents tended to have children whose average height was closer to the population average. The same tendency worked in the other direction for unusually short parents. It is a statement about averages within groups. It makes no prediction that every particular child must be closer to the mean.

If the question is who first fitted a curve to noisy observations, we need to go further back. The answer depends on how the observer measured a bad fit.

## Prompt 2

**Zvi:** I am not talking about the name; I am talking about finding the best geometric curve, such as a line, that fits the data points of the experiment in the best way.

**ChatGPT:**

Consider three measurements $(0,0),(1,2),(2,0)$. A parabola passes through all three. If the experiment calls for a line, no line hits them all. Minimizing the sum of squared vertical errors selects the horizontal line $y=2/3$. Minimizing the sum of absolute vertical errors selects $y=0$. Thus the phrase “best geometric curve” specifies two decisions, the family of curves and the price assigned to each error.

For the precise least-squares criterion, Adrien-Marie Legendre published the method in 1805 in work on cometary orbits. Carl Friedrich Gauss published his treatment in 1809 and claimed earlier use. Fitting observations by other rules predates both publications. The history of fitting in general has no comparably simple priority date. If both coordinates carry measurement error, even the direction in which distances are measured becomes a modeling choice.

## Prompt 3

**Zvi:** Was Isaac Newton somehow related to this idea?

**ChatGPT:**

Yes. Your manuscript's bibliography points to an especially relevant example, Newton's analysis of equinox observations attributed to Hipparchus. Imagine labeling each observed equinox by a year number $k$. A model $t_k=t_0+kT+\varepsilon_k$ describes its date by an epoch and a year length. Reconciling several imperfect observations amounts to estimating an intercept and a slope. That is a modern way to see the fitting problem Newton faced. Attributing the modern least-squares objective to him would require separate evidence.

Newton also developed interpolation. For distinct inputs the Newton polynomial starts with $P(x)=y_0+[x_0,x_1]f\,(x-x_0)+[x_0,x_1,x_2]f\,(x-x_0)(x-x_1)+\cdots$, where brackets denote divided differences. Each new term preserves the values at previous nodes. That construction solves the exact-data problem. The historical discussion cited in your chapter is Belenkiy and Vila Echagüe, *Groping Toward Linear Regression Analysis: Newton's Analysis of Hipparchus' Equinox Observations*.

## Prompt 4

**Zvi:** The formula you wrote for $P(x)$ is known as the Taylor series. Do you claim that it appears in Newton's work?

**ChatGPT:**

The distinction is easiest to see in the quadratic term. Newton interpolation at three distinct nodes uses a divided difference multiplying $(x-x_0)(x-x_1)$. Taylor's quadratic term at a single point $a$ is $f''(a)(x-a)^2/2$. As the three nodes coalesce at $a$, the divided difference tends to $f''(a)/2$ for a twice continuously differentiable function. That limiting process explains the resemblance.

Newton worked extensively with infinite series. Brook Taylor published the general expansion associated with his name in 1715. I would distinguish the mathematical connection just derived from a claim that Newton printed the modern derivative formula in that form. Even today, matching derivatives through a finite order gives a Taylor polynomial. Equality to the infinite series additionally requires the remainder to tend to zero.

## Prompt 5

**Zvi:** Did Galton derive the famous formula for regression?

**ChatGPT:**

Galton established the empirical regression phenomenon and studied its relationship to correlation. The least-squares formula was already implicit in the earlier fitting method. To see how the two traditions meet, minimize $\sum_i(y_i-ax_i-b)^2$. Differentiation with respect to $b$ gives $b=\bar y-a\bar x$. Substitution and differentiation with respect to $a$ give
$$
a=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}
=r\frac{s_y}{s_x}.
$$
The correlation expression assumes both sample spreads are positive and use the same normalization. On standardized axes the fitted line is simply $\widehat z_y=r z_x$. If $r=0.6$, a group two standard deviations above the mean on the predictor has a fitted response 1.2 standard deviations above its mean. That is the connection to Galton's observation.

## Prompt 6

**Zvi:** Suppose that I have a set of $n$ points in the plane

$$

    P=\{(x_1,y_1),\dots,(x_n,y_n)\}\subset \mathbb{R}^2.

$$

I wish to find the linear function

$$

         y=a x+b
     
$$

that minimizes the $L_2$ norm subject to all the points lying above the line $ax +b$, i.e., for all $i=1,\dots,n,$

$$

         y_i\geq a x_i +b
     
$$
 Can you find a formula or an algorithm that solves that problem?

**ChatGPT:**

I will take the norm of the vector of **vertical residuals**. Squaring it preserves the minimizer. For a fixed slope $a$ define $u_i=y_i-a x_i$. Feasibility requires $b\le\min_i u_i$. The unconstrained best intercept is the mean of the $u_i$, which is always at least their minimum. Consequently the optimal feasible intercept is exactly
$$
b(a)=\min_i(y_i-a x_i).
$$
At least one point must touch the fitted line. To make this an algorithm, try each point $j$ as a contact. The line becomes $y=y_j+a(x-x_j)$. Every observation with $x_i>x_j$ gives the upper bound $a\le(y_i-y_j)/(x_i-x_j)$, and each with $x_i<x_j$ gives a lower bound by the same ratio. An equal abscissa requires $y_i\ge y_j$. Discard an empty feasible interval. Otherwise clamp
$$
a_j^*=\frac{\sum_i(x_i-x_j)(y_i-y_j)}{\sum_i(x_i-x_j)^2}
$$
to that interval. Evaluate the squared residual sum and retain the best candidate. These cases exhaust the optimum because a contact is guaranteed. If all abscissas agree, any line taking value $\min_i y_i$ there is optimal.

For our three points, feasibility at both endpoints forces the midpoint of the line to lie at or below zero. The middle observation alone therefore contributes at least four units of squared error. The horizontal line at zero attains four.

## Prompt 7

**Zvi:** What is the time complexity of the algorithm?

**ChatGPT:**

The contact algorithm makes $n$ passes over $n$ observations and hence takes $O(n^2)$ arithmetic operations with constant auxiliary storage if the data can be reread. A faster version sorts by $x$ and constructs the lower convex hull. Only hull vertices need serve as contacts. At a vertex, slopes between the incoming and outgoing hull edges give exactly the supporting lines from below. At either endpoint one bound is infinite.

Precompute the sums of $x_i,y_i,x_i^2,x_i y_i,y_i^2$. Expanding the numerator, denominator and squared error then costs constant time per vertex. Sorting costs $O(n\log n)$, and a stack constructs the hull in linear time because each point enters once and leaves at most once. Retain the lowest point at each repeated abscissa for building the hull, but include every measurement in the sums. This distinction keeps repeated observations correctly weighted.

## Prompt 8

**Zvi:** Do you know what a continuous piecewise linear function is?

**ChatGPT:**

Yes. On each interval the graph is a straight line, and the neighboring formulas agree where they meet. A convenient representation with one joining point $t$ is
$$
f(x)=b+ax+d\max(0,x-t).
$$
The left slope is $a$ and the right slope is $a+d$. Both expressions give $b+at$ at the join. For $t=1,a=2,b=0,d=-4$ we obtain a tent through the three observations. This example already suggests that adding one join can reduce the one-sided squared error from four to zero.

![The same three observations with the ordinary least-squares line, a lower supporting line and an exact two-segment fit.](figures/regression-lower-fit.svg)

*The dashed line minimizes unconstrained squared error but crosses above the endpoint observations. The lower line and the tent both satisfy the inequality at every observation.*

## Prompt 9

**Zvi:** I wish to find the continuous 2-piecewise linear function $f(x)$
that minimizes the $L_2$ norm subject to all the points lying above the graph of $f$, i.e., for all $i=1,\dots,n,$

$$

         y_i\geq f(x_i).
     
$$
 Can you find a formula or an algorithm that solves that problem?

**ChatGPT:**

With a known join $t$, the preceding formula is linear in three parameters, so the constrained least-squares problem is a convex quadratic program. With an unknown join we can still solve the problem globally by considering gaps between successive distinct sorted abscissas.

For a gap $[u,v]$ introduce two lines $L(x)=ax+b$ and $R(x)=cx+d$. Assign all observations with $x_i\le u$ to $L$ and those with $x_i\ge v$ to $R$. Impose the appropriate upper bounds $L(x_i)\le y_i$ or $R(x_i)\le y_i$ and minimize the sum of squared residuals on the assigned sides. To guarantee a meeting in the gap, solve once with $L(u)\le R(u)$ and $L(v)\ge R(v)$, then once with both inequalities reversed. Each problem has four variables and linear constraints. The sign test is exact because the difference is affine. Recover $t=(d-b)/(a-c)$ for unequal slopes. Equal feasible slopes force identical lines, so any join in the gap works.

Take the best solution over both orientations and all gaps. This covers joins at observations too. A join outside the data range reduces to one observed line, included by allowing identical pieces. With only one distinct input use the minimum height there. This formulation permits a straight line as a degenerate two-piece fit.

## Prompt 10

**Zvi:** Suppose I have a list $l=\{x_1,\dots,x_n\}$ of $n$ i.i.d. samples from a normal distribution $N(\mu,\sigma)$. I'd like to find the best $\mu,\sigma$. How can I do it?

**ChatGPT:**

Take $\sigma$ to be the standard deviation. Under independent normal sampling the log likelihood, up to an additive constant, is $-n\log\sigma-\sum_i(x_i-\mu)^2/(2\sigma^2)$. For fixed $\sigma$, centering at the sample mean minimizes the sum of squares. Substituting that mean and differentiating in $\sigma$ gives
$$
\widehat\mu=\bar x,\qquad \widehat\sigma^2=\frac1n\sum_i(x_i-\bar x)^2.
$$
This is maximum likelihood. If the goal is an unbiased estimate of the variance, use $n-1$ in the denominator for $n>1$. The square root of that estimate need not be unbiased for the standard deviation. When every observation is identical, the likelihood grows without bound as $\sigma$ approaches zero at the observed mean. There is then no maximizing positive scale.

## Prompt 11

**Zvi:** Suppose I'd like to use the same idea as regression and find the best curve among all the cumulative distribution functions of normal distributions, $f(\mu,\sigma,x)=\mathrm{CDF}_{N(\mu,\sigma)}(x)$.

**ChatGPT:**

Sort the observations as $z_1\le\cdots\le z_n$. For distinct observations the empirical CDF at $z_i$ is $i/n$. One direct regression criterion is
$$
S(\mu,\sigma)=\sum_{i=1}^n\left[\Phi((z_i-\mu)/\sigma)-i/n\right]^2,\qquad \sigma>0,
$$
where $\Phi$ is the standard normal CDF. These targets come entirely from ranks. Their errors are dependent because the same sample produces the whole staircase. The formula still defines a legitimate minimum-distance fit.

There are choices even within CDF fitting. An integral of squared error against the fitted distribution leads to the Cramér–von Mises statistic, with plotting positions $(i-1/2)/n$ and an additional constant. Using the largest discrepancy instead leads to a useful optimization method. These criteria put different weights on departures from the model.

## Prompt 12

**Zvi:** Can you formalize this problem as a convex program and solve it using convex programming tools?

**ChatGPT:**

Put $\alpha=1/\sigma>0$ and $\beta=-\mu/\sigma$, so the predicted value is $\Phi(\alpha z_i+\beta)$. For the original squared CDF errors, the nonlinear CDF prevents a general convex formulation by this substitution. There is an exact convex **feasibility** test for a prescribed maximum error $\epsilon$. With targets $u_i=i/n$, require
$$
\Phi^{-1}(\max(0,u_i-\epsilon))\le\alpha z_i+\beta\le
\Phi^{-1}(\min(1,u_i+\epsilon)).
$$
Drop a lower endpoint of $-\infty$ or an upper endpoint of $+\infty$. A lower probability of one is impossible at finite parameters. Test these strips by linear programming and bisect on $\epsilon$. Recover $\sigma=1/\alpha$ and $\mu=-\beta/\alpha$ from a feasible pair. To enforce strict positivity exactly, maximize $\alpha$ subject to the strips and $\alpha\ge0$, accepting a positive optimum or an unbounded objective.

A different convex option is least squares on transformed quantiles $\Phi^{-1}((i-1/2)/n)$ against $z_i$. It gives more influence to a small probability discrepancy in the tails. Its objective differs from squared error on the original CDF scale.

## Prompt 13

**Zvi:** Is it a quasi-convex problem?

**ChatGPT:**

The maximum absolute error is quasiconvex in $(\alpha,\beta)$ because every sublevel set is the intersection of the strips just derived. The squared-error sum can fail even quasiconvexity. Take $z_1=0,z_2=1$ and targets $1/2,1$. In these coordinates the scores at the observations are $\beta,\alpha+\beta$. Here are three evaluations.

| $(\alpha,\beta)$ | Scores | Squared-error sum |
|---|---|---:|
| $(7,-5)$ | $(-5,2)$ | 0.250517 |
| $(2,-1)$ | $(-1,1)$ | 0.141688 |
| $(4.5,-3)$ | $(-3,1.5)$ | 0.253115 |

The third parameter pair is the midpoint of the first two. At threshold $0.252$ both endpoints qualify but their midpoint fails. That is a direct failure of convexity of a sublevel set. The same failure holds in $(\mu,\sigma)$ because the parameter transformation carries a line segment onto a line segment with a change of speed, as follows by dividing the affine numerator coordinates by the same positive scale.

## Prompt 14

**Zvi:** I don't understand where $y_i$ comes from. You can assume that we sort the points in $l$. Denote the sorted list by $\{z_1,\dots,z_n\}$ and the empirical cumulative points by

$$

     p_i=(z_i,i/n)
     
$$

**ChatGPT:**

Exactly. Your $p_i=(z_i,i/n)$ supplies both coordinates. Any $y_i$ I used for a target is simply $i/n$. For example, sorting $4,1,2$ gives the three points $(1,1/3),(2,2/3),(4,1)$. With ties, your rank list can contain several heights at one abscissa. The right-continuous empirical CDF there is the largest of those heights.

There is a subtle distinction for the maximum error. To measure it over the **entire staircase**, a continuous fitted CDF must be compared to both sides of each jump. At sorted observation $z_i$ require
$$
i/n-\epsilon\le\Phi(\alpha z_i+\beta)\le(i-1)/n+\epsilon.
$$
The strongest bounds at a repeated value automatically capture its total jump. Monotonicity between observations makes these tests sufficient on the whole real line. They imply a minimum discrepancy of at least $1/(2n)$ for distinct observations. Your right-endpoint criterion alone has no such general lower bound.

## Prompt 15

**Zvi:** What is the time complexity of solving this optimization?

**ChatGPT:**

In the usual arithmetic model sorting takes $O(n\log n)$ time. At each trial error there are at most $2n$ linear inequalities in two unknowns, plus the sign constraint. A fixed-dimensional linear programming algorithm can decide feasibility in linear expected time. Bisection of the initial bracket $[0,1]$ to additive error $\delta$ takes $\lceil\log_2(1/\delta)\rceil$ tests for $0<\delta<1$. Thus the minimax computation costs $O(n\log n+n\log(1/\delta))$ expected operations, counting a normal quantile evaluation as one operation. A generic solver may have different running time. Tight tolerances near probability zero or one require appropriate numerical accuracy.

The direct normal likelihood fit uses one pass. For the original nonlinear sum of squares, each objective and gradient evaluation takes linear time after sorting. The number of iterations and whether a global minimizer is found depend on the method. The bisection guarantee applies to the minimax criterion.

## Prompt 16

**Zvi:** Which method gives a better result: the standard one or this one with convex optimization?

**ChatGPT:**

For independent data from one normal population, I would start with the sample mean and likelihood scale. They summarize the information in the normal likelihood and are asymptotically efficient under that model. If the aim is to keep a fitted CDF close to the empirical staircase everywhere, the minimax method wins on its own training criterion by construction.

To compare predictions fairly, choose a loss first. Fit both methods to the same training observations and compare their CDFs on an independent test sample. For example, choose thresholds in advance, compare each predicted probability to the indicator that a test observation falls below that threshold, and average the squared differences. Repeat across samples. A point far out in the tail can change the sample variance dramatically, whereas moving a single observation changes the empirical CDF by at most $1/n$. That explains why the two fits may respond differently to contamination.

## Prompt 17

**Zvi:** Is it true that the regression method is better when you have a mixed distribution, for example, the distribution with a probability 0.5 $N(0,1)$ and with probability 0.5 $N(2,1)$?

**ChatGPT:**

Your mixture has mean one. Its variance is one from the within-component spread plus one from the variation between component means, giving two. The best single normal in expected negative log likelihood therefore has mean one and standard deviation $\sqrt2$. It misses some shape information. At zero the mixture CDF is $(\Phi(0)+\Phi(-2))/2\approx0.26138$, while that single normal gives $\Phi(-1/\sqrt2)\approx0.23975$.

A regression restricted to single normals also misses part of the shape. For a sharper check, center the mixture at one and write the result as $Z+S$ with $Z$ standard normal and $S$ an independent equally likely sign. Its fourth moment is $3+6+1=10$. The corresponding normal has fourth moment $3\cdot2^2=12$. Changing the loss can improve a particular discrepancy, but recovering both components requires a richer family.

## Prompt 18

**Zvi:** I want to compute all the parameters. The first method will be able to compute the mean and the variance of the distribution, but will not be able to compute the distribution itself, while the second method will be able to compute the distribution.

**ChatGPT:**

Yes, the two summary statistics alone leave many possibilities. For any $0<d<\sqrt2$, equal weights on means $1-d,1+d$ with common variance $2-d^2$ give the same mean and variance. To estimate the components we can enlarge either method. A mixture likelihood uses the weighted sum of the two densities for each observation. CDF regression uses the weighted sum of the two CDFs at each threshold. Both now have five parameters.

At the population level a two-normal mixture with positive weights and distinct components is identifiable up to exchanging the labels. One way to see the mechanism is to write its moment generating function as a sum of two terms $w_j\exp(\mu_j t+\sigma_j^2t^2/2)$. As $t$ tends to positive infinity, the larger variance dominates, with the larger mean breaking a variance tie. The quadratic growth of the logarithm gives that variance, the remaining linear growth gives its mean, and rescaling gives its weight. Subtract the recovered term to identify the other. This is a uniqueness argument. Estimation from a finite sample is less stable, especially when components nearly coincide.

## Prompt 19

**Zvi:** No, I can fix the second method so that it computes all the parameters using convex optimization with five variables; the mixture is $p_1 N(\mu_1,\sigma_1)+(1-p_1) N(\mu_2,\sigma_2)$.

**ChatGPT:**

Your five variables give the correct family. Write its CDF as
$$
F_\theta(z)=p\Phi((z-\mu_1)/\sigma_1)+(1-p)\Phi((z-\mu_2)/\sigma_2).
$$
There is a direct test for convexity in those five variables. Take the single empirical point $(0,1)$, set $p=1/2$ and both scales to one, and move the ordered means together as $(t,t+1)$. The squared error is $[(\Phi(t)+\Phi(t+1))/2]^2$. It increases strictly with $t$ but stays below one. A convex function on the whole real line cannot do that, because any positive secant slope forces at least linear growth to its right. Even imposing the order of the means leaves this obstruction.

We can retain a useful convex step. Fix the two component curves and let $A_i,B_i$ denote their CDF values. Put $d_i=A_i-B_i$. The optimum weight is the projection onto $[0,1]$ of $\sum_i d_i(i/n-B_i)/\sum_i d_i^2$. If the denominator vanishes, the sampled curves coincide and every weight gives the same fit. To obtain a globally optimal fit on a **finite grid** of candidate means and positive scales, enumerate every pair of grid components and solve this one-variable problem for each. With $M$ candidates that costs $O(nM^2)$ operations. It guarantees the best two-component fit on the grid. Allowing unrestricted convex weights over the whole grid gives one convex program, but it can select more than two components.

[Dialogue index](README.md)
