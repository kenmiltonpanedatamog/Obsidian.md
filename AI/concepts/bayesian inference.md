# Bayesian Inference

**Bayesian inference** is a statistical framework that uses **Bayes' theorem**—$P(H|E) = \frac{P(E|H)P(H)}{P(E)}$—to update the probability of a hypothesis ($H$) from an initial prior as new evidence ($E$) is observed.

- Each updated posterior distribution becomes the new prior for future observations, enabling principled reasoning under uncertainty.
- Drives belief-state updates in [[pomdp (partially observable mdp)|POMDPs]] and probabilistic world models.
- Mentioned in [[the one-step trap - rich sutton (2024)]] as one of the paradigms that often fall into computationally infeasible one-step transition rollouts.

Related: [[pomdp (partially observable mdp)]], [[model-based reinforcement learning]], [[control theory]], [[the one-step trap - rich sutton (2024)]]
Sources: [Wikipedia](https://en.wikipedia.org), [BetterExplained](https://betterexplained.com)
