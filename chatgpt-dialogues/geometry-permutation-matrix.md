# Permutation Matrix

*High-Dimensional Geometry — Permutation Matrix*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what a permutation matrix is?

**ChatGPT:**

Imagine five numbered boxes. Move the contents of box 1 to box 2, box 2 to box 3, and box 3 back to box 1. Exchange the contents of boxes 4 and 5. This is the permutation $\sigma=(1\,2\,3)(4\,5)$.

I’ll use column vectors. Column $j$ tells us where the contents of box $j$ go, so $Pe_j=e_{\sigma(j)}$. For our example,

$$
P=\begin{pmatrix}
0&0&1&0&0\\
1&0&0&0&0\\
0&1&0&0&0\\
0&0&0&0&1\\
0&0&0&1&0
\end{pmatrix},
\qquad
P(a,b,c,d,e)^\top=(c,a,b,e,d)^\top.
$$

Each column has exactly one 1 because each item has a single destination. Each row has exactly one 1 because each destination receives a single item. All remaining entries vanish. These conditions characterize permutation matrices.

Notice the apparent reversal. Item 1 moves to position 2, while the new first coordinate comes from position 3. Reading columns tells you destinations and reading rows tells you sources. We will need that distinction when the entries become matrices.

## Prompt 2

**Zvi:** Are permutation matrices unitary?

**ChatGPT:**

Yes. The $(j,k)$ entry of $P^*P$ is the inner product of columns $j$ and $k$. These columns are $e_{\sigma(j)}$ and $e_{\sigma(k)}$. Their inner product is one if $j=k$ and zero otherwise, since $\sigma$ is injective. Hence $P^*P=I$. All entries are real, so $P^{-1}=P^\top$ as well.

There is a useful physical distinction here. Unitarity says that running the transformation backward is possible and preserves lengths and inner products. It makes no promise about how long you would have to run it **forward** to undo it. For example, the one-dimensional unitary $[e^{2\pi i\sqrt2}]$ never returns exactly to one at a positive integer time, because that would make $n\sqrt2$ an integer. A permutation has an additional property that guarantees an exact return.

## Prompt 3

**Zvi:** This means that there exists $n$ such that

$$

        P^n=I
    
$$

I'd like to compute the smallest $n>0$ such that $P^n=I$ for a given permutation matrix $P$ where $I$ is the identity matrix.

**ChatGPT:**

The extra property is that each basis vector travels around a finite cycle. Suppose the cycle lengths are $\ell_1,\ldots,\ell_s$, counting fixed points as cycles of length one. Then

$$
P^n=I\ \Longleftrightarrow\ \sigma^n(j)=j\text{ for every }j
\ \Longleftrightarrow\ \ell_a\mid n\text{ for every }a.
$$

The least positive solution, called the **order** of $P$, is $\mathrm{lcm}(\ell_1,\ldots,\ell_s)$.

Go back to the five boxes. After three moves the first three items are home, but the last two are exchanged. After four moves the last two are home, but the first three have advanced one position. Six is the first simultaneous return. A vector with equal entries in all five boxes would return after just one move, which explains why testing a single convenient vector can give a wrong answer for the matrix.

For an $N$-element permutation stored as a destination list, start at any unvisited index, mark successive destinations until you return, and accumulate the least common multiple of the lengths. This takes $N$ visits, plus integer arithmetic. Reading and validating a dense matrix takes $O(N^2)$ entry inspections.

## Prompt 4

**Zvi:** Can you provide a reference for this claim?

**ChatGPT:**

A reference already in your manuscript bibliography is David S. Dummit and Richard M. Foote, *Abstract Algebra*, third edition, Wiley, 2004, §1.3, “Symmetric Groups.” The relevant topics are disjoint cycles and the order of a permutation. I could check the bibliographic entry in the manuscript but could not independently check a page number in the book.

Here is the short bridge from that group-theoretic statement to the precise matrix claim. For any two permutations,

$$
P_\sigma P_\tau e_j=e_{\sigma(\tau(j))}=P_{\sigma\circ\tau}e_j.
$$

Equality on the basis gives equality of matrices. Also, $P_\sigma=I$ forces every index to be fixed. Thus this representation is faithful, and it preserves the **least** positive return time. That last point matters because a general representation can map a nonidentity element to the identity, shortening its order.

## Prompt 5

**Zvi:** Suppose that instead of having only ones and zeros in the permutation matrix $P$, I replace some of the ones with $i=\sqrt{-1}$, $-i$, or $-1$.
After the replacement, the matrix $P'$ is still unitary. Again, I'd like to compute the
smallest $n>0$ such that $P'^n=I$ for a given matrix $P'$ obtained in this way.

**ChatGPT:**

Consider what happens to a single item on its first trip home. Its location has been restored, but it carries a phase. Write $P'e_j=z_j e_{\sigma(j)}$, where each $z_j$ belongs to $\{1,i,-1,-i\}$. For a cycle $C$ of length $\ell$,

$$
(P')^\ell e_j=q_C e_j,\qquad q_C=\prod_{k\in C}z_k.
$$

It takes a whole number of laps to return to position $j$. After $a$ laps the phase is $q_C^a$. Thus the cycle contributes $\ell\,\mathrm{ord}(q_C)$, and the full answer is the least common multiple of these contributions. The possible multipliers for $1,-1,i,-i$ are respectively $1,2,4,4$.

Put phases $i,-1,1$ on the three-cycle and $i,-i$ on the two-cycle. The first product is $-i$ and the second is $1$. We get $\mathrm{lcm}(12,2)=12$. Notice how the two nontrivial phases on the short cycle cancel perfectly. Looking only at individual phase orders would miss that cancellation.

A useful check is that if $P$ has order $r$, then $(P')^r$ is diagonal with fourth roots of unity on its diagonal. Consequently $r\mid\mathrm{ord}(P')\mid 4r$.

## Prompt 6

**Zvi:** Can you write Python code that takes as input such a unitary matrix $P'$ and outputs the smallest $n>0$ such that $P'^n=I$?

**ChatGPT:**

Here is an exact implementation for your four allowed phases. I store $i^a$ as the exponent $a$ modulo four. A lap then adds small integers, and its phase order is $4/\gcd(4,a)$, including the case $a=0$.

~~~python
from math import gcd, lcm

def phase_order(P):
    rows = [list(row) for row in P]
    N = len(rows)
    if N == 0 or any(len(row) != N for row in rows):
        raise ValueError("Expected a nonempty square matrix")
    exponent = {1: 0, 1j: 1, -1: 2, -1j: 3}
    dest = [None] * N
    phase = [0] * N
    for r, row in enumerate(rows):
        cols = [j for j, z in enumerate(row) if z != 0]
        if len(cols) != 1:
            raise ValueError("Each row needs exactly one nonzero")
        j = cols[0]
        if dest[j] is not None or row[j] not in exponent:
            raise ValueError("Repeated column or invalid phase")
        dest[j], phase[j] = r, exponent[row[j]]

    seen = set()
    order = 1
    for start in range(N):
        if start in seen:
            continue
        j, length, a = start, 0, 0
        while j not in seen:
            seen.add(j)
            length += 1
            a = (a + phase[j]) % 4
            j = dest[j]
        order = lcm(order, length * (4 // gcd(4, a)))
    return order

P = [[0, 0, 1, 0, 0],
     [1j, 0, 0, 0, 0],
     [0, -1, 0, 0, 0],
     [0, 0, 0, 0, -1j],
     [0, 0, 0, 1j, 0]]
assert phase_order(P) == 12
assert phase_order([[0, 1j], [-1j, 0]]) == 2
assert phase_order([[-1j]]) == 4
~~~

The row check supplies exactly $N$ nonzero entries. Rejecting repeated columns guarantees all $N$ columns are occupied. That explains why the traversal always closes a cycle. The code deliberately rejects a measured phase merely close to $i$. Rounding it would solve a different exact-order problem.

## Prompt 7

**Zvi:** Now suppose that instead of replacing the ones with $i$, $-i$, or $-1$, I replace them with unitary matrices from the set $U=\{U_1,\dots,U_k\}$, where each $U_i$ is a $d\times d$ unitary matrix of finite order

$$

        \mathrm{ord}(U_i)= n_i.
    
$$

Clearly, we replace each $0$ with the $d\times d$ zero matrix.
Denote the result of this replacement by $M_U$.
I'd like to compute the smallest $n>0$ such that $M_U^n=I$ for a given matrix $M_U$ obtained in this way.

**ChatGPT:**

Now the item in a box is a vector $v\in\mathbb C^d$. Denote the block in column $j$ and row $\sigma(j)$ by $B_j$. The action is

$$
M_U(e_j\otimes v)=e_{\sigma(j)}\otimes B_jv.
$$

For a cycle $C=(j_0\,j_1\,\ldots\,j_{\ell-1})$, a full lap from $j_0$ applies

$$
W_C=B_{j_{\ell-1}}\cdots B_{j_1}B_{j_0}.
$$

The first operation is on the right. Start one stop later and the product becomes $B_{j_0}W_CB_{j_0}^{-1}$. Thus all starting positions on this cycle have conjugate lap products and the same order.

Any identity power must first restore every position. After $a$ laps it must also restore every internal vector, which is equivalent to $W_C^a=I_d$. Therefore

$$
\mathrm{ord}(M_U)=\mathrm{lcm}_{C}\bigl(|C|\,\mathrm{ord}(W_C)\bigr),
$$

with infinite answer whenever any lap product has infinite order.

If the blocks commute, raising a lap product to the least common multiple of the individual orders kills every factor. Without commutativity, collecting equal factors may be illegal. Even knowing that every block squares to the identity leaves the order of their product undetermined.

## Prompt 8

**Zvi:** Can you give me an example where $n$ is infinite?

**ChatGPT:**

Take two reflections with rational entries,

$$
U_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
U_2=\frac15\begin{pmatrix}3&4\\4&-3\end{pmatrix}.
$$

Both are real symmetric and square to $I_2$. Send box 1 to box 2 through $U_1$ and box 2 back through $U_2$. Then

$$
M=\begin{pmatrix}0&U_2\\U_1&0\end{pmatrix},
\qquad M^2=\begin{pmatrix}U_2U_1&0\\0&U_1U_2\end{pmatrix}.
$$

The first lap gives $W=U_2U_1=\tfrac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}$. This rotation has trace $6/5$.

Why does that small fraction settle the matter? If $W$ had finite order, its eigenvalues would be roots of unity. Each would be an algebraic integer, being a root of a monic polynomial $X^m-1$. Their sum would also be an algebraic integer. A rational algebraic integer must be an integer by the rational root theorem. But $6/5$ is not an integer. Hence $W$, and therefore $M$, has infinite order.

We needed no numerical estimate of the rotation angle. Exact rational arithmetic detected an irrational fraction of a turn.

## Prompt 9

**Zvi:** Is there a way to compute if $n$ is finite or not?

**ChatGPT:**

Yes, when the matrix entries are supplied as exact algebraic numbers with effective arithmetic. For measured entries, the distinction between exact and approximate return is fundamental.

For each lap matrix $W$, unitarity gives an orthonormal eigenbasis. Thus finite order is equivalent to every eigenvalue being a root of unity. Here is a terminating test that also computes the order.

1. Compute the characteristic polynomial over a number field $K$ containing the entries. Put $D=d[K:\mathbb Q]$. Each eigenvalue has degree over $\mathbb Q$ at most $D$, by the tower law.
2. A primitive $m$th root has degree $\varphi(m)$ over $\mathbb Q$. It suffices to check $1\le m\le 2D^2$. Indeed, $\varphi(m)^2/m$ is a product of factors $p^{a-2}(p-1)^2$ over prime powers $p^a$ exactly dividing $m$. Every factor is at least one except for $2^1$, which contributes $1/2$.
3. For each candidate $m$, take the polynomial gcd of the remaining characteristic polynomial with the cyclotomic polynomial $\Phi_m$. Whenever the gcd has positive degree, record $m$ and divide out the gcd repeatedly until no common factor remains. A nonconstant remainder after all tests proves infinite order. Otherwise the least common multiple of recorded orders is the lap order.

For rational $2\times2$ matrices, $D=2$ and the only possibilities for individual eigenvalue orders are $1,2,3,4,6$. This makes the algorithm quite small in our example. For large fields the bound can be expensive.

At finite precision, rotations by rational and irrational fractions of a turn occur arbitrarily close together. A tolerance can certify a small residual for a specified power. By itself it cannot certify exact periodicity.

## Prompt 10

**Zvi:** Assume that $n= \infty$. Let $\mathit{Orb}=\{M_U^i: i\in \mathbb{N}\}$. Is $\mathit{Orb}$ finite?

**ChatGPT:**

The orbit of **matrices** is countably infinite. If two distinct exponents $a<b$ gave $M_U^a=M_U^b$, left multiplication by $M_U^{-a}$ would give $M_U^{b-a}=I$. That contradicts the hypothesis. It makes no difference whether your natural numbers start at zero or one.

The intriguing part is that the orbit can still return arbitrarily close to the identity. The unitary group in finite dimension is compact. Cover it by finitely many balls of radius $\varepsilon/2$ in operator norm. Among sufficiently many powers, two must fall in the same ball. Then

$$
\|M_U^{b-a}-I\|=\|M_U^b-M_U^a\|<\varepsilon.
$$

This also explains how a simulation can suggest a period where no exact period exists. A finite orbit of a **particular state** is another possibility. For instance, adjoining a one-dimensional identity block to the infinite-order example leaves a fixed vector while the matrix powers remain distinct.

## Prompt 11

**Zvi:** But in the example with $2\times 2$ blocks and one 2-cycle,

$$

        M_U=\left[\begin{array}{cc}
            U_1 & 0 \\
             0& U_2
        \end{array}\right]
    
$$

is the orbit finite?

**ChatGPT:**

Yes, the matrix you displayed has a finite orbit. Look at its first block column. A vector initially in box 1 stays in box 1. The same holds for box 2. The underlying permutation is $(1)(2)$, two fixed points. Its powers are

$$
\begin{pmatrix}U_1&0\\0&U_2\end{pmatrix}^k
=\begin{pmatrix}U_1^k&0\\0&U_2^k\end{pmatrix}.
$$

Hence the orbit has exactly $\mathrm{lcm}(n_1,n_2)$ elements. For our two reflections the only powers are the identity and the displayed matrix itself.

![Two separate self-loops apply one reflection per box. A two-cycle alternates reflections and produces an infinite-order rotation after each lap.](figures/permutation-block-cycles.svg)

Read the arrows from the box you occupy. In the right panel a vector starting at 1 experiences $U_1$ first, then $U_2$. At time two its location has returned but its direction has rotated. In the left panel that same vector experiences $U_1$ twice and is restored exactly. The placement of the zeros determines whether the reflections ever act on the same vector.

## Prompt 12

**Zvi:** What is the connection between $M_U$ and quantum computing?

**ChatGPT:**

Think of a position register and a data register. A basis state $|j\rangle$ labels a box. The internal state $|\psi\rangle$ holds its data. Your transformation can be implemented in two conceptual steps,

$$
M_U=(P_\sigma\otimes I_d)
\left(\sum_j |j\rangle\langle j|\otimes B_j\right).
$$

First apply the gate selected by the position, then permute the positions reversibly. On a superposition, all branches evolve coherently. For two positions labeled $0,1$, use $B_0=I$, $B_1=X$ where $X$ flips a qubit, and swap positions. The input $(|0\rangle+|1\rangle)|0\rangle/\sqrt2$ becomes

$$
\frac{|1\rangle|0\rangle+|0\rangle|1\rangle}{\sqrt2}.
$$

This is entangled. Measuring the position now determines the data bit even though either bit by itself is uniformly random.

There is also a limitation. Each output position has just one predecessor, so repeated applications simply permute the probabilities of whole position blocks. To make different position paths interfere, add a gate that mixes positions. And an efficient circuit needs efficient descriptions of the permutation and the selected gates. A huge table of unrelated blocks does not automatically provide one.

## Prompt 13

**Zvi:** Is Shor's algorithm related to $M_U$?

**ChatGPT:**

Yes. The order-finding part of Shor’s factoring algorithm uses a particularly structured permutation matrix. For a chosen $a$ coprime to $N$, modular multiplication acts by

$$
V_a|x\rangle=|ax\bmod N\rangle,\qquad 0\le x<N.
$$

Coprimality gives an inverse. If the register has extra basis states, we can fix them. The orbit starting at $|1\rangle$ returns precisely when $a^r\equiv1\pmod N$. This one cycle determines the whole order because that congruence also restores every $x$.

For $N=15$ and $a=2$ the cycle is $1\to2\to4\to8\to1$. Its Fourier modes have fourth roots of unity as eigenvalues. Phase estimation on $|1\rangle$ can reveal fractions $s/4$. An outcome $2/4$ reduces to $1/2$, so one sample may provide only a divisor of the order. Check candidates by modular exponentiation and repeat as necessary.

With $r=4$, the two gcd calculations give $\gcd(2^2-1,15)=3$ and $\gcd(2^2+1,15)=5$. Generally this step needs even $r$ and $a^{r/2}\not\equiv-1\pmod N$.

Your blocks add an internal phase after a lap. On a cycle of length $\ell$, a lap eigenvalue $\mu$ gives step eigenvalues satisfying $\lambda^\ell=\mu$, by propagating an eigenvector around the cycle. Shor’s clean periodic case has $\mu=1$. Its efficiency also depends on implementing large powers by modular repeated squaring.

## Prompt 14

**Zvi:** What is the connection between $M_U$ and knot theory?

**ChatGPT:**

Close a braid by connecting each bottom position to the corresponding top position. Follow a strand. One pass through the braid takes you from $j$ to $\sigma(j)$, so the cycles of the endpoint permutation are exactly the link components. Your lap product now has a natural interpretation as the transformation accumulated while traveling once around a component.

There is an immediate test of how much information survives. The two-strand braids $\sigma_1$ and $\sigma_1^3$ both exchange endpoints. Their closures are an unknot and a trefoil respectively. The permutation counts one component in both cases and loses the crossing information that distinguishes the knots.

Can blocks retain some of it? Assign a unitary matrix $R_i$ to each elementary crossing, with the inverse for the reverse crossing. To give a braid representation they must satisfy

$$
R_iR_{i+1}R_i=R_{i+1}R_iR_{i+1},\qquad
R_iR_j=R_jR_i\quad (|i-j|>1).
$$

For a concrete example take $R_i=qP_{(i\,i+1)}$ with $|q|=1$. The relations hold because both sides have the same scalar power and the same permutation. A braid word then records its signed crossing sum through the factor $q^w$. This distinguishes the two braid words when $q^2\ne1$.

But adding a strand and a single positive or negative crossing can preserve the closed link while changing $w$ by one. Even the identity one-strand braid and the single crossing on two strands close to the same unknot. This is why a braid representation alone does not give a link invariant. One needs a quantity unchanged under conjugation and both Markov stabilizations, often obtained through a suitably normalized trace. The strongest conclusion available for arbitrary block assignments is the transport calculation along a chosen diagram. Invariance requires checking what happens when that diagram changes.

[Dialogue index](README.md)
