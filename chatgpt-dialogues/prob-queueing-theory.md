# Queueing Theory

*Probability · Dialogue 74 of 113*

**Learner:** What does an $M/M/1$ queue assume?

**ChatGPT:** Arrivals form a Poisson process of rate $\lambda$, service times are independent exponentials of rate $\mu$, and there is one server. For $\rho=\lambda/\mu<1$, the stationary count has mass $(1-\rho)\rho^k$.

**Learner:** What is the moment generating function?

**ChatGPT:** Sum the geometric series for $\rho e^t<1$ to get $(1-\rho)/(1-\rho e^t)$. Differentiating at zero gives mean $\rho/(1-\rho)$.

[All ChatGPT dialogues](README.md)
