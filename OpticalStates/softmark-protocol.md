# 53A · Can noisy path identification still select the wave?

30 December 2026 UTC · [Source ac4b912](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac4b912880ddf611bbed0339fef6328caf887759) · [Plan](../RESEARCH_PLAN.md)

## What must be bounded

Retain [52Z](pathmark-proof.md) and fix $m\ge3$ paths. Allow maximum expected absolute-order cost $B\le1+\epsilon$. Let a fixed POVM miss the prescribed path with probability at most $e$ for every permuted and rephased path calibration, counting all misses as errors. For arbitrary subsequent mixers seek a uniform total variation bound relative to the conventional single marker, going to zero at fixed $m$ as both errors vanish. Separate control of the relative wave representation from control of the measured histogram. Allow signed orders, mixtures, spectators and arbitrary continuous common shifts. Do not claim total variation stability of absolute charges. A broader hope is a bound on the path histogram independent of $m$. Look for coherent counterexamples.

Conventional passive quantum optics gives $|V_{i1}|^2$ with ideal paths and an ideal reader. A classical wave gives the same normalized intensities, with no stochastic record process. In the noisy comparison ordinary quantum mechanics uses the same actual POVM and representation as the tested model. No violation of quantum theory is predicted.

## Prior results

* [Information capacity with physical assumptions, Eq. 7](https://arxiv.org/pdf/2405.07231#page=5), [Quantum](https://doi.org/10.22331/q-2025-02-18-1637), bounds discrimination with a shared vacuum. [Prepare-and-measure scenarios with photon-number constraints, three and four states on p. 3](https://arxiv.org/pdf/2412.13000#page=3), [published](https://doi.org/10.1103/glty-kkbp), explicitly recovers related expressions. These allow independent codewords. Here the words and their possible faults have a common group action.
* [Shi et al.](https://doi.org/10.1103/PhysRevA.100.042108), [p. 2](https://arxiv.org/pdf/1904.05692#page=2), study overlap-based measurement characterization. [Process fidelity from limited input states](https://doi.org/10.1103/PhysRevA.89.012323) and [2026 receiver benchmarking preprint](https://arxiv.org/abs/2607.25702) concern different measurement promises. The group and surface inputs are reviewed at [52Z](pathmark-protocol.md). These selective searches and citation checks do not establish priority.

## Independent checks

Check the spin and weight inequalities by integer branching independent of the proof. Attack the tight three-path case with a hidden scalar and an opposite pair. Try a low-rank detector rotation on larger arrays. Require $10^{-9}$ absolute agreement on deterministic identities. Use seed 5301 for separate random trials and hold out $m=7$ and $m=128$ where feasible. A diagnostic on two disjoint sets of outputs will count every launch. Choose the competing devices separately from the measured data and set a single rule before simulating trials.

## Queries

~~~text
1 robust rigidity path discrimination minimum energy absolute generator arbitrary U(m) representation orthogonal marks path distinguishability passive linear optics undetermined photon number
2 site:arxiv.org energy constrained communication self testing quantum states M-ary discrimination near vacuum optimal fidelity 2026 dimension assumption overlap bounds
3 site:arxiv.org robust calibration measurement error average quantum measurement certification basis states off diagonal distance POVM fidelity computational basis overlaps
4 site:arxiv.org semi device independent robust self testing states measurements under energy constraints guessing probability overlap self testing photon number
5 site:arxiv.org SU(n) minimal dimension ratio weights non-minuscule representations fundamental orbit multiplicity zero weight adjoint upper bound
6 site:arxiv.org noisy multiport interferometers single photon self testing prepare and measure energy arbitrary unitary representation passive optics phase calibration
7 site:arxiv.org 'energy' 'guessing probability' 'vacuum component' almost dimension quantum communication states 2024 2026
8 site:arxiv.org operational distance measurement average fidelity classical calibration error POVM ideal projective measurement worst case total variation inequality
9 site:arxiv.org efficient measurement certification average fidelity POVM measurement fidelity classical basis states readout quantum tomographic bounds
10 site:arxiv.org optical energy constrained semi-device independent communication coherent states vacuum component correlations self-testing almost measurements 2026
11 site:arxiv.org weight multiplicity zero weight bound proportion simple Lie group adjoint nontrivial representation maximal torus invariant vectors
12 site:arxiv.org quantum state discrimination square root measurement symmetric family equal overlaps tight minimum error success exact common component
~~~
