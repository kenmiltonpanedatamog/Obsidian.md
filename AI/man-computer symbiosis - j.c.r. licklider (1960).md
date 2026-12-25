# Man-Computer Symbiosis — J.C.R. Licklider (1960)

In his landmark March 1960 paper in *IRE Transactions on Human Factors in Electronics* (Vol. HFE-1, pp. 4–11), psychologist and computer scientist J.C.R. Licklider defines [[man-computer symbiosis]]—a tightly coupled, real-time cooperative partnership between humans and electronic computers that laid the conceptual foundation for [[human-computer interaction (hci)|HCI]], [[time-sharing system|time-sharing]], [[graphical user interface (gui)|GUIs]], and [[arpanet]].


Source: [MIT CSAIL](https://groups.csail.mit.edu/medg/people/psz/Licklider.html) | Raw: [[raw/Man-Computer Symbiosis - J.C.R. Licklider (1960).md]]

---

## 1. Symbiosis Between "Mechanically Extended Man" and Autonomous AI
- **Biological analogy:** Licklider opens with the fig tree and the wasp *Blastophaga grossorum*—two dissimilar organisms living in intimate, mutually indispensable association—to frame [[man-computer symbiosis]] as a new subclass of man-machine systems.
- **Neither tools nor partial automation:**
  - *Mechanically extended man* (J. D. North, 1954): traditional systems where passive tools merely extend the human arm or eye; only one organism (the human) supplies initiative, direction, integration, and criteria.
  - *Humanly extended machines:* semi-automatic systems that aimed for full automation but fell short, relegating [[human-in-the-loop (hitl)|human operators]] to patching tasks infeasible to automate rather than enjoying genuine partnership.
- **The creative interim before [[artificial general intelligence (agi)|AI]]:** Licklider acknowledges early [[symbolic logic and automated reasoning]] breakthroughs—Gelernter's IBM-704 plane-geometry theorem prover (matching Brooklyn high school students' speed and errors), chess/pattern-recognition programs, and Newell, Simon, and Shaw's [[general problem solver (gps)|General Problem Solver (GPS)]].
  - Conceding distant-future dominance of cerebration to machines alone, he cites an Air Force multidisciplinary study group's 1980 estimate for military-grade AI—leaving roughly 5 years to build symbiosis and 10, 15, or 500 years of what should be "intellectually the most creative and exciting [era] in the history of mankind."

## 2. Formulative Thinking, Real-Time Decisions & the 85% Clerical Tax
- **Two core aims:**
  - *Formulative thinking:* Move beyond computers solving only preformulated problems with predetermined branches, bringing machines into exploratory trial-and-error problem formulation (quoting Poincaré: "The question is not, 'What is the answer?' The question is, 'What is the question?'").
  - *Real-time cooperation:* Break out of slow [[batch processing]]—illustrating its absurdity for directing a battle (formulate today, consult a programmer tomorrow, wait a week for 5 minutes of assembly and 47 seconds of compute, and receive a 20-foot printout that merely suggests a tactic to simulate).
- **Informal time-and-motion study (spring/summer 1957):** Serving as his own subject (stopping short of an infinite regress of record-keeping), Licklider found that **~85% of his "thinking" time** was spent *getting into a position to think*—locating references, calculating, plotting graphs, and instructing assistants.
  - Comparing six experimental speech-intelligibility vs. speech-to-noise-ratio studies required hours of manual recalculation across incompatible definitions before yielding the desired insight in a few seconds.
  - Worse, choices of what scientific questions to attempt were dictated heavily by clerical feasibility rather than intellectual capability.

## 3. Genotypic Dissimilarity & Division of Labor
- **Complementary profiles:** Humans are noisy, narrow-band, massively parallel, and flexible ("programming themselves contingently") using redundant 20–60 symbol languages built around unitary objects and coherent actions; computers are fast, accurate, largely serial, single-minded, and binary/nonredundant.
- **Human contributions:** Set goals and motivations, formulate hypotheses, ask questions, recall rough historical precedents ("so-and-so shortly after WWII"), define evaluation criteria, judge machine outputs, and handle **very-low-probability situations** (whose summed probability is too large to neglect) and program gaps.
- **Computer contributions:** Convert hypotheses and static equations into testable dynamic simulations, transform/interpolate/extrapolate data, plot graphs ("cutting the cake" multiple ways), run statistical-inference, decision-theory, or game-theory checks, and assist with secondary diagnosis and pattern-matching—noting that theorem provers already retrieve precedents and [[sage (semi-automatic ground environment)|SAGE]] suggests courses of action.

## 4. Prerequisites: Time-Sharing, Memory Hardware & Fredkin's Trie
- **Resolving speed and cost mismatches ([[time-sharing system|time-sharing]] & [[arpanet|networking]]):** Because large computers are too fast and expensive for one thinker, time-sharing systems with isolation (so users cannot "clobber" anything outside their own programs) must divide machine time across many interactive users.
  - Envisions within 10–15 years a **"thinking center"** merging library functions with symbiotic computing, scaling into a network of centers linked by wide-band lines and leased-wire user terminals—anticipating [[arpanet]] and [[distributed systems]].
- **Memory hardware ([[read-only memory (rom)|ROM & WORM]]):** Storing the entire technical literature would demand billions of bits and dollars; computers should store concise quantitative data and citations while expediting access to physical books ("among the most beautifully human-engineered components in existence").
  - Predicts compact, inexpensive permanent storage split into **indelible memory** (write-once, read-indefinitely, or overwrite 0s→1s) and **published memory** (pre-structured [[read-only memory (rom)|read-only memory]]), alongside faster logic-speed RAM.
- **Memory organization ([[trie (prefix tree)|trie memory]]):** Symbiosis demands [[information retrieval]] by name and pattern far faster than serial search. Licklider details Edward Fredkin's (1960) **trie memory** (named from *re**trie**val* and tree):
  - Stores both arguments and functions character-by-character across linked address registers ending in an end-of-argument marker, followed by trie or list structures for the function.
  - Offers simple step-by-step retrieval, shared prefix compression, arbitrary variable lengths, lazy allocation, chained execution where retrieved functions serve as arguments (e.g., entering `"matrix multiplication"` to fetch its program), and prefix-level similarity browsing (backing up from `Egan, J. P.` to find `Egan, James ...`)—resonating with human naming and pointing (echoing [[memex]] and [[associative indexing and hypertext]]).

## 5. The Language Problem: Goals vs. Courses
- **Bridging human and machine notation:** [[compiler|Compilers]] like FORTRAN, standardized mathematical forms like ALGOL, and Shaw, Newell, Simon, and Ellis's [[information processing language (ipl)|Information Processing Language (IPL)]] represent major steps toward human-compatible expression.
- **Courses vs. goals ([[declarative vs imperative programming]]):** *"Instructions directed to computers specify courses; instructions directed to human beings specify goals."*
  - Paraphrasing Norbert Wiener ([[cybernetics]]), travelers leaving Boston for Los Angeles do not pre-compute a rigid turn-by-turn itinerary; they continually decrease "the amount by which they are not yet in the smog."
- **Two paths to goal-based instruction:**
  - *Self-organizing search:* Problem-solving, [[hill climbing]], self-organizing programs that devise their own procedures within loose constraints (currently "demonstration in principle," but far-reaching).
  - *Composable subroutines:* Real-time concatenation of named preprogrammed segments and closed subroutines—connected like words and phrases in speech via structures like Fredkin's [[trie (prefix tree)|trie]]—held back mainly because responsive interactive computers do not yet exist to reward building such languages.

## 6. Input & Output Equipment: Desk Displays, Wallboards & Speech
- **The I/O bottleneck:** Beyond research labs like MIT Lincoln Laboratory, most computers offer little more interactive immediacy than an electric typewriter; even oscilloscopes and [[cathode ray tube (crt)|Charactron display tubes]] fall far short of a pencil-and-doodle-pad or chalk-and-blackboard.
- **Desk-surface display and control ([[graphical user interface (gui)|GUI]] precursor):** A shared surface where human and computer draw graphs, tables, and flow diagrams together; the computer recognizes clear block-capital handwriting and immediately renders crisp typeface, lets users define new symbols (citing Gilmore & Savell's *Lincoln Writer*), and acts like a colleague combining draftsman, lightning calculator, and mnemonic wizard.
- **Computer-posted wall display:** For teams coordinating interacting vehicles, pairs a shared computer-updated wall screen (flashing lights / light-valve time-sharing screens) with individual display-control units to avoid clutter while enabling informal, parallel human coordination—which lab experiments repeatedly showed outperforms isolated individual consoles mediated through a computer.
- **Automatic speech production and recognition:** Business executives can rely on briefings and specialists, but military commanders facing a "ten-minute war" need direct voice communication.
  - *Speech synthesis ([[vocoder and voder]] lineage):* More tractable than recognition—demonstrated by talking digital voltmeters, vocal-tract analogs (Dunn, Fant, Lawrence, Cooper, Stevens across Bell Labs, KTH Stockholm, SRDE Christchurch, MIT), and Haskins Laboratories' minimal-rule digital code for connected discourse.
  - *[[automatic speech recognition (asr)|Automatic speech recognition]]:* Bell Labs and Lincoln Lab achieved **98%** recognition on spoken decimal digits, making clear alphanumeric recognition immediately feasible. Symbiotic use requires ~**2,000 words** (1,000 Basic English + 1,000 technical terms) in clear dictation—estimated at ~5 years, with optimism fueled by computer processing of speech signals and the suspicion that pattern-recognition programs may succeed without extensive hand-crafted acoustic/linguistic theory (an early foreshadowing of [[the bitter lesson]]).

---

## Concept Index
- **Human-Computer Interaction & Paradigms:** [[man-computer symbiosis]], [[human-computer interaction (hci)]], [[graphical user interface (gui)]], [[human-in-the-loop (hitl)]], [[memex]], [[associative indexing and hypertext]]
- **Computing Systems, Memory & Networks:** [[time-sharing system]], [[batch processing]], [[arpanet]], [[distributed systems]], [[sage (semi-automatic ground environment)]], [[read-only memory (rom)]], [[trie (prefix tree)]], [[information retrieval]], [[cathode ray tube (crt)]]
- **AI, Programming Languages & Cybernetics:** [[artificial general intelligence (agi)]], [[general problem solver (gps)]], [[symbolic logic and automated reasoning]], [[information processing language (ipl)]], [[declarative vs imperative programming]], [[compiler]], [[cybernetics]], [[hill climbing]], [[the bitter lesson]]
- **Speech & Signal Processing:** [[automatic speech recognition (asr)]], [[vocoder and voder]]
