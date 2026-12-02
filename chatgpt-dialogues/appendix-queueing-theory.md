# Queueing Theory

*Mathematical Background Using AI Prompts · Dialogue 113 of 113*

**Learner:** How do exponential and Poisson distributions model a queue?

**ChatGPT:** Independent exponential interarrival times with rate $\lambda$ generate a Poisson counting process. In an $M/M/1$ queue, independent exponential services give downward transitions of rate $\mu$ whenever the queue is nonempty.

**Learner:** How do I derive its stationary distribution?

**ChatGPT:** Balance successive states: $\pi_n\lambda=\pi_{n+1}\mu$. When $\lambda<\mu$, normalization gives $\pi_n=(1-\lambda/\mu)(\lambda/\mu)^n$. At or above equality, the geometric sequence cannot be normalized.

[All ChatGPT dialogues](README.md)
