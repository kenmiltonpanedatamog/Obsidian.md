# POMDP (Partially Observable MDP)

A **Partially Observable Markov Decision Process (POMDP)** generalizes a standard [[markov decision process (mdp)|MDP]] to environments where an [[ai agent|agent]] cannot observe the true underlying state directly, receiving only noisy or incomplete observations.

- Maintains a **belief state**—a probability distribution over possible true states updated via [[bayesian inference]] after each action and observation.
- Enables active information-gathering policies, though exact planning is computationally intractable (often PSPACE-complete) as state spaces grow.
- Cited in [[the one-step trap - rich sutton (2024)]] as a domain that frequently relies on unscalable one-step transition models.

Related: [[markov decision process (mdp)]], [[bayesian inference]], [[model-based reinforcement learning]], [[control theory]], [[the one-step trap - rich sutton (2024)]]
Sources: [Wikipedia](https://en.wikipedia.org), [University of Utah](https://www.cs.utah.edu)
