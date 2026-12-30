# 47H · How many receivers must share entanglement?

30 December 2026 UTC · [Source 2ea8165](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2ea816515918297be6781454609c41ba4f2d8175) · [Plan](../RESEARCH_PLAN.md)

## Question and prior results

Retain the collective displacement of [47G](onenote.md). Replace the exact state description by a bound $k$ on entanglement depth across receiver modes. Mixtures may use different groupings. Seek a scalar constraint from average local variances and one collective variance. When is it a constraint on visibility itself?

* [Gessner, Pezzè and Smerzi, (9), (24)–(25)](https://arxiv.org/pdf/1702.08413#page=4), [Quantum](https://doi.org/10.22331/q-2017-07-14-17), give precisely the underlying separable squeezing criterion. [Hyllus and Eisert](https://doi.org/10.1088/1367-2630/8/4/051) develop general covariance witness optimization. [Teh and Reid, Criteria (2)–(5)](https://arxiv.org/pdf/1310.2690#page=5), [PRA](https://doi.org/10.1103/PhysRevA.90.062337), and [continuous-variable hierarchies](https://doi.org/10.1103/PhysRevA.90.052321) are related. Counting the number of groups and limiting the largest group are different constraints.
* Recent preprints [2609.10984, Theorem 1, Eq. (11)](https://arxiv.org/pdf/2609.10984#page=3) and [2609.36336, Theorem 1](https://arxiv.org/pdf/2609.36336#page=3) discuss partition rigidity for Gaussian states. Avoid relying on rigidity. Aim for a test valid for arbitrary mixtures from their moments alone.
* See [47G](onenote-protocol.md) for the Gaussian extremizers. Remaining issue is a closed bound for this particular collective coordinate, tight examples, and a check against using a single displacement as a substitute for the variance. Some sources accessible only as excerpts or preprints. No priority inference.

## Frozen tests

Require a proof against all allowed mixtures, including classically fluctuating means and partitions. Test sharpness for equal blocks and optimize over uneven partitions independently. Check numerical feasibility and objectives at $10^{-6}$. Compare a separable mixture sharing one random oscillator number across all sites to the Gaussian rule, with exact thermal marginals. Use measured variance on the unmarked input as the primary statistic for $N=16,x=2,r=1,D=4$ of 47G. Bound the largest excludable depth at known moments and give a finite-sample proposal with explicit assumptions about tails, calibration and repeated preparations. No claims based on visibility alone without a distributional check.

## Queries

~~~text
1 continuous variable entanglement depth k producibility variance collective position momentum squeezing local energy tight criteria covariance matrix multipartite oscillators
2 site:arxiv.org entanglement depth continuous variable modes homodyne entanglement k-producible bound squeezing total momentum distributed sensing variance network
3 site:arxiv.org k-producible generalized spin squeezing arbitrary quantum systems local sum observables continuous variables entanglement depth partition variance
4 site:arxiv.org covariance matrix k-producible mode entanglement depth optimal criterion Gaussian multimode thermal state entanglement Young diagrams
5 site:arxiv.org Gaussian states test entanglement structure variance criterion full k separability k producibility covariance multipartite 2026
6 site:arxiv.org entanglement depth witnesses bosonic quantum fields quadratures optical modes arbitrary Gaussian collective uncertainty relation squeezing photonic
7 site:arxiv.org nonlinear entanglement witness characteristic function multipartite gaussian non Gaussian states displacement expectation separable continuous variable
8 site:arxiv.org 'entanglement depth' 'Gaussian states' collective entanglement multimode depth optimization squeezing Gessner partition
9 site:arxiv.org 'k-producible' continuous variables oscillator variance entanglement depth criterion arbitrary spin Hamiltonian collective position momentum witnesses squeezed light
10 site:arxiv.org 2609.10984 follow up separability rigidity Gaussian k-producible structure partitions 2026
11 site:arxiv.org k partition entanglement structure Gaussian squeezing covariance matrices k-separability variance continuous-variable producible criteria Teh Reid
12 site:arxiv.org 'entanglement depth' quadrature variance squeezed entanglement witness group size multiparty continuous variable spins splitting BEC network
~~~
