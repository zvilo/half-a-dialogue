# Recursion and Stochastic Processes

*Recursion and Induction · Dialogue 40 of 113*

**Learner:** What separates a martingale from a process with drift?

**ChatGPT:** An integrable adapted process is a martingale if its conditional expected next value equals its current value. In discrete time, sum the conditional expected increments to obtain its predictable drift.

**Learner:** Can we see both terms explicitly?

**ChatGPT:** For independent increments $X_i$ of mean $\\mu$, the partial sum equals $\\sum_{i\\le n}(X_i-\\mu)+n\\mu$. The first term is a martingale and the second the predictable part.

[All ChatGPT dialogues](README.md)
