# On the Measure of Intelligence — François Chollet (2019)

In *On the Measure of Intelligence* (arXiv:1911.01547, Nov 2019), François Chollet critiques skill-focused AI benchmarking, formalizes intelligence as [[skill-acquisition efficiency]] over a human-relevant scope using [[algorithmic information theory (ait)|Algorithmic Information Theory]], and introduces the [[abstraction and reasoning corpus (arc)|Abstraction and Reasoning Corpus (ARC)]].


Source: [arXiv:1911.01547](https://arxiv.org/abs/1911.01547) | Raw: [[raw/On the Measure of Intelligence - Francois Chollet (2019).pdf]]

---

## 1. Historical Conceptions of Intelligence & Benchmarking Pitfalls
- **Need for an actionable North Star:** Chollet argues AI remains brittle and data-hungry partly because it lacks a quantitative, explanatory definition of general intelligence; dictionary definitions are non-actionable, and the [[turing test]] (including the Total Turing Test and Loebner Prize) is a "red herring" that outsources measurement to unreliable human judges.
- **Two historical views of cognition:** Summarizing 70+ definitions, Legg & Hutter (2007) state intelligence measures *"an agent's ability to achieve goals in a wide range of environments"*, splitting into two poles that mirror [[fluid and crystallized intelligence|Cattell's Gf-Gc theory]]:
  - *Task-specific skill / static routines:* Rooted in Darwinian [[evolutionary psychology]] (Cosmides & Tooby) and Marvin Minsky's *Society of Mind* (1986), focusing on vertical rules and knowledge bases—leading to José Hernández-Orallo's paradox that AI performs complex tasks without exhibiting intelligence.
  - *General learning ability / blank slate:* Rooted in Aristotle's *De Anima*, John Locke's [[tabula rasa]], and [[empiricism and associationism]], echoed in Turing's 1950 child-notebook metaphor and modern [[deep learning]]'s fallacy of conceptualizing minds as randomly initialized neural networks trained purely from data.
- **Narrow evaluation & the [[ai effect]]:** Traditional AI [[evals]] use human review, white-box optimality proofs (e.g., Connect Four, [[traveling salesman problem (tsp)|TSP]]), peer confrontation (chess), or fixed benchmarks (ImageNet, DARPA, Kaggle).
  - Optimizing single metrics triggers shortcuts and specialization (Kaggle models failing in production, CNNs relying on local surface textures rather than semantics).
  - Pamela McCorduck's [[ai effect]] confuses the *process* of intelligence (engineers creating Deep Blue via minimax [[tree search]]) with its crystallized *artifact* (the chess program); human chess skill implies intelligence only because humans used general learning to acquire it.

## 2. Generalization Spectrum & Psychometric Foundations
- **Types and degrees of generalization:** Chollet separates **system-centric generalization** (unseen inputs ignoring developer priors, as in [[statistical learning theory]]) from [[developer-aware generalization]] (situations novel to *both* the system and its creator), defining a [[spectrum of generalization]]:
  1. *Absence of generalization:* Deterministic systems without uncertainty (exhaustive tic-tac-toe, proven sorting algorithms).
  2. *Local generalization ("robustness"):* Adapting to known unknowns within a densely sampled distribution (e.g., 150x150 cat/dog classifiers; modern [[deep learning]] acting like [[locality-sensitive hashing (lsh)]] nearest-neighbor tables).
  3. *Broad generalization ("flexibility"):* Adapting to unknown unknowns across a broad domain without human intervention (L5 self-driving, [[wozniak's coffee cup test]]).
  4. *Extreme generalization ("generality"):* Open-ended adaptation across novel tasks sharing only abstract structure (human cognition).
- **Lessons from [[psychometrics]]:** Mapped onto [[cattell-horn-carroll (chc) theory|CHC theory]]'s hierarchy (narrow skills -> broad abilities -> Spearman's [[g factor (general intelligence)|g factor]]), Chollet adopts psychometric principles—testing broad abilities via unseen task batteries, reliability, validity, standardization, and bias-free constraints—echoing [[universal psychometrics]], while rejecting Psychometric AI's vulnerability to hard-coded IQ solutions (e.g., Evans's 1968 `ANALOGY`) and discarding crystallized tasks like reading.
- **Why contemporary "moonshots" fall short:** Static multi-task benchmarks (ALE, GLUE, SuperGLUE, Behavior Suite) and procedural RL levels (CoinRun, Obstacle Tower) remain known in advance and gameable via unlimited sampling; e.g., OpenAI Five trained for 45,000 years on a restricted 16-hero Dota 2 subset yet was reliably beaten by non-champion humans within days, and DeepMind's [[self-play]] AlphaGo/AlphaZero did not transfer beyond board games.

## 3. Grounding Generality & Developmental Priors
- **Limits of human cognition ([[no free lunch theorem]]):** By the [[no free lunch theorem]] (Wolpert & Macready, 1997), no algorithm outperforms across all uniform problems; like physical fitness, human intelligence evolved under specific pressures ("the four Fs") and remains specialized—excelling at small 2D Euclidean shortest-path [[traveling salesman problem (tsp)|TSP]] via hippocampal [[place cells and grid cells]], yet failing at longest-path TSP, 4D+ spatial reasoning (dimensional bias), 10-digit mental arithmetic, or multi-year planning.
- **Anthropocentric necessity:** Consequently, "universal intelligence" is conceptually unsound; general AI must benchmark within a human-relevant scope rather than rejecting anthropocentrism as in [[aixi and universal intelligence|Legg-Hutter Universal Intelligence]].
- **Innate priors via [[core knowledge theory]]:** Following Elizabeth Spelke & Katherine Kinzler (2007), human cognition combines open-ended learning with four evolutionarily ancient **Core Knowledge** systems (objectness/physics, agentness/goal-directedness, small natural numbers/arithmetic, and elementary geometry/topology)—standing between pure [[tabula rasa]] and [[the bitter lesson]]'s minimal-prior scaling view.

## 4. Formalizing Intelligence via Algorithmic Information Theory
- **Intelligent system vs. skill program:** Modeling a universal Turing machine setup, an **intelligent system** ($IS$, holding state and update/synthesis functions) interacts with a task $T$ across a training curriculum $C$ to output a stateful **skill program** ($SP$) evaluated independently—explicitly rejecting monolithic [[reinforcement learning]] "black-box agent" abstractions.
- **AIT definitions using [[kolmogorov complexity]]:** Let $H(s)$ be shortest program length and $H(s_1 \mid s_2)$ be relative complexity:
  - **Developer-aware [[generalization difficulty]]:** $GD^\theta_{IS,T,C} = H(Sol^\theta_T \mid TrainSol^{opt}_{T,C}, IS_{t=0}) / H(Sol^\theta_T) \in [0, 1]$, measuring how much the shortest optimal training program plus initial system must change to reach evaluation threshold $\theta$.
  - *Antagonism with naive [[occam's razor]]:* Policy compression strips information irrelevant to past training data, whereas handling future uncertainty (e.g., classifying $(-0.1, \text{True})$ after seeing $-0.75$ and $+0.15$) favors retaining richer representations over minimal rules like $x > 0$.
  - **Priors & Experience:** $P^\theta_{IS,T}$ measures relevant task information already inside $IS_{t=0}$, while eager step-summed $E^\theta_{IS,T,C}$ counts novel relevant information absorbed per step—penalizing slow learners while ignoring noisy or redundant steps.
- **Intelligence formula & efficiency axes:** Averaged over a weighted task scope ($T \in \text{scope}$ with task value $\omega_T$) and curriculum probabilities $P_C$, intelligence measures [[skill-acquisition efficiency]]: roughly $\mathbb{E}[\omega \cdot \text{skill} \cdot GD / (P + E)]$, optionally regularized for compute, latency, energy, or curriculum risk.
- **Fair AI–human comparisons:** Require matching task scope, fixed achievable skill thresholds, and comparable (ideally Core Knowledge) priors—never comparing maximum realized skill bought with unlimited data or hard-coded priors.

## 5. The ARC Benchmark & Future Paths
- **Design of [[abstraction and reasoning corpus (arc)|ARC]]:** Inspired by [[raven's progressive matrices]] without multiple-choice shortcuts, ARC comprises 400 training tasks and 600 unique evaluation tasks (400 public, 200 private) on `1x1`–`30x30` grids (median `9x10`, 10 colors, avg 3.3 demo pairs, 3 binary-feedback trials per test output).
  - Restricts assumptions strictly to Core Knowledge priors (object cohesion/persistence/contact, goal-directedness, quantities $< 10$, symmetry/containment/scaling) and excludes language or learned symbols.
  - Every task was verified solvable by at least one of three independent high-IQ humans without practice, while proving inaccessible to 2019 [[deep learning]].
- **[[program synthesis]] roadmap & limitations:** Chollet proposes hard-coding Core Knowledge into a "human-like reasoning [[domain-specific language (dsl)|DSL]]" so a synthesis engine searches, recombines, and selects programs using simplicity/likelihood criteria mindful of generalization difficulty.
  - Noted ARC limitations (later addressed in ARC-AGI iterations): unquantified $GD$, unproven psychometric validity, 1,000-task size risk, binary 0/1 scoring vs. interactive example-generator feedback, and incomplete understanding of innate priors.
- **Alternative benchmarks:** Repurposing game skill tests into cross-game transfer (e.g., training on Dota 2, testing [[skill-acquisition efficiency]] on League of Legends or Heroes of the Storm) and open-ended teacher–student loops (akin to [[curriculum optimization|POET]] and Hernández-Orallo's anytime intelligence test) grounded in incompressible real-world complexity.

---

## Concept Index
- **AI & Machine Learning:** [[artificial general intelligence (agi)]], [[deep learning]], [[reinforcement learning]], [[evals]], [[the bitter lesson]], [[ai effect]], [[turing test]], [[self-play]], [[tree search]], [[wozniak's coffee cup test]], [[abstraction and reasoning corpus (arc)]], [[curriculum optimization]]
- **Generalization & Program Synthesis:** [[spectrum of generalization]], [[developer-aware generalization]], [[generalization difficulty]], [[skill-acquisition efficiency]], [[program synthesis]], [[domain-specific language (dsl)]], [[statistical learning theory]], [[locality-sensitive hashing (lsh)]]
- **Theory, Math & Optimization:** [[algorithmic information theory (ait)]], [[kolmogorov complexity]], [[aixi and universal intelligence]], [[no free lunch theorem]], [[occam's razor]], [[traveling salesman problem (tsp)]]
- **Cognitive Science, Psychometrics & Neuroscience:** [[psychometrics]], [[universal psychometrics]], [[fluid and crystallized intelligence]], [[cattell-horn-carroll (chc) theory]], [[g factor (general intelligence)]], [[core knowledge theory]], [[raven's progressive matrices]], [[evolutionary psychology]], [[place cells and grid cells]]
- **Philosophy:** [[tabula rasa]], [[empiricism and associationism]]
