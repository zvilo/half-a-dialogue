# Permutation Matrix

*High-Dimensional Geometry · Dialogue 83 of 113*

**Learner:** Why is a permutation matrix unitary?

**ChatGPT:** Its columns are a permutation of an orthonormal basis, so $P^*P=I$.

**Learner:** How can I find the least $k$ with $P^k=I$?

**ChatGPT:** Decompose the permutation into disjoint cycles. On a cycle of length $\ell$, the action returns to the identity exactly when $\ell$ divides $k$. Take the least common multiple of the cycle lengths.

[All ChatGPT dialogues](README.md)
