# Mind Is About Conditional Predictions — Rich Sutton (March 21, 2000)

An essay proposing that mental activity and human concepts are fundamentally **conditional predictions**—specifically predictions conditioned on state, policy, and triggering outcomes—formalized within [[markov decision process (mdp)|MDPs]] and [[reinforcement learning]].


Source: [Incomplete Ideas](http://www.incompleteideas.net/IncIdeas/ConditionalPredictions.html) | Raw: [[raw/ConditionalPredictions.txt]]

---

## 1. Predictions as the Core of Mind
- **Hypothetical, policy-conditional knowledge:** Beliefs about the world are predictions about what happens *if* we act a certain way (e.g., how long driving to work takes), including one-step transition/reward predictions and full-policy [[value function|value functions]] in a [[markov decision process (mdp)|Markov Decision Process (MDP)]].
- **Outcome conditioning:** Generalizes action- and policy-conditional predictions by conditioning on a terminating event or **outcome** (e.g., state when finishing grad school, selling a stock, or dice stopping)—mirroring the [[options framework (temporal abstraction)|options framework]] (Sutton, Precup & Singh, 1999).

## 2. Advantages for Knowledge Representation & Planning
- **Mechanically grounded semantics:** Outcome-conditional predictions can be verified automatically without human interpretation by executing the policy until the trigger event occurs and comparing predicted vs. actual outcomes ([[symbol grounding problem]]).
- **Direct fit for planning:** Outcome-conditional forms match the recursive structure of [[bellman equation|Bellman equations]] in MDPs and semi-MDPs (SMDPs).
- **Compactness under non-independence:** Predicting *"the bus will arrive by 1:00"* via outcome conditioning avoids naive independent time-slot probabilities that fail to capture temporal dependencies (if it's 12:55 and no bus came, arrival by 1:00 is certain).

---

## Concept Index
- **Reinforcement Learning & Planning:** [[markov decision process (mdp)]], [[bellman equation]], [[value function]], [[options framework (temporal abstraction)]], [[reinforcement learning]]
- **Epistemology & Representation:** [[symbol grounding problem]], [[mind is about information - rich sutton (2001)]], [[the one-step trap - rich sutton (2024)]]
