# Safety Classifiers

**Safety classifiers** (including Anthropic's **Constitutional Classifiers**) are specialized input/output models or activation detectors that inspect prompts and model responses against explicit safety rules to block jailbreaks, harmful content, and [[prompt injection]].

- **Online (streaming) classifiers** evaluate the generated [[token]] stream in real time and can halt output mid-generation before harm completes.
- Newer architectures reuse internal representations via [[mechanistic interpretability]] linear probes to cut inference overhead (~1% vs. ~24%).
- Also power "auto mode" in coding agents, replacing manual [[human-in-the-loop (hitl)]] permission prompts with automated risk judgment.

Related: [[defense in depth]], [[prompt injection]], [[mechanistic interpretability]], [[human-in-the-loop (hitl)]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com)
