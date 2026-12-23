# Post-training

**Post-training** is the second major phase of LLM development, refining a pre-trained base model into a steerable, instruction-following, and safe assistant using curated datasets, supervised fine-tuning (SFT), and reinforcement learning / preference optimization (RLHF, DPO).

- Shapes user-facing "vibes," reasoning persistence, tool use, and [[ai alignment]] defenses against [[prompt injection]].
- Relies heavily on task-specific [[evals]] rather than raw next-token loss alone.
- Vulnerable to over-optimization ("overcooking" laziness vs. overeagerness) and [[reward hacking]] when proxy metrics diverge from real quality.

Related: [[pre-training]], [[ai alignment]], [[reward hacking]], [[evals]], [[prompt injection]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [IBM](https://www.ibm.com), [Hugging Face](https://huggingface.co)
