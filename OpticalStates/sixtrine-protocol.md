# 57I · Can one three-output analyzer refute the binary-optimal sphere?

31 December 2026 UTC · [Source 0bdc8ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0bdc8efaecd3a3d4f286fe60dbce318e9435dc6e) · [Plan](../RESEARCH_PLAN.md)

## Precisely which prior result?

The [57H hemisphere](spherepair.md) is fixed. It succeeds for every binary test. Keep its preparation distributions exactly, allow an arbitrary stochastic three-output response to the stored direction, and ask how much visibility of a noisy trine analyzer it permits. Seek a bound using six individual input directions and no full tomography.

* [Oszmaniec et al., PRL 119 (2017), Lemma 2, Eq. (5)](https://arxiv.org/pdf/1609.06139) characterizes projective simulability for qubits by mixtures of binary measurements. [Guerini et al., J. Math. Phys. (2017)](https://doi.org/10.1063/1.4994303) develops measurement simulability. A general reader of the random direction need not first select a binary test.
* [Robust Certification of Non-projective Qubit Measurements without Inputs, preprint, Theorem IV.2 and construction following (32)](https://arxiv.org/pdf/2611.33559#page=8) already gives the local trine visibility $\sqrt3/2$ via equal mixing over three pairwise difference axes. Two such local projective mixtures on a singlet give their joint visibility $3/4$. Use the known local construction as a lower bound. The target upper bound here allows arbitrary readers of the cosine distribution, with a single local preparation and measurement.
* [Tavakoli et al., Science Advances (2020), example II, Eq. (22)](https://arxiv.org/pdf/1811.12712#page=9) tests the trine using a prepare-and-measure witness and additional binary measurements. [Renner et al., PRL (2023)](https://arxiv.org/pdf/2207.02244) gives a different simulation with shared resources. [57H screen](spherepair-protocol.md) covers the original model and pairwise comparison. Searched by optical, operational, projective-simulation and hidden-variable terminology, including later papers. Some full texts and citation chains were unavailable. No priority claim for a threshold, test or construction.

## Frozen comparison

Take three coplanar unit Bloch vectors $n_i$ at 120 degrees. Prepare each of the six ordered directions $(n_i-n_j)/\sqrt3$ with equal probability. Compare quantum probabilities $(1+v x\cdot n_i)/3$ with an arbitrary reader of one classical direction, visibility $0\le v\le1$. For input $ij$, assign score +1 to the third label, −1 to $j$, zero to $i$. The quantum prediction is $v\sqrt3/6$. Compute the maximum directly by integrating the largest of three response scores. Compare with the projective-mixture value $1/4$. A single violating response invalidates the bound.

Use angular quadrature, independent sphere draws, and a linear program over stochastic responses on refined grids with allowed cell variation bounded separately. Target $10^{-8}$ for analytic identities, six standard errors plus five trials in simulation. Seed 55709. Include visibility .8 and .95, a nearest-direction control, a preparation tag that bypasses the sphere and a lost-trial control. A failure must not be inferred by assuming the three effects use their separate binary readers.

For the prospective ideal discrimination score, use 100,000 independently randomized launches, total false-rejection budget .005 split into .004 for sampling and .001 for joint calibration. Preassign all missed, multiple and invalid records a score of −1. Allow .005 in mean score for preparation and readout imperfections. Evaluate a design at $v=.99$ and 99% valid fraction independent of the ideal scores, also one at 95%. Keep every launch. Report which efficiencies actually suffice and what a null would mean.

## Queries

~~~text
1 trine POVM projective simulation sqrt 3 over 2 threshold Kochen Specker hemisphere hidden variable six preparations projective-simulability qubits
2 site:arxiv.org trine measurement simulation projective measurements sqrt 3/2 threshold Oszmaniec Guerini projective simulability depolarizing noise qubit trine
3 site:arxiv.org 'Kochen-Specker' 'trine' qubit simulation POVM trine measurement projective simulability classical prepare measure impossibility classical communication
4 site:arxiv.org certification nonprojective trine measurement six states prepare and measure witness projective simulability analytical bound
5 site:arxiv.org Kochen Specker simulation hemisphere qubit general POVMs two bits qubit Toner Bacon protocol projective measurements generalization model fails trine
6 site:arxiv.org classical simulation qubit POVM projective 'Kochen-Specker model' incompatible extension Montina sphere hidden variable model POVM extension Renner shared randomness
7 site:arxiv.org trine measurement witness prepare measure projective simulation antipodal six inputs dimension semi device independent randomness projective qubit trine six states
8 "trine" "projective-simulable" visibility 0.866 noisy POVM simulation trine quantum detection three states
9 site:arxiv.org qubit trine projective simulability trine critical visibility 0.866025 noise trine simulation binary measurements threshold
10 site:arxiv.org six states POVM trine six pure states six preparations witness projective measurements prepare and measure three outputs classical hidden variable qubit projective simulation
11 site:arxiv.org simulating general POVM on Kochen Specker model 'qubit' model non-projective measurement hidden variables model impossible Renner two shared random vectors
12 site:arxiv.org qubit POVM 'Kochen-Specker model' extension generalized measurements ontological hidden variable representation fails projective measurements single qubit POVM
13 site:arxiv.org qubit three outcome POVM robustness binary simulability trine 'sqrt{3}' 2017 2026 three outcomes critical visibility
14 site:arxiv.org 'noisy' 'trine'  projective simulation relation measurement incompatibility sqrt(3)/2 joint measurement qubit thresholds incompatible 2025
15 site:arxiv.org 'Kochen-Specker' ontological model 'trine' 'POVMs' qubit model psi epistemic consideration extension prepare measurement probability positive ontological distinctness
16 site:arxiv.org exact thresholds trine POVM 0.866 projective simulation 'Simulability' critical visibility Grothendieck 2026
17 site:arxiv.org "trine" projective measurements "visibility" sqrt(3)/2 Oszmaniec noise measurement incompatibility simulability
18 site:arxiv.org 'Kochen-Specker' Werner model cosine distribution 'POVM' extension qubit generalized measurements local hidden simulation any qubit POVM 2025 2026
~~~
