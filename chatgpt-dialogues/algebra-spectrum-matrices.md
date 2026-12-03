# The Spectrum of Matrices

*Algebra — The Spectrum of Matrices*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Let $A$ be a square matrix. Can you explain what the eigenvectors and the eigenvalues of a matrix are?

**ChatGPT:**

Imagine applying $A$ to an arrow $v$. Usually both its direction and its length change. An eigenvector is a nonzero arrow for which the result stays on its line: $Av=\lambda v$. The scalar $\lambda$ is its eigenvalue, and zero is allowed. For example, the matrix with rows $(2,1)$ and $(1,2)$ sends $(1,1)$ to $(3,3)$ and $(1,-1)$ to itself. Repeated application multiplies the first component in this eigenbasis by successive powers of three while leaving the second component fixed. This is why eigenvectors help predict the evolution of a system. To find them, solve $\det(tI-A)=0$ and then solve $(A-tI)v=0$ for each root. The choice of field matters: a real quarter-turn has eigenvalues $i,-i$ over the complex numbers and no real eigenvector.

## Prompt 2

**Zvi:** I'd like to know when two matrices $A,B$ have the same eigenvalues.

**ChatGPT:**

Counting multiplicities over the complex numbers, two matrices have the same eigenvalues exactly when their monic characteristic polynomials agree. This compares the spectra without computing any roots. Similar matrices pass the test since $tI-SAS^{-1}=S(tI-A)S^{-1}$. The converse fails: the identity and the matrix with rows $(1,1),(0,1)$ both have characteristic polynomial $(t-1)^2$, yet the latter has only one independent eigenvector. If you mean equality as sets, discard repeated factors first. Over characteristic zero the square-free part of a monic polynomial $p$ is $p/\gcd(p,p')$. For two-by-two matrices, equality with multiplicities amounts to checking just trace and determinant.

## Prompt 3

**Zvi:** I'd like to know when two matrices $A,B$ have the same eigenvectors.

**ChatGPT:**

Sharing one eigenvector means some eigenspace of $A$ intersects an eigenspace of $B$ nontrivially. Sharing an eigenbasis over $\mathbb C$ is equivalent to both being diagonalizable and commuting. Indeed, commutation makes each eigenspace of $A$ invariant under $B$, and one can diagonalize the restriction of $B$ there. Conversely, diagonal matrices in a common basis commute.

Having *exactly the same eigenvectors* is stronger than having a common eigenbasis. In a common diagonal basis, partition the coordinate indices according to equal eigenvalues. The partitions must agree: two axes with the same eigenvalue also have every linear combination as an eigenvector. For example, $I$ and $\mathrm{diag}(1,2)$ share the standard eigenbasis, but only $I$ preserves the line spanned by $(1,1)$. More generally over $\mathbb C$, even for defective matrices, the complete eigenvector sets agree exactly when the collections of nonzero eigenspaces coincide up to relabeling. Each eigenspace is a maximal linear subspace consisting entirely of eigenvectors and zero.

## Prompt 4

**Zvi:** Let $\mathbb{F}$ be a field. We say that a matrix $A\in \mathbb{M}_{n}[\mathbb{F}]$ conserves the function $f$,

$$

        f:\mathbb{F}^n \rightarrow \mathbb{R}
    
$$

if for all $v\in \mathbb{F}^n$,

$$

         f(A v)= f(v)
     
$$

Can you give me an example of a family of matrices $X$ and a function $f$ that satisfies this definition?

**ChatGPT:**

Over $\mathbb R$ take $f(v)=v^\top v$, the squared Euclidean length. Every orthogonal matrix preserves it, since $f(Qv)=v^\top Q^\top Qv=v^\top v$. Conversely, if the equality holds for every $v$, the symmetric matrix $Q^\top Q-I$ has zero quadratic form, so polarization gives $Q^\top Q=I$. Thus this choice of observable recovers precisely the orthogonal group. A different observable gives a very different family: $f(v)=\sum_i v_i$ is preserved precisely when every column sum is one. This family includes singular matrices, since conservation of a single linear measurement allows information in other directions to disappear.

## Prompt 5

**Zvi:** What about Markov transition matrices?

**ChatGPT:**

Use column vectors for distributions, so $P_{ij}$ is the probability of arriving at state $i$ from state $j$. Then $P_{ij}\ge0$ and each column sums to one. The observable $f(v)=\mathbf 1^\top v$ is conserved for every real vector, and positivity ensures that distributions are sent to distributions. For example, the matrix with rows $(3/4,1/4)$ and $(1/4,3/4)$ fixes the uniform distribution and halves the difference between the two state probabilities after each step. Total probability survives while the initial imbalance decays. Under the row-stochastic convention distributions multiply from the left and the corresponding equation is $P\mathbf 1=\mathbf 1$.

## Prompt 6

**Zvi:** What happens if the function is $L_1$?

**ChatGPT:**

For a column-stochastic matrix, the triangle inequality gives
$$
\|Pv\|_1\le\sum_{ij}P_{ij}|v_j|=\|v\|_1.
$$
There is equality throughout the positive cone. For a real signed vector there is equality exactly when no output coordinate receives nonzero contributions of opposite signs. With the two-state matrix above, $v=(1,-1)$ goes to $(1/2,-1/2)$, so its norm falls from two to one. The same calculation applied to the difference of two probability distributions shows that total variation distance, half their $L_1$ distance, can only decrease. A square stochastic matrix preserves this norm for *every* vector only when its columns have disjoint supports: test each difference of coordinate vectors. The $n$ nonempty supports in $n$ rows must then be distinct singletons, giving a permutation matrix.

## Prompt 7

**Zvi:** When comparing Markov transition matrices to unitary matrices, the unitary matrices have a group structure, while Markov transition matrices do not have a group structure since they do not have an inverse with respect to the normal product of the matrices. Can we overcome it? Is it related to the fact that Markov transition matrices do not preserve $L_1$ except in the positive cone?

**ChatGPT:**

Some stochastic matrices are invertible as linear maps. For the two-state example the inverse has rows $(3/2,-1/2)$ and $(-1/2,3/2)$. It recovers the input algebraically, but a negative entry prevents it from describing transitions for arbitrary distributions. If both a stochastic matrix and its inverse are stochastic, both contract $L_1$, so applying the two contractions in succession forces equality everywhere. The preceding answer then shows that the units of the stochastic monoid are exactly the permutation matrices. Geometrically, an invertible stochastic map with stochastic inverse must take the probability simplex onto itself and permute its vertices. You can obtain a larger group by allowing signed entries and taking all invertible matrices with column sums one, at the cost of losing the probability interpretation on some inputs.

## Prompt 8

**Zvi:** When we look at Markov transition matrices, in all of them the biggest eigenvalue is $\lambda_1=1$ with eigenvector $v_1=(1,1,...,1)$. So on this direction $L_1$ is preserved. What are all the matrices that preserve the $L_1$ norm in the direction of the eigenvector $v_1$ of the largest eigenvalue $\lambda_1$?

**ChatGPT:**

Your all-ones *right* eigenvector uses row-stochastic matrices. Every such matrix has $P\mathbf1=\mathbf1$, and its maximum absolute row sum bounds its spectral radius by one. Other eigenvalues may also have modulus one. For an arbitrary matrix and a prescribed eigenvector $v_1$, the exact directional condition is $Av_1=\lambda v_1$ with $|\lambda|=1$, since $\|Av_1\|_1=|\lambda|\|v_1\|_1$. For $v_1=\mathbf1$ this means all row sums equal the same scalar of modulus one. To require the eigenvalue itself to be one, set every row sum equal to one. To require this eigenvalue also to be largest in modulus, impose $\rho(A)=1$. Without positivity this last condition is additional: the matrix with rows $(2,-1),(-1,2)$ fixes $\mathbf1$ but has eigenvalue three on $(1,-1)$.

## Prompt 9

**Zvi:** Can you extend it to a general norm?

**ChatGPT:**

Yes. Every real or complex norm obeys $\|\lambda v\|=|\lambda|\|v\|$, so on an invariant line the answer is independent of the norm. Over the reals the possible eigenvalues are $+1$ and $-1$. Over the complex numbers they form the entire unit circle. If one drops the eigenvector condition, equal norm on the line merely requires $Av$ to land anywhere on the sphere of radius $\|v\|$. For example a quarter-turn carries the first coordinate axis onto the second with equal Euclidean length. That is a different family of maps, and their products need not preserve the length of the originally prescribed vector.

## Prompt 10

**Zvi:** What is the algebraic structure of all these matrices?

**ChatGPT:**

Fix the line and put $v$ first in a basis. Every line-preserving matrix that preserves its norm there has block form
$$
A=\begin{pmatrix}\lambda&r\\0&C\end{pmatrix},\qquad |\lambda|=1.
$$
Under multiplication the diagonal blocks multiply, and the upper-right block of $AB$ is $\lambda_A r_B+r_A C_B$. These matrices form a monoid with identity. Its units are exactly the matrices with $C$ invertible, and requiring $\lambda=1$ gives the stabilizer of the vector among those units. If you additionally require the specified eigenvalue to be largest in modulus, the resulting family is generally not closed under multiplication. For example, take $\lambda=1,r=0$ and choose the two complementary blocks $C_1=2E_{12}, C_2=2E_{21}$ in dimension two. Each is nilpotent, while their product has eigenvalue four. Positivity and stochastic normalization give a separate monoid in which this difficulty disappears.

## Prompt 11

**Zvi:** In the Markov semigroup case i.e., $P_t=e^{t L}$ it looks like Lie algebra. Can you extend on this connection?

**ChatGPT:**

In row convention a finite-state continuous-time Markov generator has $L\mathbf1=0$ and $L_{ij}\ge0$ for $i\ne j$. Choose $c>0$ at least as large as every exit rate $-L_{ii}$. Then $K=I+L/c$ is stochastic, and
$$
e^{tL}=e^{-ct}\sum_{k\ge0}\frac{(ct)^k}{k!}K^k
$$
is stochastic for $t\ge0$ because it is a probability-weighted mixture of stochastic matrices. The exponential exists for negative times too, but the weights then need not be probabilities. All real matrices with zero row sums form a Lie algebra under $[L,M]=LM-ML$: the commutator still kills $\mathbf1$. Inside it the Markov generators form a convex cone. Negation generally takes a generator outside that cone. This describes the distinction you noticed between an infinitesimal group symmetry and evolution constrained to positive time.

## Prompt 12

**Zvi:** Do you know Cauchy's interlacing theorem for eigenvalues?

**ChatGPT:**

For a Hermitian $n\times n$ matrix order the eigenvalues increasingly, $\lambda_1\le\cdots\le\lambda_n$. Delete the same row and column and write $\mu_1\le\cdots\le\mu_{n-1}$ for the eigenvalues of the principal submatrix. Cauchy's theorem gives $\lambda_j\le\mu_j\le\lambda_{j+1}$. The geometric reason is that the submatrix is the original quadratic form restricted to a hyperplane. Minimizing the maximum Rayleigh quotient over $j$-dimensional trial spaces becomes more restrictive there, giving the lower bound. Every $(j+1)$-dimensional trial space in the full space intersects the hyperplane in dimension at least $j$, giving the upper bound. Deleting different row and column indices removes this restriction-of-a-form interpretation.

## Prompt 13

**Zvi:** Is there a similar theory for unitary matrices?

**ChatGPT:**

A unitary matrix has eigenvalues on a circle, so their phases have cyclic order. Ordinary principal submatrices can already leave the circle. For example the real quarter-turn has eigenvalues $\pm i$, but deleting the second row and column leaves the scalar zero, which has no phase. One route back to Hermitian interlacing is to choose a point outside the spectrum as a cut, rotate it to $1$, and form the Hermitian Cayley transform $H=i(I+U)(I-U)^{-1}$. The scalar function carries the cut circle monotonically onto the real line. Compress $H$, apply Cauchy's theorem and map back to get interlacing phases for a unitary of dimension $n-1$. This construction generally differs from simply deleting a row and column of $U$. For that deletion your next question gives a direct geometric statement.

## Prompt 14

**Zvi:** I am more interested in the following scenario. For a unitary matrix $A\in U_n(\mathbb{C})$, all eigenvalues lie on the unit circle. Now we can consider the convex hull $\operatorname{Conv}(\lambda_1,\dots,\lambda_n)\subset\mathbb{C}$ of all the eigenvalues of $A$. When we delete a row and a column from $A$, we get the minor matrix $A_{i,j}$, which is no longer unitary. We can compute the eigenvalues of $A_{i,j}$ and ask whether they belong to the convex hull $\operatorname{Conv}(\lambda_1,\dots,\lambda_n)$.

**ChatGPT:**

Yes for a principal deletion. Let $V$ insert a zero at the deleted coordinate, so $B=V^*AV$. For a normalized eigenvector $Bx=\mu x$, set $w=Vx$. In an orthonormal eigenbasis $u_k$ of $A$,
$$
\mu=w^*Aw=\sum_k |u_k^*w|^2\lambda_k .
$$
The weights are nonnegative and sum to one. This proves the convex-hull inclusion and shows where the weights come from, even if the compression is defective. Different row and column indices change the answer. For $A=I_2$, deleting row one and column two leaves the scalar zero, outside the spectrum's singleton hull $\{1\}$. Every such minor is still a contraction in Euclidean norm, since coordinate insertion and deletion cannot increase length.

## Prompt 15

**Zvi:** I am more interested in the following scenario. For a unitary matrix $A\in U_n(\mathbb{C})$, all eigenvalues lie on the unit circle. Now we can consider the convex hull $\operatorname{Conv}(\lambda_1,\dots,\lambda_n)\subset\mathbb{C}$ of all the eigenvalues of $A$. When we delete a row and a column from $A$, we get the minor matrix $A_{i,j}$, which is no longer unitary. We can find the closest unitary matrix $UA_{i,j}$, compute its eigenvalues, and ask whether they belong to the convex hull $\operatorname{Conv}(\lambda_1,\dots,\lambda_n)$.

**ChatGPT:**

Take “closest” in Frobenius norm. If the principal compression $B$ is invertible, its unique nearest unitary is its polar factor $Q=B(B^*B)^{-1/2}$. One way to see this is to take an SVD $B=S\Sigma T^*$: minimizing the squared distance amounts to maximizing the real trace pairing with $\Sigma$, achieved by $Q=ST^*$. Singular $B$ can admit several minimizing extensions on its nullspace.

For a concrete principal deletion take the planar rotation through $60^\circ$. Its spectrum is $1/2\pm i\sqrt3/2$. Its ordinary convex hull is the vertical segment joining these two points. Deleting the second coordinate gives $B=[1/2]$ and the nearest unitary scalar is $Q=[1]$. It lies outside the segment. This also explains why ordinary convexity gives a severe test: a convex combination of points on the unit circle can have modulus one only if every positively weighted point has the same phase.

## Prompt 16

**Zvi:** This is not a counterexample, since $UA_{i,j}$ is a unitary matrix, so the eigenvalues of $UA_{i,j}$ lie on the unit circle, and the convex hull also lies in the unit disk. I am using spherical geometry.

**ChatGPT:**

Your spherical interpretation changes the conclusion. On the unit circle the shorter geodesic arc between the rotation's two phases passes through $1$, exactly the phase selected by the polar factor. More generally, suppose the original phases lie in an open semicircle. Their spherical convex hull is then the unique shortest closed arc containing them. **Every eigenphase of the polar factor of a principal compression lies on that arc.**

Here is a proof. Rotate the picture so that the arc lies in the open right half-plane. Every quadratic value $w^*Aw$ of a unit vector lies in the ordinary convex hull by the weighted-average formula above, hence has strictly positive real part. The same holds for $x^*Bx$, so $B$ is invertible. Write $B=QH$ with $H$ positive definite. For a unit eigenvector $Qx=\eta x$, unitarity gives $x^*Q=\eta x^*$ and therefore $x^*Bx=\eta(x^*Hx)$. The parenthesized factor is a strictly positive real number. Thus $\eta$ is precisely the direction of a point in the ordinary convex hull. Those directions fill the arc between the extreme phases. Rotating back proves the claim. This proves angular containment; an ordering with one new phase in each gap is a stronger question.

![The two eigenvalues of a rotation bound a vertical chord and a circular arc. The scalar compression is the midpoint of the chord and its polar factor is the midpoint of the arc.](figures/spectral-arc.svg)

*For the $60^\circ$ rotation, deletion lands at $1/2$ on the chord. Taking its unitary polar factor moves that point radially to $1$ on the arc.*

The semicircle condition matters for saying what “the” short arc is. For antipodal eigenvalues there are two shortest connecting arcs. The exchange matrix with rows $(0,1),(1,0)$ even has a zero principal compression, for which every unit complex number is equally near. A choice of minimizing unitary then supplies phase information that the compression itself cannot determine.

[Dialogue index](README.md)
