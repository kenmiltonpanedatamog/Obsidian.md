# Markov Decision Process (MDP)

A **Markov Decision Process (MDP)** is a discrete-time mathematical framework $(\mathcal{S}, \mathcal{A}, \mathcal{P}, \mathcal{R}, \gamma)$ for sequential decision-making under uncertainty, where future transitions depend only on the current state and action (the Markov property).

- Forms the formal backbone of [[reinforcement learning]], defining states, actions, transition probabilities, scalar rewards, and a discount factor $\gamma$.
- **Semi-MDPs (SMDPs)** extend MDPs to variable-duration, temporally extended actions via the [[options framework (temporal abstraction)|options framework]].
- Used by Rich Sutton to formalize conditional predictions and planning via [[bellman equation|Bellman equations]] ([[mind is about conditional predictions - rich sutton (2000)]]).

Related: [[bellman equation]], [[options framework (temporal abstraction)]], [[pomdp (partially observable mdp)]], [[reinforcement learning]], [[mind is about conditional predictions - rich sutton (2000)]]
Sources: [Wikipedia](https://en.wikipedia.org), [Stanford](https://web.stanford.edu)
