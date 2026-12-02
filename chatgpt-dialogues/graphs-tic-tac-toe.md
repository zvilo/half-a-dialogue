# Tic-Tac-Toe

*Graph Algorithms · Dialogue 60 of 113*

**Learner:** How do I model Tic-Tac-Toe as a graph?

**ChatGPT:** Make a state out of the board and whose turn it is. Connect it to states reached by one legal move. Every move fills a cell, so this state graph has no directed cycles.

**Learner:** How do I adapt it to one dimension?

**ChatGPT:** Specify the board length and the run needed to win. Then mark terminal states and propagate their values backward by minimax. Changing the board length or run length changes the game.

[All ChatGPT dialogues](README.md)
