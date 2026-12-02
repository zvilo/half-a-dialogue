# Backgammon and Stochastic Dynamic Programming

*Graph Algorithms · Dialogue 67 of 113*

**Learner:** How does the backgammon bear-off phase become dynamic programming?

**ChatGPT:** Represent the position by checker counts at each point. At a pre-roll state, average over dice outcomes. Within each outcome optimize over the legal sequences of moves.

**Learner:** What should I retain if I care about who wins?

**ChatGPT:** Expected rolls to finish answers one objective. For a race use the two positions and whose turn it is, or combine finish-time distributions when the players' remaining positions evolve independently.

[All ChatGPT dialogues](README.md)
