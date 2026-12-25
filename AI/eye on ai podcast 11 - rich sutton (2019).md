# Eye on AI Podcast #11 ("My Life So Far") — Rich Sutton & Craig Smith (April 4, 2019)

A wide-ranging biographical and technical interview with Craig Smith tracing Rich Sutton's path from introspective childhood questions to founding [[reinforcement learning]] and [[temporal difference (td) learning|TD learning]], surviving cancer, and forecasting human-level AI.


Source: [Eye on AI (Transcript)](https://www.eye-on.ai/s/EP11RichSuttonTranscriptv2.docx) | Raw: [[raw/EyeOnAI_EP11_RichSutton.txt]]

---

## 1. Early Spark & Behavioral Psychology Roots
- **The high-school paradox:** Exploring Fortran in school, Sutton wondered how rigid machines that only follow literal commas could produce minds—building early cortex simulations on an IBM machine in Explorers and writing to Marvin Minsky for study advice.
- **Stanford psychology over neuropsychology:** Disillusioned by inconclusive neuropsychology, he turned to rigorous experimental behavioral psychology—specifically [[operant and pavlovian conditioning]] (prediction learning vs. goal-directed control learning)—while programming Stanford AI Lab robot arms under Tom Binford and John McCarthy.

## 2. Founding Reinforcement Learning & Temporal Difference Learning
- **Harry Klopf & UMass (1977):** Inspired by Klopf's obscure report on "neurons that want something" (units acting to influence the world rather than just match labels), Sutton finished Stanford early to join Andy Barto's Air Force-funded adaptive-networks program in UMass's [[cybernetics]] / brain-theory department.
- **Evaluative vs. instructive feedback:** Clarified how [[reinforcement learning]] differs from [[supervised learning]]: rewards evaluate actions *without* telling the agent what the best action would have been, so actions actively affect future world states.
- **TD learning ("learning a guess from a guess"):** Developed [[temporal difference (td) learning]] (1988), inspiring [[q-learning]] (1989) and [[td-gammon]] (1992), by bootstrapping value estimates across consecutive predictions—grounded finally by real outcomes, enabling teacher-free learning in AlphaGo and AlphaZero.

## 3. AI Winters, Cancer & Future of AI
- **Resilience through [[ai winter|AI winters]] and melanoma:** Laid off from GTE and later AT&T Labs during AI winters while battling Stage IV metastatic melanoma (2% survival odds, four recurrences), Sutton wrote the RL textbook with Barto and moved to the University of Alberta in 2003 alongside Jonathan Schaeffer, Mike Bowling, and Dale Schuurmans.
- **Next frontier & timelines:** Moving beyond fixed game rules to **learning a world model** for planning ([[model-based reinforcement learning]]), using [[deep learning]] as function approximators for generalization. He dislikes the term "[[artificial general intelligence (agi)|AGI]]" as an insult to narrow AI, forecasting human-level intellectual capabilities with 25% probability by 2030, 50% median by 2040, and 10% risk of civilizational self-destruction.

---

## Concept Index
- **Reinforcement Learning & ML:** [[reinforcement learning]], [[temporal difference (td) learning]], [[q-learning]], [[td-gammon]], [[supervised learning]], [[model-based reinforcement learning]], [[deep learning]], [[value function]]
- **History, Psychology & Philosophy:** [[operant and pavlovian conditioning]], [[cybernetics]], [[ai winter]], [[artificial general intelligence (agi)]], [[turing award]]
