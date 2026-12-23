# Value Function

A **value function** is a mathematical or neural mapping in [[reinforcement learning]] that estimates the expected cumulative discounted future reward from a state (or state-action pair) under a given policy in a [[markov decision process (mdp)|MDP]].

- Replaces hand-coded heuristics with learned positional judgment via [[self-play]] (AlphaGo) or [[td-gammon|TD learning]], solved recursively via [[bellman equation|Bellman equations]].
- Guides [[tree search]] by evaluating future states without searching to termination.
- Generalized by [[general value function (gvf)|GVFs]] to predict *any* outcome-conditional sensorimotor signal, not just reward ([[mind is about conditional predictions - rich sutton (2000)]]).

Related: [[reinforcement learning]], [[markov decision process (mdp)]], [[bellman equation]], [[general value function (gvf)]], [[self-play]], [[the bitter lesson - rich sutton (2019)]]
Sources: [Google DeepMind](https://deepmind.google), [Incomplete Ideas (Rich Sutton)](http://www.incompleteideas.net)
