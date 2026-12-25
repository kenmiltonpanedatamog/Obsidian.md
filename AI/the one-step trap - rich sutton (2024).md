# The One-Step Trap — Rich Sutton (July 18, 2024)

A concise critique warning against assuming an [[ai agent]] can learn a single-step transition world model and "roll it out" iteratively to predict long-term consequences.


Source: [Incomplete Ideas](http://www.incompleteideas.net/IncIdeas/OneStepTrap.html) | Raw: [[raw/OneStepTrap.txt]]

---

## 1. Why One-Step World Models Fail
- **Compounding errors:** While perfect one-step models would yield perfect long-term rollouts, any realistic imperfection accumulates exponentially across multi-step predictions.
- **Exponential stochastic branching:** In stochastic worlds or policies, rolling out future states creates an exploding tree of possibilities rather than a single trajectory—making long-horizon rollouts computationally infeasible.
- **Widespread vulnerability:** Sutton notes this trap pervades [[pomdp (partially observable mdp)|POMDPs]], [[bayesian inference|Bayesian analyses]], [[control theory]], and compression theories of AI.

## 2. Sutton's Alternative: Temporal Abstraction
- **Temporally abstract world models:** Replace one-step rollouts with multi-timescale predictions using the [[options framework (temporal abstraction)|options framework]] (Sutton, Precup & Singh, 1999), [[general value function (gvf)|General Value Functions (GVFs)]] (Horde, 2011), and reward-respecting subtasks (2023) in [[model-based reinforcement learning]].

---

## Concept Index
- **Reinforcement Learning & Planning:** [[model-based reinforcement learning]], [[options framework (temporal abstraction)]], [[general value function (gvf)]], [[markov decision process (mdp)]], [[pomdp (partially observable mdp)]]
- **Probability & Control:** [[bayesian inference]], [[control theory]], [[ai agent]]
