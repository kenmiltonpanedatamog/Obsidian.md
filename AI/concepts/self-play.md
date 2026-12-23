# Self-Play

**Self-play** is a reinforcement learning paradigm in which an [[ai agent]] learns strategies by repeatedly competing against copies or prior iterations of itself rather than imitating human game records.

- Creates an automatic curriculum: as the agent improves, its opponent grows equally stronger, enabling systems like AlphaZero to master chess and Go from rules alone.
- Works alongside [[tree search]] to train a neural [[value function]] and policy via trial and error.
- Highlighted in [[the bitter lesson - rich sutton (2019)]] as a general compute-scaling mechanism that surpassed decades of human game-specific engineering.

Related: [[value function]], [[tree search]], [[AI/concepts/the bitter lesson]], [[post-training]], [[the bitter lesson - rich sutton (2019)]]
Sources: [Google DeepMind](https://deepmind.google), [arXiv](https://arxiv.org)
