# Verification — Rich Sutton (November 14, 2001)

A deep dive into **autonomous verification**, showing why grounding knowledge in action and perception is necessary—but insufficient—unless an AI attaches explicit tests to verify and self-correct its beliefs.


Source: [Incomplete Ideas](http://www.incompleteideas.net/IncIdeas/Verification.html) | Raw: [[raw/Verification.txt]]

---

## 1. Grounding vs. Autonomous Verification
- **Verification is far harder than representation:** Compact facts (`"there is a book on the table"`, `"get to the lunchroom downstairs"`) require complex low-level execution routines and closed-loop contingencies to test in reality.
- **Grounded yet unverified robotics:** Robots often ground visual detectors (e.g., recognizing doorways or chairs) in sensors yet lack verifiers—if a "doorway" cannot be walked through, the robot cannot detect or correct its own error without humans.
- **Attaching verifiers:** Testing a `"chair"` via attempting to sit and measuring success turns passive recognition into self-maintaining, autonomously verified knowledge (extending [[symbol grounding problem|grounding]]).

## 2. Critique of Classical "Database AI" & Ontologies
- **Antithesis of [[cyc and symbolic ontologies]]:** Projects like Doug Lenat's CYC encode static, disembodied facts (`"Springfield is the capital of Illinois"`) requiring heroic human curation and rigid universal categories that break on fluid real-world concepts.
- **Embodied, agent-maintained representations:** Calls for agents that maintain and verify their own dynamic, possibly personal representations through real-time environmental interaction ([[verification, the key to ai - rich sutton (2001)]]).

---

## Concept Index
- **Knowledge & Epistemology:** [[symbol grounding problem]], [[cyc and symbolic ontologies]], [[logical positivism]], [[subjective knowledge - rich sutton (2001)]]
- **AI & Robotics:** [[verification, the key to ai - rich sutton (2001)]], [[general value function (gvf)]], [[reinforcement learning]], [[ai agent]]
