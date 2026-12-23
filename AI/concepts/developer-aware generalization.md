# Developer-Aware Generalization

**Developer-aware generalization**, coined by François Chollet (2019), measures a system's ability to handle situations *neither the system nor its developer* encountered beforehand—accounting for priors injected by engineers.

- Contrasts with system-centric generalization ([[statistical learning theory]]), which tests unseen inputs while ignoring hard-coded developer priors.
- Static multi-task suites or known procedural level generators fail this test because engineers can tune heuristics or sample infinite training data.
- Enforced via held-out, private novel tasks in benchmarks like [[abstraction and reasoning corpus (arc)|ARC]] ([[on the measure of intelligence - francois chollet (2019)]]).

Related: [[spectrum of generalization]], [[generalization difficulty]], [[evals]], [[statistical learning theory]], [[on the measure of intelligence - francois chollet (2019)]]
Sources: [arXiv](https://arxiv.org), [ARC Prize](https://arcprize.org)