# Statistical Learning Theory

**Statistical Learning Theory**, pioneered by Vladimir Vapnik and Alexey Chervonenkis, provides the mathematical foundations for supervised machine learning by bounding **expected risk** (generalization error on unseen i.i.d. data) using **empirical risk** (training error) and model capacity (VC dimension).

- Formalizes why Empirical Risk Minimization alone risks overfitting when hypothesis capacity $h$ is large relative to sample size $n$.
- Assumes training and test samples share the same underlying distribution $P(x, y)$.
- François Chollet categorizes this as **system-centric local generalization**, arguing it overlooks developer-injected priors and fails to capture broad adaptation to novel tasks ([[on the measure of intelligence - francois chollet (2019)]]).

Related: [[spectrum of generalization]], [[developer-aware generalization]], [[occam's razor]], [[supervised learning]], [[on the measure of intelligence - francois chollet (2019)]]
Sources: [Wikipedia](https://en.wikipedia.org), [arXiv](https://arxiv.org)