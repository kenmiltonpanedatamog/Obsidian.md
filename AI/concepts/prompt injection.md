# Prompt Injection

**Prompt injection** (OWASP LLM01) is a vulnerability where untrusted inputs hijack an LLM's instructions because the model processes system prompts, user messages, and external data in one shared [[context window]] token stream.

- **Direct injection:** A user crafts prompts to override system rules or jailbreak filters.
- **Indirect injection:** Malicious instructions hidden in external web pages, emails, or repos trick an [[ai agent]] into exfiltrating secrets or misusing tools.
- Defended via [[post-training]] [[ai alignment]], [[mechanistic interpretability]] probes, [[safety classifiers]], and automated permission checks ("auto mode").

Related: [[ai alignment]], [[mechanistic interpretability]], [[safety classifiers]], [[red teaming]], [[sandboxing]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [OWASP](https://owasp.org), [NIST](https://www.nist.gov)
