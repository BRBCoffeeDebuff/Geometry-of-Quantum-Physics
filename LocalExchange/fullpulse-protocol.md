# 82Y · Does optimizing only the final reading recover practical precision?

1 January 2027 UTC · [Source b8fcb9ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b8fcb9ef443a60a79fd99327934697a7439f6cba) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Apply the [82X](weightspectrum.md) variational formula, with its scalar reduction by conjugation and interchange, to the two **fixed** early instruments of [82W](twokept.md). There is no new claim about the underlying phase ensemble or the detector model. Which part of the loss at 64 reference photons is forced by these early choices, and how close do they bring a qubit to the joint optimum on unselected launches?

The [82X screen](weightspectrum-protocol.md) covers general minimum-error exclusion. [Bandyopadhyay et al., Eqs. (3)–(4)](https://arxiv.org/pdf/1306.4683#page=3), [published](https://doi.org/10.1103/PhysRevA.89.022336), give independent feasibility tests. [Diebra et al., Eq. (5)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), apply before the rank-reducing early read. [Van Enk, Eqs. (18)–(19)](https://arxiv.org/pdf/quant-ph/0207142#page=4), [published](https://doi.org/10.1103/PhysRevA.66.042308), uses finite optical references for binary discrimination. [Nakahira et al., Fig. 2](https://arxiv.org/pdf/1706.02125#page=3), [published](https://doi.org/10.1103/PhysRevA.97.022320), bound separate measurements at a temporal cut for ternary identification. [Blume-Kohout et al., pp. 1–2](https://arxiv.org/pdf/1201.6625), [published](https://doi.org/10.1038/srep01800), cover coherent compression. These do not give the optical cost for the specific first operation in this test. Checked the earlier and later receiver, elimination, online discrimination and compression searches. Some records were available only as snippets. No priority claim for a numerical application.

## Held fixed

Use the [previously specified](twokept-protocol.md) smaller root as primary. The larger root remains secondary. Count all trials. Mean signal 0.5, both portions equal, reference means 64 and 256. Test added error at most 0.000020 above the unrestricted joint optimum and, separately, 99% power at the earlier one-sided test of 2,992 independent launches with at most one error and adverse bias 0.000020. Predict before sampling. Retain both root results and the unoptimized table. Do not choose the better root after seeing the late count.

Check the two certificate directions on each appreciably occupied pair. Bound total probability of any unevaluated counts below $10^{-10}$ for the primary cases and state an operational fallback. Use a separate scalar optimization on a sample of branches, the preceding Hermitian semidefinite solver's 25 + 25 bracket, standard one-sector and Poisson-composition checks, and a qubit in which all ordinal input probabilities are treated as equal as a broken late control. Compare the old weighted meter, and retain any failed tolerances. Require total numerical bracket width below $10^{-8}$ without relying on the samples. Separate floating point diagnostics and binomial uncertainty. Hold out means 0.25 and 1, a different time division and additional reference powers. Recheck where 99% power becomes possible, distinguishing an achieved setting from a necessary one.

## Search log

~~~text
phase reference finite power coherent states sequential measurement exclusion optimal binary compressed qutrit receiver unknown relative phase resource
quantum state exclusion finite energy reference weighted exclusion probability collective vs local coherent three phase states trine receivers numerical
online discrimination trine quantum memory unknown number of copies qubit optimal guess rate sequential prefactor
quantum states weak reference pulses phase van Enk relative phase upper bound 3-PSK energy error receiver
state elimination coherent optical ternary states receiver split signal finite memory approximate optimum 2026
antidistinguishability state exclusion online local dimension bounded quantum memory symmetric states with classical flags costs
photon counting with feedback finite phase reference photon number resolutions trine sequential minimum exclusion classical state
minimum error exclusion receiver quantitative bounds semidefinite joint phase-shift keying three coherent Bayesian optical adaptive
"phase" "quantum state exclusion for group-generated" arxiv arbitrary pure letters local receiver
phase receiver QPSK trine "reference pulse" phase randomized "state elimination" unambiguous optical minimum cost measurement comparison
quantum measurement memory finite optical references ternary coherent discrimination compression qubit minimal dimension error achievable upper bound
quantum sequential measurement "minimum error" exclusion online trine unknown photon count gram optimization "quantum data gathering"
~~~
