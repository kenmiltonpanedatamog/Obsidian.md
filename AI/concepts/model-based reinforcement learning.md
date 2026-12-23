# Model-Based Reinforcement Learning

**Model-based reinforcement learning** is a paradigm in which an [[ai agent]] learns or uses an internal transition/reward model of its environment to plan ahead via simulated experience, rather than learning solely from direct trial and error.

- Exemplified by Rich Sutton's **Dyna** architecture, which unifies real-experience updates with synthetic planning updates from a learned world model.
- Improves sample efficiency over purely model-free methods, but suffers if the model makes inaccurate step-by-step predictions ([[the one-step trap - rich sutton (2024)]]).
- Sutton advocates temporally abstract models using the [[options framework (temporal abstraction)|options framework]] and [[general value function (gvf)|GVFs]].

Related: [[reinforcement learning]], [[options framework (temporal abstraction)]], [[general value function (gvf)]], [[markov decision process (mdp)]], [[the one-step trap - rich sutton (2024)]]
Sources: [Stanford](https://web.stanford.edu), [Incomplete Ideas (Rich Sutton)](http://www.incompleteideas.net)
