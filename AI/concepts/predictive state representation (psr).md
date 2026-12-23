# Predictive State Representation (PSR)

A **Predictive State Representation (PSR)**, introduced by Littman, Sutton, and Singh (2001), models a dynamical system's state strictly as a vector of probabilities over future action-conditional tests (observation sequences), avoiding unobservable latent states.

- Unlike [[pomdp (partially observable mdp)|POMDP]] belief states, PSR states are grounded entirely in observable sensorimotor experience ([[symbol grounding problem]]).
- Any finite discrete POMDP with $k$ states can be represented by a linear PSR using at most $k$ tests.
- Forms the foundation for Sutton's **predictive representations hypothesis** ([[experience-oriented artificial intelligence - rich sutton (2007)]]).

Related: [[pomdp (partially observable mdp)]], [[general value function (gvf)]], [[symbol grounding problem]], [[experience-oriented artificial intelligence - rich sutton (2007)]]
Sources: [Wikipedia](https://en.wikipedia.org), [arXiv](https://arxiv.org)
