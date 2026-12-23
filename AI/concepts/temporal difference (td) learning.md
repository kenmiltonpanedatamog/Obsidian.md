# Temporal Difference (TD) Learning

**Temporal Difference (TD) learning**, introduced by Rich Sutton (1988), is an incremental prediction-learning method that updates a current [[value function]] estimate using later, successive predictions (**bootstrapping**) rather than waiting for final outcomes.

- Uses the TD error $\delta_t = R_{t+1} + \gamma V(S_{t+1}) - V(S_t)$ to learn "a guess from a guess," grounded when actual final outcomes arrive.
- Powered [[td-gammon]] ($\text{TD}(\lambda)$) and inspired off-policy control algorithms like [[q-learning]].
- Applies beyond rewards to predicting any sensorimotor signal ([[general value function (gvf)|GVFs]], [[14 principles of experience-oriented intelligence - rich sutton (2008)]]).

Related: [[reinforcement learning]], [[q-learning]], [[td-gammon]], [[value function]], [[general value function (gvf)]], [[eye on ai podcast 11 - rich sutton (2019)]]
Sources: [Incomplete Ideas (Rich Sutton)](http://www.incompleteideas.net), [Scholarpedia](http://www.scholarpedia.org)
