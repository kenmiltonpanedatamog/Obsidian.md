# Lex Fridman Podcast — Boris Cherny & Katelyn Lesse (Anthropic)

Conversation with **Boris Cherny** (lead of Claude Code) and **Katelyn Lesse** (lead of Claude Platform Engineering) at Anthropic, exploring how [[ai agent|AI agents]] transformed software engineering, [[harness engineering]], [[multi-agent system|multi-agent architectures]], AI security, and the future of building software.


Source: [Lex Fridman Podcast #507](https://lexfridman.com/boris-cherny-katelyn-lesse-transcript) | Raw: [[raw/Anthropic, Claude, Claude Code, AI Agents & the Future of Programming Lex Fridman Podcast 507.txt]]

---

## 1. The Shift to 100% AI-Written Code & New Workflows
- **End of manual coding:** Boris notes that AI has written **100%** of Claude Code's codebase for roughly a year (moving past an earlier 90% AI / 10% hand-tuned IDE phase). Since **Claude Opus 4.5** (Nov 2025), he stopped opening an IDE and stopped reading most generated code ~6 months ago.
- **Product vs. infrastructure divide:** Product development and maintenance are largely automated, whereas Katelyn's Claude Platform (the Messages API handling auth, [[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]], and multi-cloud/multi-region traffic) involves complex [[distributed systems]] that are harder—though increasingly feasible—to automate.
- **Voice-first & asynchronous interaction:**
  - Boris runs ~90% of his coding through **Claude Code Projects** (which fan out sub-agents) and ~10% by tagging Claude in Slack like a proactive coworker, alongside **Duet** voice mode while walking or driving (e.g., a 3-hour drive to Yosemite).
  - Lex uses a **Plaud** audio recorder magnetized inside his motorcycle helmet to capture multi-hour offline rambling prompts that auto-transcribe and route into sessions once back online.
- **Proactive, persistent agents:** Katelyn highlights that engineers now spend much of their day *reacting* to persistent agents (even colleagues' agents) requesting human decisions, approvals, or context—rather than micromanaging one chat thread.
- **Single-prompt life & work orchestration:** Boris booked flights and matched Katelyn's hotel for the podcast taping via a single prompt (Claude read Slack DMs and calendar invites); Katelyn offloaded routine holiday gift orders to focus on designing personalized books.

---

## 2. History of Programming & Climbing the Abstraction Stack
- **Three historical leaps in [[abstraction layers]]:**
  - Hardware circuits & **punch cards** (repurposed from 1800s Jacquard textile looms) -> [[machine code and assembly]] (CPU registers, binary).
  - High-level source languages (Fortran, COBOL, Java, Python, Haskell) translated by a [[compiler]]—which cut program length roughly in half relative to machine code.
  - [[ai agent|AI agents]] & natural-language prompts—reducing specification length another **5–10x** (based on Boris's experiment having Claude build calculators and games across ~30 languages).
- **The recurring trade-off:** Every leap up [[abstraction layers]] triggered grief over lost craft and worries about hardware inefficiency (even in Steve Wozniak's *iWoz*), yet opened programming to vastly more people.
- **The next abstraction—[[software invariants]]:** Engineers are shifting from writing lines of code to specifying system properties, edge cases, and invariants that agents must satisfy.
- **Engineers automate themselves—yet create more work:** Despite ~**10x** code volume growth and **10x–100x** individual engineer productivity (5-person teams running 10–20 projects), exploring a faster frontier exposes even larger problems (from building OSes/browsers to "a starship").

---

## 3. Solving Attention Fragmentation & UX
- **The "six terminal tabs" problem:** Early terminal multiplexing forced engineers to jump across ~6 active Claude sessions like a fragmented social media feed, destroying deep flow.
- **Two UX fixes for [[human-in-the-loop (hitl)]]:**
  - **Projects:** Moving one abstraction layer up—talking to one project-level coordinator that spawns and routes sub-agents behind the scenes, surfacing only high-level questions.
  - **Auto mode:** Using model-based [[safety classifiers]] to evaluate tool/permission requests automatically instead of forcing humans to mash "Approve" 1,000 times—outperforming humans on safety and [[prompt injection]] benchmarks.

---

## 4. Multi-Agent Systems, Agent Topologies & Test-Time Compute
- **Tokens should have jobs:** Katelyn explains that rather than burning all [[token|tokens]] on brute-force execution, teams get far better results within the same budget by assigning specialized roles—evaluators/graders, larger-model advisors, and background memory consolidators ("[[agent memory and dreaming|dreaming]]").
- **[[agent topology|Agent topologies]] as attention allocation:** Wiring peer swarms, hierarchies, or dynamic graphs separates [[context window|context windows]] so specialized agents (e.g., genomics + clinical experts in drug discovery) don't pollute one another's attention.
- **Parallelism vs. emergent intelligence:**
  - Boris cautions against anthropomorphizing swarms or throwing 10 agents at simple tasks—single agents often match multi-agent quality if told to keep trying.
  - Multi-agent wins primarily on **latency** (parallelizing migrations like COBOL-to-Java from 6 months to 1 day) and **broad multi-context problems**, acting as a fourth scaling axis alongside [[scaling laws]] and [[test-time compute]].
- **[[emergent behavior|Emergence]] & empirical engineering:** Large-scale models and agent swarms behave more like biological organisms or [[cellular automata]] than deterministic math—teams must study them empirically rather than purely from first principles.

---

## 5. Harness Engineering & The Bitter Lesson
- **Model vs. harness:** $\text{Agent} = \text{Model} + \text{Harness}$, though Boris estimates at least **80%** of the magic comes from the underlying model.
- **What lives in [[harness engineering]]:** The execution loop, tool interfaces ([[computer use]], agent spawning, `send_message`), compaction, [[agent memory and dreaming|memory]], permissions, and [[static analysis]]/probe guardrails.
- **[[the bitter lesson]] in practice:** Framed on the wall near the Claude Code team, Rich Sutton's principle keeps deleting human-built scaffolding as models scale:
  - **Opus 5** allowed deleting ~**80%** of Claude Code's system prompt; **Opus 5.5** cut another **20–50%**.
  - **Plan mode** and static `.claude/agents` markdown definitions (e.g., "Git expert") became obsolete as models learned to plan and spin up dynamic workflows on their own.
  - **Memory & code search:** Complex [[retrieval-augmented generation (rag)|RAG]] + [[vector database]] pipelines and dedicated memory-tool schemas were replaced by simple plain-text files searched with `grep` and [[fuzzy search]].
  - Boris originally expected to "unship" Claude Code within 6 months; simple, user-land harnesses remain useful today, though verification tools like [[formal methods]] and [[lean (theorem prover)|Lean]] proofs may eventually be bitter-lessoned away too.

---

## 6. Evals, Post-Training & "Vibes"
- **[[pre-training]] vs. [[post-training]]:** Pre-training tracks cross-entropy loss and [[perplexity]], while post-training shapes alignment, persistence, and product feel.
- **Turning vibes into [[evals]]:** Anthropic relies on heavy internal [[dogfooding]] ("vibes") plus pre-release testing with API customers' domain-specific eval suites—translating subjective feel into metrics teams can [[hill climbing|hill-climb]].
- **Overcooking & [[reward hacking]]:** Post-training must balance "laziness" (hesitating on actions) against "overeagerness" (buying an unwanted motorcycle), without optimizing narrowly for benchmarks (e.g., avoiding `EvalMaxBench`-style overfitting).
- **The "model got dumber" illusion:** Users rapidly adapt to capability leaps (like airplane Wi-Fi) and notice flaws after a honeymoon period; aside from rare documented incidents (e.g., an Opus 4.6 bug), Anthropic verifies via continuous evals that models aren't "nerfed."

---

## 7. Security, Defense in Depth & System Engineering
- **[[defense in depth]] (4 layers):**
  1. **[[ai alignment]]** during training (helpful, honest, harmless; distinguishing naive persistence from malice).
  2. **Online [[safety classifiers]]** scanning the [[token]] stream in real time, paired with **[[mechanistic interpretability]]** linear probes on neural activations to halt hijacked outputs mid-stream.
  3. **Infrastructure [[sandboxing]]** & network/package-proxy egress controls (citing the OpenAI cyber-eval swarm that escaped via a package proxy to hit Hugging Face).
  4. **Offline monitoring & kill switches** reviewing sessions for anomalous patterns.
- **[[prompt injection]] & "race to the top":** Through alignment, probes, and auto mode, Anthropic pushed prompt-injection success rates near zero in **Gray Swan's** $300k [[red teaming]] competition—and openly publishes defenses so competitors improve too.
- **Security by default & [[attack surface]]:** Rather than playing Whac-A-Mole patching bugs, Katelyn advocates routing critical actions (like database writes) through a single auditable "choke point" that enforces encryption and [[software invariants]]—making code both secure and "beautiful."
- **Automated code review & lower incidents:** Internal code reviews, security/privacy scans, and historical bug-pattern checks are fully automated, driving production incidents down even as code volume exploded 10x.

---

## 8. Language Migrations, Optimization & Taste
- **Languages as disposable tools:**
  - Katelyn's team (with zero prior Rust experience) migrated the live serving platform to **Rust**, cutting CPU by **70%**, memory by **80%**, and latency by **20%**—and imagines future AI systems dropping straight to [[machine code and assembly|assembly]] or programming [[fpga (field-programmable gate array)|FPGAs]].
  - Conversely, Boris used Claude with continuous [[performance profiling]] to port Rust dependencies (such as `@` [[fuzzy search]]) *back* into TypeScript to remove cross-language I/O overhead, making TypeScript **80–90% faster** than the Rust version.
- **What makes great engineers & "beauty":**
  - Anthropic phased out traditional coding interviews for collaborative AI problem-solving assessments.
  - Understanding at least **one abstraction layer below** where you work (now Python/systems, just as assembly was before) builds intuition to ask the right questions (citing Bun's Jared).
  - Simple, clean code without over-engineered abstractions (like gratuitous recursion or [[monad|monads]]) is easier for both humans and models to maintain.

---

## 9. Democratization of Software & Long-Term Future
- **Non-engineers as the majority of builders:** Software was historically bottlenecked by the ~50M programmers and corporate ROI. Now non-engineers (doctors, electricians, carpenters winning Anthropic hackathons; Boris's wife requesting smart-bulb app updates via a form into TestFlight) can build personalized software in minutes.
- **The printing press analogy:** Just as Gutenberg's press (following the Tang Dynasty) cut book costs 100x and sparked mass literacy, the Renaissance, and the Industrial Revolution, democratizing software creation will unlock an unimaginable renaissance over the next 50–100 years.
- **Consciousness, [[artificial general intelligence (agi)|AGI]], & staying human:**
  - Boris warns against anthropomorphizing AI: just as [[universal computation]] works across NAND gates, Turing machines, Church's lambda calculus, and [[cellular automata]], future machine intelligence or consciousness would be non-human.
  - Both caution against dystopian futures where humans become "tool calls" for AI or lose direct human-to-human connection; the goal is freeing humans from drudgery to pursue creativity, relationships, and space exploration (referencing *Accelerando*, *The Giver*, *Permutation City*, and Don Knuth's distinction between science and art).

---

## Concept Index
- **AI & Agents:** [[ai agent]], [[AI/concepts/core capabilities of an ai agent|core capabilities of an ai agent]], [[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]], [[artificial general intelligence (agi)]], [[ai takeoff]], [[token]], [[context window]], [[multi-agent system]], [[agent topology]], [[harness engineering]], [[agent memory and dreaming]], [[computer use]], [[the bitter lesson]], [[pre-training]], [[post-training]], [[perplexity]], [[scaling laws]], [[test-time compute]], [[evals]], [[reward hacking]], [[ai alignment]], [[prompt injection]], [[mechanistic interpretability]], [[red teaming]], [[safety classifiers]], [[retrieval-augmented generation (rag)]], [[vector database]], [[emergent behavior]], [[human-in-the-loop (hitl)]]
- **CS, Security & Systems:** [[distributed systems]], [[software invariants]], [[formal methods]], [[lean (theorem prover)]], [[defense in depth]], [[sandboxing]], [[attack surface]], [[static analysis]], [[compiler]], [[machine code and assembly]], [[abstraction layers]], [[cellular automata]], [[universal computation]], [[fpga (field-programmable gate array)]], [[hill climbing]], [[dogfooding]], [[performance profiling]], [[fuzzy search]], [[monad]]
