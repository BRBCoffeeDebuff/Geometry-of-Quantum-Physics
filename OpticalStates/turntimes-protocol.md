# 55Y · Can random times bound an unseen phase change with no speed limit?

30 December 2026 UTC · [Source d39dea6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d39dea6ab441cf52cb55de5c518b998bafddb17e) · [Plan](../RESEARCH_PLAN.md)

## Comparison before calculation

Keep [55X](twotimes.md)'s fixed real orthogonal time evolution, two-component paths and power measurements, and remove any upper bound on speed. Fit the commutator residual from the power matrices at each time in a bounded interval. Allow a different relative sign choice at each time. Can small residuals on a sufficiently large fraction force a **single** convention to work throughout the interval with an explicit error? Also compare a convention fixed from independent calibration. Try to defeat any inference about the instantaneous generator or a digitally sampled interval.

## Overlap with known arguments

* [LaBorde and Wilde, Eqs. 3–6](https://arxiv.org/pdf/2203.10017#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.129.160503)) test a specified group symmetry of Hamiltonian dynamics with coherent quantum resources. Our sign may vary with the time of the power fit, and the target is a uniform bound over a finite interval.
* [Bownik and Speegle, Theorem 2.1](https://arxiv.org/pdf/1206.1657#page=3) ([BLMS](https://doi.org/10.1112/blms/bds119)) state the Turán–Nazarov inequality, which can constrain exponential sums on a set of positive measure. [Recent treatment, Theorem 1.2](https://arxiv.org/pdf/2606.24823#page=3), arXiv text. Matrix elements in the generator basis are simple exponentials. Check for a direct argument requiring less spectral information.
* [Steinhaus's difference theorem](https://arxiv.org/pdf/1903.07139#page=1) ([published proof](https://doi.org/10.1080/00029890.2020.1711693)) gives a neighborhood of zero. [Sanders, discussion before Theorem 1.2](https://arxiv.org/pdf/1610.07096#page=1) ([published](https://doi.org/10.1016/j.ejc.2015.02.006)) cites Ruzsa covering as Lemma 2.14 in Tao and Vu. Disjoint translate counting is standard. We ask what constants and dependence on candidate turns suffice here. Searched related measured-set inequalities, time observability and symmetry tests. Public text and indexed sources only, no priority assertion.

## Controls

Compare the preceding four-path reversal, rapid rotations, weak changes of real frame, a fixed and a time-dependent best sign, a clock with finite ticks and a drive violating time homogeneity. Propagate real vectors, compare with direct commutators and at least one analytic expression. Separate resolution of the time integral from exact matrix checks at $10^{-8}$. Include statistical and calibration costs of an actual random-time validation. A wave test can only support predictions for the measured signal model.

## Queries

~~~text
1 Remez inequality exponential polynomials measurable subset Turan Nazarov few frequencies density time interval local estimates
2 site:arxiv.org Turan Nazarov lemma exponential polynomials arbitrary imaginary exponents measurable subset Remez bound two frequencies
3 site:arxiv.org Hilbert space unitary orbit observability time measurable subset spectral random times averaged unitary evolution rigidity
4 site:arxiv.org quantitative Steinhaus difference set positive density interval uniform length almost periodic Fourier control measured times
5 site:arxiv.org quantum average Hamiltonian tests approximate symmetry unitarity time commutator Hamiltonian certification random measurement
6 site:arxiv.org rigidity approximate group representation finite set operators connected group continuous almost invariant vectors property T time observability
7 Nazarov local estimates exponential polynomials theorem Turan lemma 1994 St Petersburg journal paper measurable sets pdf
8 site:arxiv.org Hamiltonian symmetry certification quantum property testing unitary dynamics commutation black box unknown unbounded group trajectories
9 site:arxiv.org Remez inequalities exponential sums 2026 Turan bound dimension free vector exponential system
10 site:arxiv.org quantitative Steinhaus theorem positive density translates difference set interval sum packing Ruzsa covering lemma
11 site:arxiv.org bounded number sums difference set measure density interval additive basis Steinhaus Raikov theorem diameter
12 site:arxiv.org Haar measure small balls doubling translation invariant metric compact connected groups Kemperman bound
~~~
