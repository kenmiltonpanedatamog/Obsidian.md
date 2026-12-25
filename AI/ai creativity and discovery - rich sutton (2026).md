# AI Creativity and Discovery — Rich Sutton (May 12, 2026)

A speech presented at a SAIR Foundation workshop arguing that pure [[generative ai]] mimics data without achieving true scientific creativity—which requires **Discovery** via [[blind variation and selective retention (bvsr)]].


Source: [Google Docs](https://docs.google.com/document/d/1gpsSZyp_-rgGno91wP0J_GKNtIBduIQyrHA7XYBjyEc/edit?usp=sharing) | Raw: [[raw/AICreativityAndDiscovery.txt]]

---

## 1. The Limit of Generative AI: Novel OR Good, Never Both
- **The reviewer joke:** *"The parts that are good are not novel, and the parts that are novel are not good"*—which Sutton applies directly to modern [[generative ai]] (LLMs, image/video models, and learned world models).
- **Stochastic imitation:** Trained via [[supervised learning]] on human examples, generative models produce "good" outputs when hugging training data and "novel" outputs via stochastic sampling (often manifesting as hallucinations)—transformative for cheap mimicry or fiction, but insufficient for science and mathematics.

## 2. Discovery = Variation + Evaluation + Selective Retention
- **Real AI breakthroughs:** Systems like AlphaGo (Move 37), AlphaZero, GT-Sophy, AlphaFold, AlphaProof, Claude Code, and RL-Lyft achieve outputs that are *both* novel and good by going beyond plain imitation.
- **The BVSR triad (Campbell, Dennett, Cziko):** True **Discovery** mirrors natural selection, the scientific method, and [[reinforcement learning]] / [[operant and pavlovian conditioning|operant conditioning]] through three steps: **(1) Blind Variation**, **(2) Evaluation**, and **(3) Selective Retention**.
- **What generative AI lacks:** Pre-trained generators produce variation stochastically, yet lack runtime **Evaluation**—so novel ideas flicker away unless humans supply evaluation or the AI has an explicit objective/reward.

## 3. Plasticity & A Call to Automate Discovery
- **[[continual backpropagation]]:** Standard backpropagation injects variation only once at random initialization, eventually losing plasticity; Sutton's 2024 *Nature* method periodically re-initializes underused neurons to preserve ongoing variation and lifelong learning.
- **Sharing goals with AI scientists:** Supervised prediction and world modeling alone will not yield autonomous science; we must give AI agents explicit goals so they can create, evaluate, and discover independently.

---

## Concept Index
- **Discovery & Learning:** [[generative ai]], [[blind variation and selective retention (bvsr)]], [[continual backpropagation]], [[reinforcement learning]], [[supervised learning]], [[operant and pavlovian conditioning]]
- **AI Systems & Agents:** [[ai agent]], [[deep learning]], [[self-play]], [[artificial general intelligence (agi)]]
