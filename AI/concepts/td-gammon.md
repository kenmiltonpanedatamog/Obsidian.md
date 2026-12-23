# TD-Gammon

**TD-Gammon** is a landmark 1990s backgammon program created by Gerald Tesauro at IBM that reached world-champion play by combining neural networks, [[self-play]], and **Temporal-Difference (TD) learning** ($\text{TD}(\lambda)$) pioneered by Rich Sutton.

- Unlike Monte Carlo methods that wait until game end, TD learning bootstraps by minimizing the difference between consecutive board-state [[value function]] predictions.
- Learned its own positional evaluation from scratch through hundreds of thousands of self-play games.
- Cited in [[verification, the key to ai - rich sutton (2001)]] as surpassing [[tree search|Deep Blue]] in autonomous verification because it improved its own scoring function.

Related: [[reinforcement learning]], [[self-play]], [[value function]], [[tree search]], [[verification, the key to ai - rich sutton (2001)]]
Sources: [Scholarpedia](http://www.scholarpedia.org), [Wikipedia](https://en.wikipedia.org)
