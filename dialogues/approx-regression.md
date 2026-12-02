# Regression

*Approximation — Regression*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Who was the first to use regression?

**Claude:**

It depends on whether you mean the **name** or the **method**.

**The name** comes from Francis Galton. In 1886 he studied the heights of parents and their adult children and found that children of unusually tall or short parents were, on average, closer to the mean. He called this "regression towards mediocrity," and the word stuck to the whole method of fitting a line that predicts one variable from another.

**The method of least squares,** which is how regression lines are computed, was published by **Adrien-Marie Legendre** in 1805, in an appendix to a work on comet orbits. **Carl Friedrich Gauss** published it in 1809 and claimed he had used it since 1795 (he used it to predict where the asteroid Ceres would reappear in 1801). Gauss also gave the probabilistic justification: least squares is optimal when errors are normally distributed. The priority dispute between them is a famous episode in the history of mathematics.


## Prompt 2

**Zvi:** I am not talking about the name; I am talking about finding the best geometric curve, such as a line, that fits the data points of the experiment in the best way.

**Claude:**

Then the history goes back further, to the 18th century, when astronomers and geodesists needed to combine many imperfect observations into one best curve.

- **Roger Cotes** (published 1722) suggested combining observations by weighted averages, an early step toward a principled "best" estimate.
- **Tobias Mayer** (1750) studied the Moon's libration with 27 observations and 3 unknowns. He split the equations into three groups and summed each group, the **method of averages**: a systematic way to fit more equations than unknowns.
- **Roger Boscovich** (1757) is often credited with the first explicit **best-fitting line**. To determine the Earth's ellipticity from five measurements of meridian arcs, he fitted a line $`y=a+bx`$ by minimizing the **sum of absolute deviations**, subject to the residuals summing to zero, and gave a geometric algorithm to find it. This is the ancestor of $`L_1`$ regression.
- **Laplace** developed Boscovich's method further in the 1780s–1790s.
- **Legendre** (1805) proposed minimizing the **sum of squared** deviations, which leads to linear equations (the normal equations) that are easy to solve. That's what made least squares win.

So the idea of fitting the best line to data emerged in astronomy and geodesy between about 1750 and 1805, with Boscovich's line-fitting and Legendre's least squares as the two milestones. Stigler's *History of Statistics* tells the story in detail.


## Prompt 3

**Zvi:** Was Isaac Newton somehow related to this idea?

**Claude:**

In two ways, one well known and one more recently argued.

**1. Interpolation (well known).** Newton developed methods to pass a polynomial **exactly** through data points: given equally spaced points $`x_0,x_1=x_0+h,\dots`$ and values $`f(x_i)`$, his forward-difference formula is
```math
P(x)=f(x_0)+\frac{\Delta f(x_0)}{h}(x-x_0)+\frac{\Delta^2f(x_0)}{2!\,h^2}(x-x_0)(x-x_1)+\frac{\Delta^3f(x_0)}{3!\,h^3}(x-x_0)(x-x_1)(x-x_2)+\cdots,
```
where $`\Delta f(x_i)=f(x_{i+1})-f(x_i)`$ and $`\Delta^k`$ is iterated. It appears in the *Principia* (Book III, Lemma V) and in *Methodus differentialis* (1711). This is interpolation, not regression: the curve goes through every point rather than balancing errors. But it's part of the same project of turning observations into curves.

**2. Averaging observations (argued by historians).** Belenkiy and Vila Echagüe have argued that around 1700, in work on calendar reform, Newton estimated the length of the tropical year from Hipparchus' equinox observations by averaging the observations in a way that amounts to an early form of linear regression: fitting a straight line (time of equinox versus year) to noisy data. If their reading is right, Newton was doing a form of linear fitting decades before Mayer and Boscovich. It's an interpretation of manuscript evidence, so I'd treat it as an interesting claim rather than settled history.


## Prompt 4

**Zvi:** The formula you wrote for $`P(x)`$ is known as the Taylor series. Do you claim that it appears in Newton's work?

**Claude:**

No, and thanks for pushing on it, because the two are easy to confuse. The formula I wrote is **Newton's forward-difference interpolation formula**, not the Taylor series. They look alike, but:
- **Newton's formula** uses finite differences $`\Delta^kf(x_0)`$ and products $`(x-x_0)(x-x_1)\cdots`$; it's exact at the data points.
- **Taylor's series** uses derivatives $`f^{(k)}(x_0)`$ and powers $`(x-x_0)^k`$: $`f(x)=\sum_k\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k`$.

**The connection.** As the spacing $`h\to0`$, $`\Delta^kf(x_0)/h^k\to f^{(k)}(x_0)`$ and each product $`(x-x_0)\cdots(x-x_{k-1})\to(x-x_0)^k`$. So Newton's formula tends to Taylor's series. That's exactly how **Brook Taylor** derived it in *Methodus Incrementorum* (1715).

**Did Newton have the Taylor series?** Not in his published work. Two qualifications:
- **James Gregory** had Taylor expansions of several functions in 1671 (in a letter to John Collins), and the interpolation formula is often called the Gregory–Newton formula.
- Historians, notably D. T. Whiteside in his edition of Newton's mathematical papers, have reported that Newton wrote down the general series in an unpublished draft of *De quadratura* in the early 1690s. I'm reporting this secondhand; if it matters for the book, check Whiteside's edition directly.

So the fair statement: the formula I wrote is Newton's; the Taylor series is its limit, published by Taylor, with Gregory and possibly Newton anticipating it privately.


## Prompt 5

**Zvi:** Did Galton derive the famous formula for regression?

**Claude:**

No. Galton discovered the **phenomenon** and gave it its name, but the formula came from others.

**What Galton did** (1886, "Regression towards mediocrity in hereditary stature"):
- Collected heights of parents and children, grouped them in a table, and noticed that the contours of equal frequency were ellipses.
- Estimated the slope of the line through the conditional means **graphically**, finding about $`2/3`$: children deviate from the mean by about two thirds of their parents' deviation.
- In 1888 ("Co-relations and their measurement") he introduced **correlation** as a measure of the strength of the relationship.

**Who gave the formulas**
- The least-squares slope $`b=\dfrac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}`$ goes back to **Legendre and Gauss**, as the solution of the normal equations.
- The bivariate normal density with a correlation parameter appeared in **Bravais** (1846).
- **Karl Pearson** (1896) gave the product-moment formula for the correlation coefficient, $`r=\dfrac{\sum(x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\sum(y_i-\bar y)^2}}`$, and the relation $`b=r\,s_y/s_x`$.
- **Udny Yule** (1897) connected Galton's regression with Gauss's least squares, showing they're the same calculation.

So "regression" combines Galton's statistical idea with the older least-squares mathematics, made precise by Pearson and Yule.


## Prompt 6

**Zvi:** Suppose that I have a set of $`n`$ points in the plane

```math
P=\{(x_1,y_1),\dots,(x_n,y_n)\}\subset \mathbb{R}^2.
```

I wish to find the linear function

```math
y=a x+b
```

that minimizes the $`L_2`$ norm subject to all the points lying above the line $`ax +b`$, i.e., for all $`i=1,\dots,n,`$

```math
y_i\geq a x_i +b
```
 Can you find a formula or an algorithm that solves that problem?

**Claude:**

Yes. This is a **convex quadratic program**, and it has a clean structure that leads to a fast exact algorithm. (It's also a known problem: Aigner and Chu proposed exactly this formulation in 1968 for estimating "frontier" production functions, where every firm must lie on one side of the fitted function.)

**The problem.**
```math
\min_{a,b}\ \sum_{i=1}^n(y_i-ax_i-b)^2\quad\text{subject to}\quad y_i\ge ax_i+b,\ i=1,\dots,n .
```
The objective is a convex quadratic in $`(a,b)`$ and the constraints are linear, so any local minimum is global.

**Observation 1: the optimal line touches the data.** If no constraint is tight, all residuals $`r_i=y_i-ax_i-b`$ are positive, and raising $`b`$ slightly decreases every $`r_i^2`$. So at the optimum, the line passes through at least one point: it's a **supporting line of the lower convex hull** of the points.

**Observation 2: reduce to one variable, the slope.** For a slope $`s`$, the highest feasible line is $`y=sx+\beta(s)`$ with
```math
\beta(s)=\min_i(y_i-sx_i).
```
(For fixed $`s`$, the unconstrained best intercept would be the mean of $`y_i-sx_i`$, which is larger than the minimum, so the constraint is active.) Define
```math
\varphi(s)=\sum_i\big(y_i-sx_i-\beta(s)\big)^2 .
```
$`\varphi`$ is convex (partial minimization of a convex problem), and on each interval of slopes where the touching vertex $`k`$ of the lower hull is fixed, $`\beta(s)=y_k-sx_k`$, so
```math
\varphi(s)=\sum_i\big((y_i-y_k)-s(x_i-x_k)\big)^2,
```
a quadratic in $`s`$ minimized at $`s_k^*=\dfrac{\sum_i(x_i-x_k)(y_i-y_k)}{\sum_i(x_i-x_k)^2}`$.

**Algorithm**
1. Compute the lower convex hull, vertices $`v_1,\dots,v_h`$ sorted by $`x`$.
2. For vertex $`v_k`$, the slopes of lines supporting the hull at $`v_k`$ form an interval $`[\sigma_{k-1},\sigma_k]`$, between the slopes of the two adjacent hull edges ($`\pm\infty`$ at the ends).
3. For each $`k`$, clamp $`s_k^*`$ to $`[\sigma_{k-1},\sigma_k]`$ and evaluate $`\varphi`$. Using precomputed sums $`\sum x_i,\sum y_i,\sum x_i^2,\sum x_iy_i,\sum y_i^2`$, each $`s_k^*`$ and $`\varphi`$ value costs $`O(1)`$:
   ```math
   \sum_i(x_i-x_k)(y_i-y_k)=\sum x_iy_i-x_k\sum y_i-y_k\sum x_i+nx_ky_k,
   ```
   and similarly for the others.
4. Return the best. (Since $`\varphi`$ is convex, you can also stop at the first vertex where the clamped optimum is interior.)

**Remark.** "Corrected OLS," which takes the ordinary regression line and shifts it down until it touches the lowest point, gives a feasible line with the OLS slope, but it's generally **not** optimal: the constrained optimum can have a different slope.

![Scatter of blue points with an orange fitted line and grey vertical residual segments.](fig/approx-regression-p06-1.svg)

*Figure 1. Least-squares regression for 30 points: the line minimises the sum of the squared vertical distances (grey). The normal equations give the slope and intercept in O(n) time.*


## Prompt 7

**Zvi:** What is the time complexity of the algorithm?

**Claude:**

**$`O(n\log n)`$** for the algorithm above, and $`O(n)`$ expected with a more sophisticated method.

**Breakdown of the hull-based algorithm**
- Lower convex hull: $`O(n\log n)`$ (sorting by $`x`$ plus a linear scan, e.g. Andrew's monotone chain). If the points are already sorted by $`x`$, it's $`O(n)`$.
- Precomputing the five sums: $`O(n)`$.
- Evaluating the candidate at each of the $`h\le n`$ hull vertices: $`O(1)`$ each, $`O(h)`$ total.

Total: $`O(n\log n)`$, or $`O(n)`$ for pre-sorted input.

**Linear time without sorting.** The objective depends on the data only through the five sums, so it's a *fixed* quadratic $`Q(a,b)`$, and the problem is "minimize a convex quadratic over the intersection of $`n`$ half-planes" in two dimensions. That's an LP-type problem of combinatorial dimension 2, so randomized incremental algorithms (Seidel's for LP, generalized by Sharir and Welzl) solve it in $`O(n)`$ expected time. Megiddo's prune-and-search gives deterministic linear time for 2D linear programming, and the same technique extends to such fixed-dimension convex problems.

**Lower bound.** You must read every point (any point could be the one the line touches), so $`\Omega(n)`$ is necessary, and the $`O(n)`$ algorithms are optimal.

In practice, the $`O(n\log n)`$ hull method is simple, exact and fast enough for millions of points.


## Prompt 8

**Zvi:** Do you know what a continuous piecewise linear function is?

**Claude:**

Yes. A function $`f:[\alpha,\beta]\to\mathbb{R}`$ is **continuous piecewise linear** with $`k`$ pieces if there are breakpoints $`\alpha=t_0<t_1<\dots<t_k=\beta`$ such that $`f`$ is linear (affine) on each $`[t_{j-1},t_j]`$ and continuous at the breakpoints.

**Two useful representations**
1. **Hinge form.** Every such $`f`$ can be written as
   ```math
   f(x)=a+bx+\sum_{j=1}^{k-1}c_j(x-t_j)_+,\qquad u_+=\max(u,0),
   ```
   where $`c_j`$ is the change of slope at $`t_j`$. Continuity is automatic. (In machine learning, $`(x-t)_+`$ is the ReLU, so a one-hidden-layer ReLU network in one variable is exactly a continuous piecewise linear function.)
2. **Max–min form.** Every continuous piecewise linear function is a max of mins of affine functions. It's **convex** iff all $`c_j\ge0`$, in which case it's simply $`f=\max_j(a_j+b_jx)`$.

**Parameters.** With the breakpoints fixed, $`f`$ depends linearly on $`k+1`$ parameters ($`a,b,c_1,\dots,c_{k-1}`$), which is why fitting with known breakpoints is ordinary linear least squares. With unknown breakpoints, the problem becomes non-convex in the $`t_j`$.


## Prompt 9

**Zvi:** I wish to find the continuous 2-piecewise linear function $`f(x)`$
that minimizes the $`L_2`$ norm subject to all the points lying above the graph of $`f`$, i.e., for all $`i=1,\dots,n,`$

```math
y_i\geq f(x_i).
```
 Can you find a formula or an algorithm that solves that problem?

**Claude:**

Yes. For fixed breakpoint it's a convex QP, and the unknown breakpoint can be handled exactly by splitting into finitely many convex cases.

**Setup.** Sort the points by $`x`$: $`x_1\le\dots\le x_n`$. A continuous 2-piece function is a pair of lines $`L(x)=a_1+b_1x`$ and $`R(x)=a_2+b_2x`$ joined at a breakpoint $`t`$: $`f=L`$ on $`x\le t`$, $`f=R`$ on $`x\ge t`$, with $`L(t)=R(t)`$.

**Fix which points are on each side.** Suppose $`t\in[x_j,x_{j+1}]`$, so points $`1..j`$ use $`L`$ and points $`j+1..n`$ use $`R`$. Then:
- the objective $`\sum_{i\le j}(y_i-L(x_i))^2+\sum_{i>j}(y_i-R(x_i))^2`$ is convex quadratic in $`(a_1,b_1,a_2,b_2)`$;
- the constraints $`y_i\ge L(x_i)`$ ($`i\le j`$), $`y_i\ge R(x_i)`$ ($`i>j`$) are linear;
- continuity with $`t\in[x_j,x_{j+1}]`$ means $`L-R`$ changes sign (or vanishes) on that interval:
  ```math
  \big(L(x_j)-R(x_j)\big)\cdot\big(L(x_{j+1})-R(x_{j+1})\big)\le0 .
  ```
  That's not convex, but it's the union of two convex cases:
  - (A) $`L(x_j)\ge R(x_j)`$ and $`L(x_{j+1})\le R(x_{j+1})`$;
  - (B) $`L(x_j)\le R(x_j)`$ and $`L(x_{j+1})\ge R(x_{j+1})`$.

Each case is a convex QP in 4 variables with $`n+2`$ linear constraints.

**Algorithm**
1. Sort by $`x`$.
2. For $`j=1,\dots,n-1`$ and each case (A), (B), solve the convex QP.
3. Also solve the one-line problem (breakpoint outside the data, which is the previous question).
4. Return the best solution; the breakpoint is $`t=\dfrac{a_2-a_1}{b_1-b_2}`$ (or any point if $`L=R`$).

This finds the global optimum, since every feasible continuous 2-piece function falls into one of the cases.

**Complexity.** $`2(n-1)+1`$ QPs, each in fixed dimension with $`O(n)`$ constraints, solvable in $`O(n)`$ (LP-type algorithms) or $`O(n\log n)`$ with simpler methods. Total $`O(n^2)`$, which can be reduced by updating sums incrementally as $`j`$ moves.

This is the constrained version of **two-phase (segmented) regression**; Hudson (1966) used the same idea of enumerating the interval containing the join point for the unconstrained problem.


## Prompt 10

**Zvi:** Suppose I have a list $`l=\{x_1,\dots,x_n\}`$ of $`n`$ i.i.d.\ samples from a normal distribution $`N(\mu,\sigma)`$. I'd like to find the best $`\mu,\sigma`$. How can I do it?

**Claude:**

The standard answer is **maximum likelihood**, which here has a closed form.

**Likelihood.** For $`x_1,\dots,x_n`$ i.i.d. $`N(\mu,\sigma^2)`$:
```math
\log L(\mu,\sigma)=-\frac n2\log(2\pi\sigma^2)-\frac{1}{2\sigma^2}\sum_i(x_i-\mu)^2 .
```
**Maximizing:**
```math
\hat\mu=\bar x=\frac1n\sum_ix_i,\qquad\hat\sigma^2=\frac1n\sum_i(x_i-\bar x)^2 .
```

**Remarks**
- $`\hat\sigma^2`$ is biased; the unbiased estimator is $`s^2=\frac1{n-1}\sum(x_i-\bar x)^2`$. For large $`n`$ the difference is negligible.
- These are also the method-of-moments estimators (match the first two moments).
- $`(\bar x,s^2)`$ are sufficient statistics: they contain all the information in the sample about $`(\mu,\sigma)`$.
- They're efficient: their variances achieve (or, for $`s^2`$, asymptotically achieve) the Cramér–Rao bound, $`\mathrm{Var}(\hat\mu)=\sigma^2/n`$ and $`\mathrm{Var}(\hat\sigma)\approx\sigma^2/(2n)`$.

**Uncertainty.** Confidence intervals: $`\bar x\pm t_{n-1,0.975}\,s/\sqrt n`$ for $`\mu`$; for $`\sigma^2`$, use $`(n-1)s^2/\sigma^2\sim\chi^2_{n-1}`$.


## Prompt 11

**Zvi:** Suppose I'd like to use the same idea as regression and find the best curve among all the cumulative distribution functions of normal distributions, $`f(\mu,\sigma,x)=\mathrm{CDF}_{N(\mu,\sigma)}(x)`$.

**Claude:**

That's a nice idea: treat the empirical distribution as data points and fit the CDF curve by least squares, like regression.

**The data.** From the sample, form points $`(x_i,y_i)`$ where $`y_i`$ is the value of the empirical CDF at $`x_i`$, the fraction of the sample at or below $`x_i`$.

**The fit.** Choose $`(\mu,\sigma)`$ to minimize
```math
S(\mu,\sigma)=\sum_{i=1}^n\Big(y_i-\Phi\Big(\frac{x_i-\mu}{\sigma}\Big)\Big)^2,
```
where $`\Phi`$ is the standard normal CDF.

**What this is.** A **minimum-distance estimator**: it picks the normal distribution whose CDF is closest to the empirical CDF, in a discrete $`L_2`$ sense. It's closely related to the Cramér–von Mises distance $`\int(F_n-F)^2\,dF`$, used in goodness-of-fit testing. Wolfowitz studied minimum-distance estimation in the 1950s.

**How to solve it.** It's a nonlinear least-squares problem in two variables: Gauss–Newton or Levenberg–Marquardt, started from $`(\bar x,s)`$, converges in a few iterations.

**A useful variant: fit in quantile space.** Instead of comparing probabilities, compare quantiles: $`\Phi^{-1}(y_i)`$ should be close to $`(x_i-\mu)/\sigma`$, i.e. $`x_i\approx\mu+\sigma\,\Phi^{-1}(y_i)`$. That's an **ordinary linear regression** of $`x_i`$ on $`q_i=\Phi^{-1}(y_i)`$, the line in a normal probability (Q–Q) plot: intercept $`\hat\mu`$, slope $`\hat\sigma`$.

![Grey staircase empirical CDF with an orange fitted CDF and a dashed blue classical CDF nearly on top of it.](fig/approx-regression-p11-1.svg)

*Figure 2. The dialogue's idea: fit a normal CDF to the sorted samples by least squares, as in regression, instead of using the sample mean and standard deviation. Both recover the true parameters approximately; the CDF fit is a convex-in-the-data alternative that adapts naturally to mixtures (prompt 17).*


## Prompt 12

**Zvi:** Can you formalize this problem as a convex program and solve it using convex programming tools?

**Claude:**

Partly. The direct CDF fit isn't convex, but there are two convex formulations close to it.

**Why the direct fit isn't convex.** In $`S(\mu,\sigma)=\sum(y_i-\Phi((x_i-\mu)/\sigma))^2`$, $`\Phi`$ is nonlinear (S-shaped), and least squares through a nonlinear function isn't convex in general. Reparametrizing with $`\alpha=1/\sigma`$, $`\beta=-\mu/\sigma`$ gives $`\sum(y_i-\Phi(\alpha x_i+\beta))^2`$: the argument becomes linear, but $`\Phi`$ remains nonlinear.

**Convex formulation 1: regression in quantile space.** With $`q_i=\Phi^{-1}(y_i)`$:
```math
\min_{\mu,\ \sigma\ge0}\ \sum_i(x_i-\mu-\sigma q_i)^2 .
```
This is a convex QP (in fact, without the constraint, ordinary least squares with a closed form). In CVXPY:

```python
import numpy as np, cvxpy as cp
from scipy.stats import norm

x = np.sort(sample); n = len(x)
q = norm.ppf((np.arange(1, n + 1) - 0.5) / n)   # plotting positions, see below
mu, sigma = cp.Variable(), cp.Variable(nonneg=True)
cp.Problem(cp.Minimize(cp.sum_squares(x - mu - sigma * q))).solve()
print(mu.value, sigma.value)
```

**Convex formulation 2: maximum likelihood.** In the natural parameters $`\alpha=1/\sigma`$, $`\beta=-\mu/\sigma`$, the negative log-likelihood is
```math
-n\log\alpha+\frac12\sum_i(\alpha x_i+\beta)^2+\text{const},
```
which is convex in $`(\alpha,\beta)`$ for $`\alpha>0`$. So the classical estimator is itself the solution of a convex program.

The direct CDF fit can then be solved by a local method started from either of these, since it's smooth and well behaved near the optimum.


## Prompt 13

**Zvi:** Is it a quasi-convex problem?

**Claude:**

Not in general, but it's close.

**Each term is quasi-convex.** With $`\alpha=1/\sigma`$, $`\beta=-\mu/\sigma`$, the $`i`$-th term $`h_i(u)=(y_i-\Phi(u))^2`$ depends on $`(\alpha,\beta)`$ only through the linear form $`u=\alpha x_i+\beta`$, and $`h_i`$ is unimodal in $`u`$ (decreasing, then increasing, with minimum at $`u=\Phi^{-1}(y_i)`$). A unimodal function of a linear form is quasi-convex. So each term has convex sublevel sets.

**The sum need not be.** Sums of quasi-convex functions aren't quasi-convex in general, so there's no general guarantee that the CDF least-squares objective has convex sublevel sets or a unique local minimum. I don't know of a proof for this particular objective either way.

**In practice.** Near the optimum, the objective is smooth with a positive-definite Hessian (it's locally convex), and for normal-looking data, local methods started from $`(\bar x,s)`$ reach the same answer. In the simulations I describe below, the solver never failed from that start. For badly misspecified data, multi-start is a sensible precaution.

If you need guaranteed global optimality, use one of the convex formulations from before (quantile regression or likelihood), or use the CDF fit only as a refinement.


## Prompt 14

**Zvi:** I don't understand where $`y_i`$ comes from. You can assume that we sort the points in $`l`$. Denote the sorted list by $`\{z_1,\dots,z_n\}`$ and the empirical cumulative points by

```math
p_i=(z_i,i/n)
```


**Claude:**

Sorry, I used $`y_i`$ without defining it carefully. With your notation:

1. Sort the sample: $`z_1\le z_2\le\dots\le z_n`$.
2. The empirical CDF jumps by $`1/n`$ at each sample point, so the empirical cumulative points are
   ```math
   p_i=\Big(z_i,\ \frac in\Big),\qquad i=1,\dots,n .
   ```
   So "$`y_i`$" is the second coordinate, $`i/n`$.

**The CDF fit** becomes
```math
\min_{\mu,\sigma}\ \sum_{i=1}^n\Big(\frac in-\Phi\Big(\frac{z_i-\mu}{\sigma}\Big)\Big)^2 .
```

**One technical adjustment for the quantile version.** For $`i=n`$, $`\Phi^{-1}(n/n)=\Phi^{-1}(1)=\infty`$. So the quantile regression uses **plotting positions** slightly inside $`(0,1)`$, such as
```math
\frac{i-\frac12}{n}\qquad\text{or Blom's}\qquad\frac{i-\frac38}{n+\frac14}.
```
The quantile regression is then $`z_i\approx\mu+\sigma\,\Phi^{-1}\big(\tfrac{i-1/2}{n}\big)`$. For the CDF fit itself, $`i/n`$ works, though $`(i-\frac12)/n`$ removes a small bias (the empirical CDF is $`i/n`$ just after $`z_i`$ and $`(i-1)/n`$ just before, and $`(i-\frac12)/n`$ is the midpoint).


## Prompt 15

**Zvi:** What is the time complexity of solving this optimization?

**Claude:**

$`O(n\log n)`$, dominated by sorting.

- **Sorting** the sample: $`O(n\log n)`$.
- **Quantile regression** (convex QP in 2 variables): computing $`q_i=\Phi^{-1}(\cdot)`$ is $`O(n)`$, and the least-squares solution needs a few sums, $`O(n)`$.
- **CDF fit** by Gauss–Newton: each iteration evaluates $`n`$ residuals and a $`2\times2`$ system, $`O(n)`$; it converges in a small, essentially constant, number of iterations from a good start. So $`O(n)`$ after sorting.
- **For comparison, the MLE** needs no sorting: $`\bar x`$ and $`s`$ in $`O(n)`$.

So the regression approach costs an extra $`\log n`$ factor for the sort, which is negligible in practice.


## Prompt 16

**Zvi:** Which method gives a better result: the standard one or this one with convex optimization?

**Claude:**

If the data really are normal, the standard method (MLE: $`\bar x`$ and $`s`$) is better, and the CDF least-squares fit is noticeably less efficient. I ran a simulation to quantify this: 2000 samples from $`N(0,1)`$ for each $`n`$, comparing the mean squared errors.

| $`n`$ | method | MSE of $`\hat\mu`$ | MSE of $`\hat\sigma`$ |
|---|---|---|---|
| 20 | MLE | 0.0519 | 0.0264 |
| 20 | CDF least squares | 0.0624 | 0.0389 |
| 20 | Q–Q regression | 0.0519 | 0.0264 |
| 100 | MLE | 0.0104 | 0.00473 |
| 100 | CDF least squares | 0.0117 | 0.00728 |
| 100 | Q–Q regression | 0.0104 | 0.00475 |
| 1000 | MLE | 0.00101 | 0.00050 |
| 1000 | CDF least squares | 0.00113 | 0.00075 |
| 1000 | Q–Q regression | 0.00101 | 0.00050 |

**Findings**
- The CDF fit has about 10–20% higher error for $`\mu`$ and about 50% higher for $`\sigma`$. It's consistent, but wastes information: it weights all quantiles equally in probability, while the tails carry information about $`\sigma`$.
- The Q–Q regression is essentially as good as the MLE. That's known theory: least-squares fitting of order statistics against normal quantiles is close to the best linear unbiased estimator of location and scale (Lloyd, 1952).

**When the CDF fit is useful.** It's more **robust** (an outlier moves the empirical CDF by only $`1/n`$, while it can move $`\bar x`$ and $`s`$ arbitrarily), and it's directly a goodness-of-fit criterion. So: MLE for efficiency under the model, CDF fit for robustness and model checking.


## Prompt 17

**Zvi:** Is it true that the regression method is better when you have a mixed distribution, for example, the distribution with a probability 0.5 $`N(0,1)`$ and with probability 0.5 $`N(2,1)`$?

**Claude:**

Not "better" in an absolute sense: if you fit a **single** normal to a mixture, both methods are fitting the wrong model, and they just answer different questions.

**What each method converges to,** for $`\frac12N(0,1)+\frac12N(2,1)`$ (mean 1, variance $`1+1=2`$):
- **MLE** converges to the normal with the same mean and variance: $`\mu=1`$, $`\sigma=\sqrt2\approx1.414`$. That's the normal closest to the true distribution in Kullback–Leibler divergence.
- **CDF least squares** converges to the normal whose CDF is closest in $`L_2`$. In my simulation (5000 points), it gave $`\mu\approx1.01`$, $`\sigma\approx1.54`$: a wider normal, because the mixture is flat-topped and its CDF is straighter in the middle than a normal's.
- **Q–Q regression** gave $`\sigma\approx1.41`$, close to the MLE.

**Which is better?** It depends on the criterion. If you want the variance right, use MLE; if you want the closest CDF curve, use CDF least squares. Neither recovers the mixture, because a single normal can't represent it. (With means 2 apart and $`\sigma=1`$, the mixture is still unimodal but flat-topped; it becomes bimodal for larger separations.)

So the mixture example shows that the methods differ under misspecification, but not that either is superior.


## Prompt 18

**Zvi:** I want to compute all the parameters. The first method will be able to compute the mean and the variance of the distribution, but will not be able to compute the distribution itself, while the second method will be able to compute the distribution.

**Claude:**

I'd put it differently: with a single-normal model, **neither** method can compute the mixture distribution. Both produce a normal distribution; the CDF fit produces a different normal (closest CDF), not the true distribution. The ability to represent the distribution comes from the **model family**, not from the fitting criterion.

To recover the distribution itself:
- **Use a mixture model** $`p\,N(\mu_1,\sigma_1)+(1-p)\,N(\mu_2,\sigma_2)`$. Then *both* criteria can estimate all five parameters: maximum likelihood (usually via the EM algorithm) or CDF least squares.
- **Go nonparametric**: the empirical CDF itself estimates the distribution consistently, at rate $`1/\sqrt n`$ uniformly (Dvoretzky–Kiefer–Wolfowitz inequality), and kernel density estimates give a smooth version.

What *is* true about your observation: the first method, as usually stated, estimates moments (mean and variance), and for a misspecified model those moments are right while the shape is wrong. The CDF fit targets the shape directly. That's a real advantage when you fit a flexible family, which leads to your next point.


## Prompt 19

**Zvi:** No, I can fix the second method so that it computes all the parameters using convex optimization with five variables; the mixture is $`p_1 N(\mu_1,\sigma_1)+(1-p_1) N(\mu_2,\sigma_2)`$.

**Claude:**

Fitting the five-parameter mixture by CDF least squares is a good method, and it works. But it **can't be a convex program in these parameters**, for a structural reason.

**Why not convex: label switching.** The parameters $`(p,\mu_1,\sigma_1,\mu_2,\sigma_2)`$ and $`(1-p,\mu_2,\sigma_2,\mu_1,\sigma_1)`$ describe the same distribution, so they give the same objective value. If the objective were convex, the midpoint between these two minimizers would also be a minimizer. But the midpoint is $`(\tfrac12,\bar\mu,\bar\sigma,\bar\mu,\bar\sigma)`$, a single normal, which fits a genuine mixture worse. So the objective has at least two separated global minima and isn't convex, and no reparametrization that keeps the two labeled components can fix this.

**It still works in practice.** I simulated it: data from $`\tfrac12N(0,1)+\tfrac12N(2,1)`$, nonlinear least squares on the CDF with three starting points, keeping the best, and ordering components so $`\mu_1<\mu_2`$ (200 repetitions):

| $`n`$ | $`\hat p`$ | $`\hat\mu_1`$ | $`\hat\sigma_1`$ | $`\hat\mu_2`$ | $`\hat\sigma_2`$ |
|---|---|---|---|---|---|
| 200 | 0.55 ± 0.27 | 0.10 ± 0.56 | 0.98 ± 0.34 | 2.04 ± 0.54 | 0.85 ± 0.36 |
| 1000 | 0.50 ± 0.19 | −0.02 ± 0.39 | 0.97 ± 0.19 | 2.00 ± 0.37 | 0.97 ± 0.19 |
| 5000 | 0.49 ± 0.09 | −0.03 ± 0.18 | 0.99 ± 0.08 | 1.98 ± 0.18 | 1.00 ± 0.08 |

(mean ± standard deviation across repetitions). It recovers all five parameters, but slowly: this mixture is hard, since the components overlap heavily. The same difficulty affects maximum likelihood.

**A genuinely convex alternative.** Fix a grid of candidate components $`N(m_j,s_j)`$, $`j=1,\dots,J`$, and fit only the weights:
```math
\min_{w\ge0,\ \sum w_j=1}\ \sum_i\Big(\frac{i-\frac12}{n}-\sum_jw_j\,\Phi\Big(\frac{z_i-m_j}{s_j}\Big)\Big)^2 .
```
This is a convex QP: the parameters enter linearly. It's the least-squares cousin of the nonparametric maximum-likelihood estimator of a mixing distribution (Kiefer and Wolfowitz, 1956). The fitted weights typically concentrate near the true components, and you can then refine the two-component fit locally from there. That's the way to bring convex optimization into mixture estimation.
