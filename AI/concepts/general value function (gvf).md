# General Value Function (GVF)

A **General Value Function (GVF)** extends standard [[value function|value functions]] in [[reinforcement learning]] to predict the expected cumulative value of *any* sensorimotor signal (cumulant)—not just external rewards—conditioned on a policy and a state-dependent continuation/termination function.

- Introduced alongside Sutton et al.'s (2011) **Horde** architecture, where parallel off-policy "demons" learn thousands of predictions from shared live experience.
- Turns agent knowledge into verifiable, grounded predictions ("nexting") rather than static human-curated databases.
- Combined with the [[options framework (temporal abstraction)|options framework]], GVFs form Rich Sutton's alternative to brittle one-step world models ([[the one-step trap - rich sutton (2024)]]).

Related: [[value function]], [[options framework (temporal abstraction)]], [[symbol grounding problem]], [[model-based reinforcement learning]], [[the one-step trap - rich sutton (2024)]]
Sources: [arXiv](https://arxiv.org), [Incomplete Ideas (Rich Sutton)](http://www.incompleteideas.net)
