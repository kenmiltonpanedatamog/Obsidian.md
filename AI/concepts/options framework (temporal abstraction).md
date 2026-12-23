# Options Framework (Temporal Abstraction)

The **options framework**, introduced by Sutton, Precup, and Singh (1999), models **temporal abstraction** in [[reinforcement learning]] by generalizing single-step actions into multi-step "options" defined by $\langle I, \pi, \beta \rangle$ (initiation set, internal policy, termination condition).

- Any [[markov decision process (mdp)|MDP]] with options forms an embedded **Semi-Markov Decision Process (SMDP)** across variable timescales.
- Avoids compounding error and exponential branching from naive step-by-step rollouts ([[the one-step trap - rich sutton (2024)]]).
- Pairs with [[general value function (gvf)|GVFs]] and outcome-conditional predictions ([[mind is about conditional predictions - rich sutton (2000)]]).

Related: [[markov decision process (mdp)]], [[general value function (gvf)]], [[model-based reinforcement learning]], [[mind is about conditional predictions - rich sutton (2000)]], [[the one-step trap - rich sutton (2024)]]
Sources: [Incomplete Ideas (Rich Sutton)](http://www.incompleteideas.net), [UC Berkeley](https://people.eecs.berkeley.edu)
