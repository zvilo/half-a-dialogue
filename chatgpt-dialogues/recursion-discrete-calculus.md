# Discrete Calculus

*Recursion and Induction · Dialogue 37 of 113*

**Learner:** How can I sum $p(i)$ from $1$ to $m$ without looping up to $m$?

**ChatGPT:** Write $p(i)=\\sum_k c_k\\binom{i-1}{k}$, with $c_k=\\Delta^kp(1)$. Then $\\sum_{i=1}^m p(i)=\\sum_kc_k\\binom{m}{k+1}$ by the hockey-stick identity.

**Learner:** What is the preprocessing cost?

**ChatGPT:** For degree $d$, evaluate at $d+1$ points with Horner's rule and build the triangular difference table. Both cost $O(d^2)$ arithmetic operations. Exact bit complexity also depends on the coefficient sizes.

[All ChatGPT dialogues](README.md)
