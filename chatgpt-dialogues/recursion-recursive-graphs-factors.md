# Recursive Graphs and Factors

*Recursion and Induction — Recursive Graphs and Factors*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Do you know what a recursive graph is?

**ChatGPT:**

For a fractal graph use a base graph, a rule for making copies and a precise rule for connecting or identifying their boundaries. In computability theory “recursive graph” can separately mean one with a decidable adjacency relation.

## Prompt 2

**Zvi:** I am interested in the Koch graph, or fractal graphs. For example, we can think about the Sierpiński carpet as a matrix or a graph. Can you define it?

**ChatGPT:**

For the level-$n$ carpet graph, keep cells with coordinates whose paired ternary digits never equal $(1,1)$. Join two retained cells when they share a side. Refining a cell then keeps eight of its nine children.

## Prompt 3

**Zvi:** In the definition of the vertex set $V_n$ and the edge set $E_n$, you forgot to mention that $i,j\in \mathbb{N}$ are integers.

**ChatGPT:**

Yes. The coordinates are integers in $\{0,\ldots,3^n-1\}$, and each is written using exactly $n$ ternary digits with leading zeros. Among retained cells, Manhattan distance one defines the edges.

## Prompt 4

**Zvi:** According to your formula,

$$

    G_{n+1}=\bigoplus_{(i,j)\in \{0,1,2\}^2\setminus\{(1,1)\}}G_n(i,j).
    
$$

Can you use this formula to compute the characteristic polynomial and the eigenvalues of $G_{n}$?

**ChatGPT:**

For disjoint copies the polynomial would be the eighth power of the previous polynomial. The actual graph also has a boundary-edge matrix $B_n$, giving $\det(\lambda I-I_8\otimes A_n-B_n)$. Already $G_1$ forms the cycle $C_8$ with eigenvalues $2\cos(2\pi j/8)$, whereas eight isolated copies of a single vertex would have only zero eigenvalues.

[Dialogue index](README.md)
