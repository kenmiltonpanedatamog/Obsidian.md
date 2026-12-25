# The Bitter Lesson — Rich Sutton (March 13, 2019)

A foundational essay by Rich Sutton arguing that across 70 years of AI research, general methods leveraging massive computation consistently outperform approaches built on hand-crafted human domain knowledge—a principle formalized as [[the bitter lesson]].


Source: [Incomplete Ideas](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) | Raw: [[raw/The Bitter Lesson.md]]

---

## 1. The Core Thesis & Moore's Law
- **Compute wins over human priors:** General-purpose methods that scale with computation beat domain-specific human engineering by a large margin over the long run.
- **Why this happens—[[moore's law]]:** Exponentially falling cost per unit of computation means that while researchers treat available compute as fixed in the short term, massively more compute arrives slightly beyond a typical research project's horizon.
- **The researcher trap:** Leveraging human domain knowledge yields quick, personally satisfying short-term gains, but creates psychological commitments and added complexity that block methods from exploiting future compute.

## 2. Four Historical Domains Confirming the Lesson
- **Computer chess (1997):** Deep search on specialized hardware defeated world champion Garry Kasparov using massive [[tree search]], dismaying chess researchers who had engineered human chess structure and dismissed it as "brute force."
- **Computer Go (~20 years later):** Initial efforts avoided search by encoding human Go knowledge, only to be swept away once large-scale [[tree search]] combined with [[self-play]] to learn a [[value function]].
- **Speech recognition & [[natural language processing (nlp)|NLP]] (1970s DARPA onward):**
  - Rule-based systems encoding words, phonemes, and vocal-tract knowledge lost to statistical computation using [[hidden markov model (hmm)|hidden Markov models (HMMs)]].
  - Statistical methods later gave way to [[deep learning]] with even fewer human priors and much larger training sets and compute.
- **Computer vision:** Early hand-crafted pipelines searching for edges, [[generalized cylinders]], or [[sift (scale-invariant feature transform)|SIFT]] features were discarded in favor of [[deep learning]] [[convolutional neural network (cnn)|convolutional neural networks]] retaining only convolution and basic spatial invariances.

## 3. Two Takeaways for Building AI Agents
- **Scale only general methods:** The two techniques that continue to scale arbitrarily with increased compute are **[[tree search|search]]** and **learning** (via [[self-play]] and [[deep learning]]).
- **Build meta-methods, not discoveries:** The external world—space, objects, multiple agents, symmetries—is irredeemably complex. Rather than building simplified mental models into [[ai agent|AI agents]], engineers should build meta-methods that can discover and approximate that complexity on their own.

---

## Concept Index
- **AI & Machine Learning:** [[the bitter lesson]], [[ai agent]], [[deep learning]], [[self-play]], [[value function]], [[tree search]], [[hidden markov model (hmm)]], [[natural language processing (nlp)]], [[convolutional neural network (cnn)]]
- **Computer Vision & Hardware:** [[sift (scale-invariant feature transform)]], [[generalized cylinders]], [[moore's law]], [[scaling laws]]
