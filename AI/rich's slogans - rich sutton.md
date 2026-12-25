# Rich's Slogans — Rich Sutton

A concise collection of ten research aphorisms curated by Rich Sutton (University of Alberta RLAI lab) to guide day-to-day AI and [[reinforcement learning]] research.


Source: [Incomplete Ideas](http://incompleteideas.net/rlai.cs.ualberta.ca/RLAI/richsprinciples.html) | Raw: [[raw/RichsSlogans.txt]]

---

## 1. Agent-Centric Design & Verification
- **"Take the agent's point of view"** and **"Experience is the data of AI":** Center the agent's live stream of sensations and actions rather than external human assumptions ([[experience-oriented artificial intelligence - rich sutton (2007)]], [[subjective knowledge - rich sutton (2001)]]).
- **"Don't ask the agent to achieve what it can't measure"** / **"Don't ask the agent to know what it can't verify"** / **"Set measurable goals for subparts of the agent":** Tie knowledge and subgoals to autonomous [[verification - rich sutton (2001)|verification]] and measurable signals ([[general value function (gvf)|GVFs]]).

## 2. Methodological Discipline & Modeling Priors
- **"Approximate the solution, not the problem (no special cases)"** and **"Drive from the problem":** Avoid distorting problem definitions for algorithmic convenience; echo [[the bitter lesson]] by keeping formulations general.
- **"[[discriminative vs generative models|Discriminative models are usually better than generative models]]":** Favor direct decision/prediction mappings over modeling full data distributions when the goal is action or classification.
- **"Work by orthogonal dimensions. Work issue by issue"** and **"Work on ideas, not software":** Isolate independent research variables and prioritize conceptual clarity over premature engineering.

---

## Concept Index
- **AI & Modeling Principles:** [[reinforcement learning]], [[the bitter lesson]], [[discriminative vs generative models]], [[general value function (gvf)]], [[symbol grounding problem]]
- **Related Sutton Essays:** [[experience-oriented artificial intelligence - rich sutton (2007)]], [[verification - rich sutton (2001)]], [[verification, the key to ai - rich sutton (2001)]], [[research notebook advice - rich sutton]]
