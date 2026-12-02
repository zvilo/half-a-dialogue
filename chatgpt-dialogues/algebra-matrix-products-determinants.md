# Matrix Products and Determinants

*Algebra — Matrix Products and Determinants*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I am interested in a general definition of matrix multiplication.

**ChatGPT:**

Think of a matrix as a map with an input space and an output space. If $B$ takes $K^p$ to $K^n$ and $A$ takes $K^n$ to $K^m$, their composite first applies $B$ and then $A$. Its $j$th column is the image of the $j$th basis vector. Expanding that image gives $(AB)_{ij}=\sum_{k=1}^n A_{ik}B_{kj}$. This explains both the shared dimension and the summation index. If we instead start with matrices as arrays of numbers, we can choose other multiplication laws. To study those, we must decide which properties of composition we want to keep.

## Prompt 2

**Zvi:** Can you explain more about the universal algebra view: the ring of endomorphisms?

**ChatGPT:**

Fix a vector space $V$. An endomorphism is a linear map from $V$ to itself. Two endomorphisms can always be added pointwise or composed. Composition is associative because both parenthesizations act on every vector as $v\mapsto f(g(h(v)))$. It distributes over addition on both sides, and the identity map is a unit. These operations make $\mathrm{End}_K(V)$ a ring and, with scalar multiplication, a $K$-algebra. Choosing a basis identifies it with the usual matrix algebra. Changing basis changes the entries of every map by the same conjugation and preserves composition. For a concrete glimpse of noncommutativity, $E_{12}E_{21}=E_{11}$ while reversing the order gives $E_{22}$, where $E_{ij}$ has a single one at position $(i,j)$.

## Prompt 3

**Zvi:** I'd like to look at all possible ways to define the product of two matrices $A,B$. Two examples are the standard product and the point (Hadamard) product $A*B=C$, defined by

$$

    c_{i,j}=a_{i,j}\,b_{i,j}.
    
$$

**ChatGPT:**

Let $W$ be the vector space of arrays of a fixed shape. Literally any function $W\times W\to W$ is a binary law. Your two examples suggest a more informative family, the **bilinear laws**, which distribute over sums and respect scalar multiplication separately in each argument. Such a law is completely determined by the products of pairs of basis arrays. For ordinary multiplication, $E_{ij}E_{kl}=\delta_{jk}E_{il}$. For entrywise multiplication, two distinct basis arrays multiply to zero and each basis array squares to itself. Both tables extend uniquely by bilinearity. An arbitrary new table extends just as well, though associativity and a unit require additional equations.

## Prompt 4

**Zvi:** What I was thinking is to look at each matrix as a vector, define each coordinate of $c$ as some bilinear form, and then transform the vector $c$ into a matrix.

**ChatGPT:**

Yes. Fix row-major order for the entries and let $x=V(A)$ and $y=V(B)$ be column vectors. If an array has $d$ entries, choose $d$ matrices $H_1,\ldots,H_d$, each of size $d\times d$. Define $z_k=x^\top H_k y$ and reshape $z$ back into an array. To recover $H_k$ from a given product, insert the $p$th and $q$th coordinate vectors into the two arguments. The $k$th output is exactly $(H_k)_{pq}$. Thus every bilinear law occurs once in these fixed coordinates. Over the complex numbers the transpose here is an ordinary transpose, so both arguments enter linearly.

## Prompt 5

**Zvi:** I'd like to write this using tensors.

**ChatGPT:**

With basis arrays $e_p$, define $T^k_{pq}$ by $e_p\times e_q=\sum_k T^k_{pq}e_k$. Then
$$
V(A\times B)_k=\sum_{p,q}T^k_{pq}x_p y_q.
$$
Intrinsically $T$ belongs to $W\otimes W^*\otimes W^*$. The first factor supplies the output and the two dual factors read the inputs. Equivalently there is a linear map $W\otimes W\to W$ sending $x\otimes y$ to the product. The distinction matters here because the tensor product creates all pairwise monomials $x_py_q$, and the chosen map decides which combinations to keep.

## Prompt 6

**Zvi:** What are the dimensions of the tensor $T$?

**ChatGPT:**

For a law on $n\times m$ arrays with output of the same shape, each of the three indices has $d=nm$ possible values. The array of coefficients has shape $d\times d\times d$ and has $n^3m^3$ entries. If you allow three different spaces, their dimensions can differ. Ordinary multiplication of an $r\times s$ array by an $s\times t$ array, for example, has tensor shape $(rt)\times(rs)\times(st)$ in output-first order. Only $rst$ of its entries are nonzero in the standard bases.

## Prompt 7

**Zvi:** Let's assume $n=m$. Can we write $T$ as a matrix?

**ChatGPT:**

Put $d=n^2$. Group the two input indices into a single column index $(p,q)$ and use $k$ as the row. The resulting matrix $F_{k,(p,q)}=T^k_{pq}$ has size $n^2\times n^4$. Then $V(C)=F(x\otimes y)$. This is one flattening. Your next construction gives a different one by splitting the output index into the row and column of the answer. The two constructions store precisely the same $n^6$ numbers.

## Prompt 8

**Zvi:** I'd like to write the tensor product matrix, i.e.,

$$

        C=V(A)\otimes T \otimes V(B)
    
$$

where $V(A)$ is the representation of the matrix $A$ as a vector of dimension $n^2$, $V(B)$ is the representation of the matrix $B$ as a vector of dimension $n^2$, and $T$ is an $n\times n$ matrix whose elements are $n^2\times n^2$ matrices. So each entry of the matrix $C$ is the outcome of the bilinear form $V(A) [T]_{i,j} V(B)$?

**ChatGPT:**

Exactly. Write $H_{ij}=T^{(i,j)}$, an $n^2\times n^2$ matrix. Then $C_{ij}=x^\top H_{ij}y$. Arrange these blocks in a square matrix $M=[H_{ij}]$ and the entire computation becomes
$$
C=(I_n\otimes x^\top)\,M\,(I_n\otimes y).
$$
The outside matrices have shapes $n\times n^3$ and $n^3\times n$. Multiplication on the left contracts each block against $x$ and multiplication on the right contracts it against $y$. This gives your intended $n\times n$ output and specifies the contractions missing from a formula written with tensor-product signs alone.

## Prompt 9

**Zvi:** Now compute the determinant of the matrix as $M_{n^3,n^3}$.

**ChatGPT:**

A numerical determinant requires a multiplication table. In your block order the row index is $(i,p)$ and the column index is $(j,q)$, so $M_{(i,p),(j,q)}=T^{(i,j)}_{pq}$. For ordinary multiplication, take $p=(a,b)$ and $q=(c,d)$. That entry is $\delta_{ia}\delta_{bc}\delta_{jd}$. Every row with $a\ne i$ vanishes. The remaining rows are indexed by $(i,b)$, and for a given $b$ all $n$ choices of $i$ give the same row. The $n$ distinct rows have disjoint support, so $M$ has rank $n$ and determinant zero for $n>1$. For the point product, exactly $n^2$ entries survive, in distinct rows and columns, again giving determinant zero for $n>1$. For unrestricted bilinear laws one can set $H_{ij}=\delta_{ij}I_{n^2}$, giving $M=I_{n^3}$ and determinant one. This determinant describes the whole multiplication table. We need another matrix to test an individual element for invertibility.

![Two eight-by-eight block matrices showing the ordinary product has rank two and the point product rank four.](figures/multiplication-blocks.svg)

*Figure 1. Each shaded cell is a coefficient equal to one. The dividing lines mark the four output positions of a two-by-two matrix. In the ordinary product the repeated rows are visible directly.*

## Prompt 10

**Zvi:** Can you write the left tensor of the multiplication i.e.,

$$

        L \times A
    
$$

Note that $\times$ stands for the general matrix product.

**ChatGPT:**

Fix the left input $L$ and let the right input $A$ vary. Bilinearity gives a linear map $\lambda_L:A\mapsto L\times A$. Contracting the first input slot gives $(\lambda_L)^k{}_q=\sum_p T^k_{pq}V(L)_p$. Its $q$th column is the vector of $L\times e_q$. This supplies a direct construction even if the product is given by code and its tensor has never been written down.

## Prompt 11

**Zvi:** Now write $L$ as an $n^2\times n^2$ matrix.

**ChatGPT:**

If $u=V(L)$, the row of $[\lambda_L]$ for output $(i,j)$ is $u^\top H_{ij}$. Stack these rows in row-major order to obtain the requested $n^2\times n^2$ matrix. As a check, under ordinary multiplication by a two-by-two array with rows $(a,b)$ and $(c,d)$, the result is
$$
[\lambda_L]=\begin{pmatrix}a&0&b&0\\0&a&0&b\\c&0&d&0\\0&c&0&d\end{pmatrix}.
$$
Its determinant is $(ad-bc)^2$. Each column of the right operand undergoes the same two-dimensional transformation, accounting for the square.

## Prompt 12

**Zvi:** Now, if we'd like to know whether $A$ has an inverse $A^{-1}$ with respect to the product $\times$, what can we do?

**ChatGPT:**

Assume the algebra is finite dimensional, associative, and has a two-sided unit $u$. Form $\lambda_A$ and solve $\lambda_A V(B)=V(u)$. If $\det\lambda_A\ne0$, there is exactly one solution. To see why this right inverse also works on the left, observe that $A\times(B\times A-u)=0$ by associativity. Injectivity forces $B\times A=u$. Conversely a two-sided inverse supplies an inverse operator $\lambda_{A^{-1}}$ for $\lambda_A$. Thus the determinant test is necessary and sufficient. Without associativity, solve and check both equations directly.

## Prompt 13

**Zvi:** Now we can get all of linear algebra for a general matrix product. Compute the following: 
 
 
 Transform $L=[l_{i,j}]\in \mathbb{M}_{n^2,n^2}$ into variables: wherever $l_{i,j}\neq 0$, we write the variable $x_{i,j}$ in the matrix $X$. 
 
 
 Compute the formula $\det(X)$. 
 
 
 If $\det(X)(A)\neq 0$, then the matrix $A$ has an inverse.

**ChatGPT:**

Compute the symbolic matrix $L(x)$ at a generic element $x=\sum_p x_pe_p$. Its entries are the linear forms $L(x)_{kq}=\sum_p T^k_{pq}x_p$. Then $D(x)=\det L(x)$ is homogeneous of degree $n^2$, and $D(A)\ne0$ is precisely the unit test under the hypotheses above. You can temporarily put an independent variable in every structurally nonzero position, provided you substitute the original linear forms, including all repetitions and signs, before evaluating. For example the matrix in my preceding answer uses only four independent coordinates despite having eight occupied positions. Also, sampling the zero pattern at a particular $A$ can miss terms that vanish only at that sample. Associativity gives the additional identity $D(A\times B)=D(A)D(B)$.

## Prompt 14

**Zvi:** Let's look at the point product of two-by-two matrices. I'd like you to compute the left tensor $L$ and its determinant formula

**ChatGPT:**

Take $V(A)=(a,b,c,d)^\top$. Acting on $(s,t,u,v)^\top$ gives $(as,bt,cu,dv)^\top$. Consequently $\lambda_A=\mathrm{diag}(a,b,c,d)$ and $D(A)=abcd$. Every entry must be nonzero for the point inverse to exist. The inverse then has coordinates $(1/a,1/b,1/c,1/d)$ because the unit has four ones. For example the all-ones array itself is invertible for this law even though its ordinary two-by-two determinant vanishes.

## Prompt 15

**Zvi:** Can you write the eigenvalues and the eigenvectors for a general matrix $A$ using the point product?

**ChatGPT:**

Define an eigenmatrix by $A*X=\lambda X$ with $X\ne0$. In position $(i,j)$ the equation reads $(A_{ij}-\lambda)X_{ij}=0$. Thus the eigenvalues are the different entries of $A$, and the eigenspace for $\lambda$ consists of all arrays supported on positions carrying that value. The four coordinate arrays always supply an eigenbasis. If $a=d$ and neither $b$ nor $c$ equals $a$, the eigenspace for $a$ is exactly the two-dimensional space of diagonal arrays. The characteristic polynomial of the left action, with multiplicities, is $(t-a)(t-b)(t-c)(t-d)$.

## Prompt 16

**Zvi:** Can you write all the matrix products of two-by-two matrices that are bilinear and associative and have an identity element (a unit matrix)? Note that the unit matrix does not need to be the matrix $\bigl(\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\bigr)$; the unit depends on the definition of the product. For example, in the point product, the unit is the matrix $\bigl(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\bigr)$.

**ChatGPT:**

Work over a specified field $K$, for example $\mathbb R$. In the fixed basis of four coordinate arrays, here is an exhaustive description. Choose 64 coefficients $T^k_{ij}$ and four unit coordinates $u_i$ satisfying
$$
\sum_s T^s_{ij}T^k_{s\ell}=\sum_s T^s_{j\ell}T^k_{is},\qquad
\sum_i u_iT^k_{ij}=\sum_i u_iT^k_{ji}=\delta^k_j.
$$
Impose the first equation for every $i,j,\ell,k$ and the second for every $j,k$. Every solution gives a product by bilinear extension. Conversely testing associativity and the unit on basis elements forces exactly these equations. This answers the question for *all laws in the given coordinates*. Listing isomorphism classes is a different classification problem, where one identifies tables related by an invertible basis change. A semisimplicity assumption would exclude legitimate solutions.

## Prompt 17

**Zvi:** Can you give me a specific example?

**ChatGPT:**

Here is one with a short multiplication table. Encode the array with rows $(a,b),(c,d)$ by $a+b e+c f+d ef$ in $K[e,f]/(e^2,f^2)$. The variables commute, $ef$ survives, and a repeated $e$ or $f$ kills a monomial. Multiplying against the element with coordinates $(s,t,u,v)$ yields
$$
(as,\ at+bs,\ au+cs,\ av+bu+ct+ds).
$$
The last entry records both ways of making an $ef$ term from two first-degree terms. Associativity follows from polynomial multiplication in the quotient. The constant polynomial one has coordinates $(1,0,0,0)$, so its array is $E_{11}$.

## Prompt 18

**Zvi:** In your previous answer, you mentioned the general result of Wedderburn and Artin and claimed that there are only five different products. I think this example is not a field, and therefore it is not among the five Wedderburn–Artin examples?

**ChatGPT:**

Your objection identifies the missing hypothesis in the five-example claim. Wedderburn–Artin describes semisimple Artinian algebras as products of matrix algebras over division algebras. A matrix algebra itself can have zero divisors and nilpotent elements, so failure to be a field alone does not settle the question. Here the decisive witness is a nonzero **nilpotent two-sided ideal** $J=(e,f)$. Its square is the line spanned by $ef$ and its cube is zero. In fact the quotient by $J$ is $K$, and every element outside $J$ is invertible by a finite geometric sum. Thus $J$ is the unique maximal ideal. This example belongs to the requested family and lies outside the semisimple classification.

## Prompt 19

**Zvi:** Can you compute the determinant function for this product?

**ChatGPT:**

Read the coefficients of $(s,t,u,v)$ from the explicit product. They give
$$
\lambda_A=\begin{pmatrix}a&0&0&0\\b&a&0&0\\c&0&a&0\\d&c&b&a\end{pmatrix},\qquad D(A)=a^4.
$$
There is a structural reason the three other coordinates disappear from the determinant. Their contribution to multiplication increases monomial degree, moving down the triangular matrix in the ordered basis $1,e,f,ef$. The scalar part $a$ acts by $a$ at each of the four diagonal positions. The singular locus is precisely $a=0$, the ideal $J$ above.

## Prompt 20

**Zvi:** The unit element of the product is not what you claim, since the product is symmetric and the unit element is $\bigl(\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\bigr)$. And so, can you recompute?

**ChatGPT:**

Let's test the unit directly. In the encoding of Prompt 17 the ordinary identity array $I$ encodes $1+ef$. Multiplying it by $(a,b,c,d)$ gives $(a,b,c,d+a)$. The product is symmetric, but symmetry only says the result is the same from either side. The unit in those coordinates is $E_{11}$.

We can realize your intended unit $I$ by encoding $(a,b,c,d)$ as $a+be+cf+(d-a)ef$. Now $I$ encodes one. Multiplying in the quotient and decoding gives $(as,at+bs,au+cs,av+bu+ct+ds-as)$. Set $(s,t,u,v)=(1,0,0,1)$ and you recover $(a,b,c,d)$ exactly. In the left-action matrix only the bottom-left entry changes, from $d$ to $d-a$, so the determinant is still $a^4$.

## Prompt 21

**Zvi:** Can you write a formula for the inverse of the matrix $\bigl(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\bigr)$?

**ChatGPT:**

Using your preferred convention with unit $I$, the inverse has rows
$$
\begin{pmatrix}1/a & -b/a^2\\ -c/a^2 & 2/a-d/a^2+2bc/a^3\end{pmatrix},\qquad a\ne0.
$$
To derive it, write the encoded element as $a+N$ with $N=be+cf+(d-a)ef$. Since $N^2=2bc\,ef$ and $N^3=0$, the geometric sum terminates at $a^{-1}-a^{-2}N+a^{-3}N^2$. Decoding adds the constant coordinate $1/a$ to the coefficient of $ef$, which accounts for the second $1/a$ in the bottom-right entry. In the original $E_{11}$ convention that entry instead reads $-d/a^2+2bc/a^3$. At $a=0$ neither convention allows an inverse.

## Prompt 22

**Zvi:** So, can you fix your error and answer my previous question?
Can you write all the matrix products of two-by-two matrices that are bilinear and associative and have an identity element (a unit matrix)? Note that the unit matrix does not need to be the matrix $\bigl(\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\bigr)$; the unit depends on the definition of the product. For example, in the point product, the unit is the matrix $\bigl(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\bigr)$.

**ChatGPT:**

Yes. A way to generate **all** the products, with any prescribed nonzero identity array $U$, is to complete $u_0=U$ to a basis $u_0,u_1,u_2,u_3$. Set $u_0u_i=u_iu_0=u_i$. This fixes seven of the sixteen ordered basis products. For each of the remaining nine ordered pairs choose four scalars $c^k_{ij}$ and set $u_i u_j=\sum_{k=0}^3 c^k_{ij}u_k$. Keep exactly the choices for which
$$
\sum_{s=0}^3 c^s_{ij}c^k_{sh}=\sum_{s=0}^3 c^s_{jh}c^k_{is}
\quad (i,j,h=1,2,3;\ k=0,1,2,3).
$$
Here coefficients involving $u_0$ already have their forced unit values. This is a finite description by 36 parameters with explicit quadratic constraints. It is exhaustive because associativity is trilinear, so checking the 27 indicated triples suffices, and every omitted triple contains the unit. Each surviving table extends uniquely to arbitrary arrays by bilinearity. Let $U$ range over nonzero arrays to allow all possible identities. For fixed $U$ and a fixed basis completion there is exactly one table per product. If you also want products *up to isomorphism*, identify tables under invertible linear changes of coordinates carrying unit to unit. Both the point product and our nilpotent example pass the same test.

[Dialogue index](README.md)
