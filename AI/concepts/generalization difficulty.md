# Generalization Difficulty

**Generalization difficulty** ($GD$), formalized by François Chollet (2019) via [[kolmogorov complexity|relative algorithmic complexity]], measures how much an evaluation solution differs from the shortest optimal training-time solution and the system's initial state.

- Defined as $GD^\theta_{IS,T,C} = H(Sol^\theta_T \mid TrainSol^{opt}_{T,C}, IS_{t=0}) / H(Sol^\theta_T) \in [0,1]$, capturing developer-aware novelty.
- Preparing for future uncertainty is antagonistic to policy compression ([[occam's razor]] alone), since shortest training rules discard useful data.
- Exposes static benchmarks where memorization or surface shortcuts suffice ([[on the measure of intelligence - francois chollet (2019)]]).

Related: [[kolmogorov complexity]], [[developer-aware generalization]], [[skill-acquisition efficiency]], [[occam's razor]], [[on the measure of intelligence - francois chollet (2019)]]
Sources: [arXiv](https://arxiv.org), [ARC Prize](https://arcprize.org)