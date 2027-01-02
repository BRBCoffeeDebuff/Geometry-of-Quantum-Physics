# 64T · Can irregular clock reports hide from the color test?

31 December 2026 UTC · [Source c0b4ef2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0b4ef2c14b2a13f061f44fd4c871258242f8030) · [Plan](../RESEARCH_PLAN.md)

## Claim and originality screen

In [64S](dimclock.md) the open sum is a pair average of clock distributions for two input phases. Arrange such pairs around an odd cycle, each pair nearly opposite. Bound the probability of **one half of a beat** without assuming a sinusoid. Try both an arbitrary list of input clocks and exact translation covariance. Check sharpness using adversarial distributions, including discontinuities and an even cycle.

* The [theorem on page 3 of Barrett, Kent and Pironio](https://arxiv.org/pdf/quant-ph/0605182#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.97.170409), and [Stuart et al., Lemma 1, Eq. (12)](https://arxiv.org/pdf/1105.0133#page=7), [PRL](https://doi.org/10.1103/PhysRevLett.109.020402), use chained inequalities to control marginals or guessing advantage. Their arguments rely on joint correlations and no signalling. Here the terms are excesses of single-laboratory optical rates. No Bell test follows.
* Odd cycle inversion is established. See [Hessert and Mallik, Theorem 1.4 citing their earlier Theorem 3.1](https://arxiv.org/pdf/2201.02580#page=2), [Linear and Multilinear Algebra](https://doi.org/10.1080/03081087.2022.2035307), also [later signed graph extension, Theorem 3.1](https://arxiv.org/pdf/2311.02792), [Linear Algebra and its Applications](https://www.sciencedirect.com/science/article/pii/S0024379524001666). Compare [operational path and phase, Eq. (1)](https://arxiv.org/pdf/0903.1921), [J. Phys. B](https://doi.org/10.1088/0953-4075/42/11/114006), and [64S's prior work](dimclock-protocol.md). The specific link examined here is to partially counted complementary output tags. Search and citation coverage incomplete. No priority claim.

## Prospective check

Use equal powers at unit carrier separation, symmetric error .01, a clock half centered at phase zero and 15 phases spaced by $14\pi/15$ in cycle order. Compare a conventional wave filter or one-excitation quantum measurement with independent spectrum and ideal time reports. Calibrate the gate and its complement on pure exits and bound absolute bias on the final inequality by .01. Use 100,000 independent launches to measure the reference gate, reject above the derived upper bound plus .025, seed 64020. The single registered gate is fixed before looking. Test arbitrary clocks by linear programming on 30 and 90 cells with agreement to $10^{-8}$. Hold out other odd lengths and stronger confusion. Try to fool the test with even cycles and underresolved higher harmonics. Distinguish sharpness for the counted inequalities from a full optical realization.

## Search log

~~~text
site:arxiv.org chained inequality telescoping perfect correlations hidden variable uniform marginal probabilities finite settings Braunstein Caves Colbeck Renner
site:arxiv.org chained Bell inequality variational distance uniform bound no signaling optimal sine cos robustness local randomness
site:arxiv.org complementary joint measurement operational phase observables non sinusoidal interference visibility higher harmonics which path phase covariant probability
site:arxiv.org phase time observable complementarity interference visibility total variation certainty which way distinguishability inequalities clock
site:arxiv.org chained inequalities operational noncontextuality phase shift continuity approximate chained inequality marginals TV distance 2026
site:arxiv.org "variational distance" "chained" Colbeck Renner lemma bound biased marginals non-signalling I_N 2012
site:arxiv.org chained bell inequalities Barrett Kent Pironio theorem maximally mixed conditional fraction randomness inequality correlations 2006
site:arxiv.org "chained" "Colbeck" experimental randomness variational distance chained 2025 2026
site:arxiv.org odd cycle circulant "inverse" I+P permutation shift signless incidence matrix unicyclic total variation bound
site:arxiv.org odd cycle incidence inverse matrix unsigned odd cycle alternating signs Moore Penrose
site:arxiv.org chained inequality odd cycle clock joint measurement phase covariance statistics noncontextuality entropy 2026
"The Inverse of the Incidence Matrix of a Unicyclic Graph" Hessert Mallik journal DOI
site:arxiv.org Hessert Mallik "Theorem 3.1" odd unicyclic graphs signless Laplacian
"Signed graphs and inverses of their incidence matrices" 2024 journal doi
~~~
