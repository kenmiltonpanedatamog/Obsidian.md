# Q-Learning

**Q-learning**, introduced by Christopher Watkins (1989), is a model-free, off-policy [[temporal difference (td) learning|TD]] control algorithm that learns the optimal action-value function $Q^*(s,a)$—the expected discounted return of taking action $a$ in state $s$ and acting optimally thereafter.

- Updates via $Q(s_t, a_t) \leftarrow Q(s_t, a_t) + \alpha[R_{t+1} + \gamma \max_a Q(s_{t+1}, a) - Q(s_t, a_t)]$, approximating optimal control without knowing the environment's transition model.
- Bridges [[bellman equation|Bellman optimality]] and incremental trial-and-error [[reinforcement learning]].
- Mentioned alongside TD learning in Sutton's historical arc ([[eye on ai podcast 11 - rich sutton (2019)]]).

Related: [[temporal difference (td) learning]], [[reinforcement learning]], [[markov decision process (mdp)]], [[bellman equation]], [[eye on ai podcast 11 - rich sutton (2019)]]
Sources: [UCL](https://www.ucl.ac.uk), [Scholarpedia](http://www.scholarpedia.org)
