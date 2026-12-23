# Bellman Equation

A **Bellman equation** recursively decomposes a multi-stage decision problem—formalized as a [[markov decision process (mdp)|Markov Decision Process]]—by expressing a state's [[value function|value]] as the immediate reward plus the discounted value of successor states.

- **Expectation equations** evaluate a fixed policy $\pi$; **optimality equations** apply a $\max$ over actions to find the optimal policy $v_*$ or $q_*$.
- Underpins dynamic programming (value/policy iteration) and temporal-difference updates in [[reinforcement learning]] and [[td-gammon]].
- Rich Sutton notes outcome-conditional predictions take the exact recursive form required by Bellman equations in MDPs and SMDPs ([[mind is about conditional predictions - rich sutton (2000)]]).

Related: [[markov decision process (mdp)]], [[value function]], [[reinforcement learning]], [[options framework (temporal abstraction)]], [[mind is about conditional predictions - rich sutton (2000)]]
Sources: [Wikipedia](https://en.wikipedia.org), [DataCamp](https://www.datacamp.com)
