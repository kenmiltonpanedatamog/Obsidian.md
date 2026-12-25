# Verification, The Key to AI — Rich Sutton (November 15, 2001)

An essay introducing **The Verification Principle**: an AI system can create and maintain knowledge only to the extent that it can verify that knowledge itself without human intervention.


Source: [Incomplete Ideas](http://www.incompleteideas.net/IncIdeas/KeytoAI.html) | Raw: [[raw/KeytoAI.txt]]

---

## 1. The Verification Principle & Scaling Limits
- **"Never program anything bigger than your head":** Any AI or knowledge base (expert systems, [[cyc and symbolic ontologies|CYC]]) that relies on humans to detect errors and fix interactions hits a strict scaling ceiling bounded by human comprehension.
- **Self-assessment enables self-maintenance:** If an AI can verify whether its beliefs or actions work, it can repair and scale its own knowledge autonomously.

## 2. Where Classic AI Succeeds and Fails at Verification
- **Move-level search (Deep Blue):** [[tree search|Search-based planners]] verify individual move choices via lookahead trees, beating brittle rule-based chess programs—yet Deep Blue still relied on a fixed, human-tuned position-scoring function it could not verify itself.
- **Self-verified evaluation ([[td-gammon|TD-Gammon]]):** TD-Gammon surpassed static evaluators by assessing and improving its own scoring function via [[reinforcement learning]] and [[self-play]].
- **Unverified world/action models:** Beyond deterministic games, planners rarely verify uncertain real-world action outcomes (e.g., whether a colleague is in her office or how long commuting takes) or static database assertions (`"Birds have wings"`).

---

## Concept Index
- **AI & Learning:** [[reinforcement learning]], [[tree search]], [[td-gammon]], [[self-play]], [[the bitter lesson]]
- **Knowledge & Epistemology:** [[cyc and symbolic ontologies]], [[symbol grounding problem]], [[logical positivism]], [[verification - rich sutton (2001)]]
