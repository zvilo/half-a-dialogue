# Sums of Arithmetic Series

*Abstraction and Verification · Dialogue 31 of 113*

**Learner:** How do I sum an arithmetic progression?

**ChatGPT:** For $n$ terms from $a$ to $a+(n-1)d$, pair the sum with its reverse. Each pair contributes $2a+(n-1)d$, giving $2S=n[2a+(n-1)d]$.

**Learner:** What identity should I formalize in Lean?

**ChatGPT:** Use the doubled identity with integer or natural-number indices and prove it by induction on $n$. Separating the factor of two avoids truncation issues from natural-number division.

[All ChatGPT dialogues](README.md)
