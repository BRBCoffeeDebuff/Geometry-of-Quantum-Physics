# 78F · Can identical probabilistic receivers beat the three-counter bound?

1 January 2027 UTC · [Source 59b9fe4b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/59b9fe4b13a5788167b3b33e6a675489b0ae8223) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior results

Retain the common, secret Haar mixer of [78A](threeports.md) and any precommitted three-path field. Replace the cutoff by a common, arbitrary nondecreasing probability $f(x)$ of a mark at local integrated action $x$. The three marks are independent conditional on these actions, the function and all precommitted common causes. Permit the function itself to change with the preparation and previous launches. Test whether the optimal sole probability is still $6/7$. Seek at least a uniform gap below .95 if sharpness fails. Keep a counterexample if independence or identical response is removed. Consider rounding the probabilities to deterministic flags, averaging over thresholds and optimizing the shape of the common response.

* [Sperling et al.](https://doi.org/10.1103/PhysRevA.96.013804), Phys. Rev. A (2017), [Eqs. 3–5](https://arxiv.org/pdf/1701.07642#page=3), already allow unspecified identical response after balanced splitting of one populated input with vacuum at the other ports. In that setting even the elementary conditional binomial formula for three identical independent counters bounds the sole probability by $4/9$. We allow all inputs occupied, with no universal relation of equality between output actions.
* [Bohmann et al.](https://doi.org/10.1103/PhysRevResearch.1.033178), Phys. Rev. Research (2019), [Appendix A, Eqs. A1–A3](https://arxiv.org/pdf/1905.12645#page=6), use monotone no-click probabilities, independent conditional responses and a single input split with possibly unequal weights. Their argument compares functions of the same incident intensity at fixed weights. Our port actions can be anticorrelated even for a fixed field. [Observable nonclassicality witnesses for multiplexed detection systems](https://arxiv.org/pdf/2603.06237#page=5), preprint (2026), §III A, Eq. 16 and following discussion, treats identical on-off detectors, uniform splitting and generalizations.
* [78A's screen](threeports-protocol.md) covers interlacing, spacings and Kochen–Specker colorings. [78B](quietpair.md) covers the sharp pooled inequalities for common hard cutoffs. Also checked related stochastic colorings, independent threshold strategies, citation leads and subsequent optical work. Open articles and index snippets only. No priority assertion.

## Registered comparison

One photon with .95 uniform reporting efficiency through the same lossless mixer gives .95 sole, .05 blank and no multiple reports. Use no dimmer. Keep all events. For a proven wave ceiling $c$ use the smallest one-sided binomial cutoff at size .001 for $c+.002$ at 16,384 scheduled launches. Require power .95 at .948 or flag underpower. Allocate an additional .001 calibration risk. Budget .002 conditional harmful changes on each side. This would be one additional decision, other examples diagnostic.

Simulate independent Gaussian QR bases and actual local coins, compare rank one with simplex integration, clip at a repeated upper eigenvalue, test scalar input, a hard threshold, ramps, a multi-step function, dark probability and a response chosen to stress the proposed bound. Separate grid refinement and sampling, test arithmetic to $10^{-8}$, use six standard errors for sampling checks plus integration tolerance. Break independence deliberately and check a shared random cutoff separately. Seed 78006.

## Search log

~~~text
three port optical random unitary Haar single click threshold independent stochastic response monotone detection classical field anticorrelation bound
site:arxiv.org single photon anticorrelation classical wave splitting detector nonlinear unknown detector response multiplexing arbitrary classical light sub-binomial statistics
site:arxiv.org monotone detector response unknown joint click probability coherent states photocounting nonclassicality detector-agnostic multiplexed detectors
site:arxiv.org threshold detector classical light single photon detector noise sensitivity monotonic response independent imbalance random polarization optics
uniform Dirichlet simplex independent monotone Bernoulli success exactly one sharp bound maximum probability iid random thresholds competitive selection
probability exactly one success uniform random spacing box independent identically distributed random threshold optimization partition Dirichlet simplex
site:arxiv.org independent identical monotone strategies probability exactly one anonymous election correlated private signals symmetric equilibrium threshold team random resource allocation
site:arxiv.org stochastic threshold monotone function rounding measurable maximum one-in-three simplex measurable colorings extremal
site:arxiv.org single-photon multidetector click counting classical model random phases semi-classical detector correlated stochastic response antibunching
site:arxiv.org 2026 nonclassicality detection using multiplexed detectors detector independent unbalanced unknown response joint statistics single photon
Kochen Specker coloring success random basis stochastic strategy optimal qutrit probabilistic frame function 6/7 Haar
site:arxiv.org "Kochen-Specker" qutrit measurable coloring random basis thresholds complex maximal fraction success appleby stochastic
site:arxiv.org "Detection-device-independent verification of nonclassical light" optical nonclassical witness irregular responses 2025 2026
site:arxiv.org quantum contextuality stochastic response function qutrit approximate Kochen specker fraction bases rays exactly one black orthonormal
site:arxiv.org three qutrit Haar universal basis threshold ontological models Werner steering visibility max coordinate classical postprocessing
site:arxiv.org stability Gleason frame functions L2 random bases deterministic coloring noise independent events qutrit Kochen
site:arxiv.org randomized threshold Bell inequalities simplex distribution stochastic click detectors common response classical fields Dirichlet correlations
~~~
