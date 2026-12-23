# Tree Search

**Tree search** is a planning and graph-exploration algorithm that maps future states and actions as branching paths from a root state to evaluate outcomes before choosing a move.

- **Minimax with alpha-beta pruning** powered Deep Blue (1997) to beat Kasparov at 100–200M positions/second, though it still relied on a human-tuned evaluation function ([[verification, the key to ai - rich sutton (2001)]]).
- **Monte Carlo Tree Search (MCTS)** paired with [[deep learning]] and [[value function]] networks conquered Go ($10^{170}$ states), scaling compute cleanly per [[the bitter lesson - rich sutton (2019)]].

Related: [[self-play]], [[value function]], [[td-gammon]], [[AI/concepts/the bitter lesson]], [[the bitter lesson - rich sutton (2019)]], [[verification, the key to ai - rich sutton (2001)]]
Sources: [IBM](https://www.ibm.com), [Wikipedia](https://en.wikipedia.org)
