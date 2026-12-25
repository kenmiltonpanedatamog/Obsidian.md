# Fourteen Declarative Principles of Experience-Oriented Intelligence — Rich Sutton (April 24, 2008)

A crisp 14-point manifesto summarizing Rich Sutton's computational architecture for [[ai agent|experience-oriented agents]], framed at the computational abstraction level of [[marr's levels of analysis]].


Source: [Incomplete Ideas (PDF)](http://www.incompleteideas.net/RLAIcourse2009/principles2.pdf) | Raw: [[raw/14PrinciplesOfEOAI.txt]]

---

## 1. Goals, State, and Reactive Action
- **1. [[the reward hypothesis]]:** All goals reduce to maximizing expected cumulative scalar reward ("learning is adaptive optimal control" in an [[markov decision process (mdp)|MDP]]).
- **2. State is constructed:** The mind continually updates an internal state representation from sensation, action, and prior state.
- **3. All behavior is reactive:** Action happens at the fastest timescale via a moment-by-moment policy; longer-horizon cognition informs thinking, not direct execution.
- **4. Values matter more than rewards:** Efficient agents compute [[value function|value functions]], treating high-value states as subgoals.

## 2. Prediction, Planning & Continual Learning
- **5–6. Thought is imagined experience:** The agent learns a multi-timescale predictive world model; learning (from real experience) and planning (from simulated experience) are fundamentally the same process ([[model-based reinforcement learning]]).
- **7–8. Knowledge is prediction, not POMDP beliefs:** World knowledge consists of outcome predictions for temporally extended policies ([[options framework (temporal abstraction)|options]]); state should stay grounded in experience rather than [[bayesian inference|Bayesian]]/[[pomdp (partially observable mdp)|POMDP]] latent beliefs.
- **9–10. One continual TD algorithm:** [[temporal difference (td) learning|TD learning]] applies to *any* signal—not just reward ([[general value function (gvf)|GVFs]])—running continually across all timescales.

## 3. Representation Discovery & Intrinsic Motivation
- **11–12. Linear combination over sculpted features:** Linear policy/value functions suffice atop rich independent predictive and non-predictive ("micro-stimuli") state variables sculpted by discovery processes.
- **13. Learning feels good:** Balances [[exploration vs exploitation]] via intrinsic reward for learning itself.
- **14. Options are abstractions:** Options are conceptual abstractions, not executed data structures (built from two core loops: state update and reactive policy).

---

## Concept Index
- **Reinforcement Learning Core:** [[the reward hypothesis]], [[markov decision process (mdp)]], [[value function]], [[temporal difference (td) learning]], [[general value function (gvf)]], [[options framework (temporal abstraction)]], [[model-based reinforcement learning]], [[exploration vs exploitation]]
- **Architecture & Philosophy:** [[marr's levels of analysis]], [[predictive state representation (psr)]], [[pomdp (partially observable mdp)]], [[bayesian inference]]
