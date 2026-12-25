# Experience-Oriented Artificial Intelligence ("Half a Manifesto") — Rich Sutton (February 20, 2007)

A foundational paper arguing that AI is stalled because humans still manually verify and maintain knowledge bases, and proposing that all world knowledge be grounded as explicit, testable predictions over raw sensorimotor **experience**.


Source: [Incomplete Ideas (PDF)](http://www.incompleteideas.net/RLAIcourse2009/eoai.pdf) | Raw: [[raw/HalfAManifesto_eoai.txt]]

---

## 1. Experience as the Core Data of AI
- **Critique of timeless AI:** Classical question-answering, i.i.d. machine learning, static-image vision, and kinematic robotics sideline real-time sensation, unalterable temporal order, and irreversible action—whereas agent-oriented models ([[markov decision process (mdp)|MDPs]], [[dynamic bayesian network (dbn)|DBNs]], [[reinforcement learning]]) center them.
- **Experience boundary:** Draws a clean line between agent and world where experience is the interleaved stream of observations and actions $o_1, a_1, o_2, a_2, \dots$ modeled by conditional distributions $P(o \mid h)$.

## 2. Predictive Knowledge & The Grand Challenge
- **Human-verification bottleneck:** Large knowledge bases grow brittle and error-prone when only human experts can repair terminology and inconsistencies.
- **[[analytic vs synthetic truth]]:** Mathematical truths hold in any world, whereas all world-specific knowledge must translate into falsifiable synthetic predictions of future experience.
- **Grand challenge of grounding:** Represent human-level knowledge using a minimalist three-element ontology—**observations, actions, and time steps**—without assuming pre-built notions of self, objects, or space ([[symbol grounding problem]]).

## 3. Explicit Prediction Manifesto & Causal Abstractions
- **Every prediction is a Question + Answer:** A *question* is a policy plus loss function over future experience, and an *answer* is a history-derived value compared against the future—giving predictions unambiguous, machine-verifiable semantics.
- **Abstract causal variables & [[predictive state representation (psr)|PSRs]]:** High-level abstractions emerge compositionally as answers to predictive questions about other useful abstractions (the **predictive representations hypothesis**, Rafols, Ring, Sutton & Tanner, 2005).

---

## Concept Index
- **AI & Representation:** [[reinforcement learning]], [[predictive state representation (psr)]], [[general value function (gvf)]], [[options framework (temporal abstraction)]], [[markov decision process (mdp)]], [[dynamic bayesian network (dbn)]]
- **Epistemology & Verification:** [[symbol grounding problem]], [[analytic vs synthetic truth]], [[logical positivism]], [[empiricism and associationism]], [[cyc and symbolic ontologies]]
