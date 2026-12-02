# Cayley–Hamilton Theorem

*Algebra · Dialogue 45 of 113*

**Learner:** How can Cayley–Hamilton help compute $A^n$?

**ChatGPT:** If $\chi_A(t)$ is monic of degree $d$, divide $t^n$ by it. Evaluating the remainder at $A$ gives $A^n$ using powers only through $A^{d-1}$.

**Learner:** How does that help a vector recurrence?

**ChatGPT:** For $v_n=A^nv_0$, the matrix identity gives a scalar-coefficient recurrence shared by every coordinate. The minimal polynomial can shorten it.

[All ChatGPT dialogues](README.md)
