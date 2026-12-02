# Why Don't Snakes Have Legs?

*Energy, Climate, and Life · Dialogue 109 of 113*

**Learner:** How do I find the shortest route from any of several possible starting cells?

**ChatGPT:** Use multi-source breadth-first search on the unweighted grid: enqueue every start at distance zero and expand legal moves through unblocked cells. The first visit to the exit gives the minimum over starts.

**Learner:** Why does adding a super-source work?

**ChatGPT:** Connect the new vertex to each start. Every route from the new source begins with one added edge, so its shortest distance is exactly one more than the desired distance. This is a model of the grid puzzle in the prompt block.

[All ChatGPT dialogues](README.md)
