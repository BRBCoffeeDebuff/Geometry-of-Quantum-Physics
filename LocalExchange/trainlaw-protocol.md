# 76E · What can the total deposit tell us about the incoming pulse?

1 January 2027 UTC · [Source 7983d471](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7983d471af47da3194c61b0e819f34b7a5ff5797) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior results

Remove the sharp-input premise of [76D](borrowed.md). Keep independently prepared copies of the same pulse and one unchanged finite energy budget for everything except the cumulative reading. Test whether the full single-input energy law, or at least its intrinsic spread, can be inferred from output totals. Allow coherent mixing and avoid measuring input energy on the same runs. Distinguish an exact limit of transforms from a statistically feasible finite test.

* [Wachtel, Vollmer and Altaner, Proposition 1](https://arxiv.org/pdf/1407.2065#page=8), [PRE](https://doi.org/10.1103/PhysRevE.92.042132), already show invariance of a scaled cumulant generating function to a boundary term for stochastic currents. [Full statistics of energy conservation, theorem and Eq. (6)](https://arxiv.org/pdf/1503.07333), [PRE](https://doi.org/10.1103/PhysRevE.92.032115), treat total energy changes in two-time quantum measurements under a controlled interaction. Here the initial and final energy sums are preserved exactly and only one final subsystem total is observed. The finite width of the other subsystem is the crucial input.
* [Convergence of large deviation estimators](https://arxiv.org/abs/1409.8531), [PRE](https://doi.org/10.1103/PhysRevE.92.052104), introduction and numerical examples, motivates checking the sampling cost of exponential averages. [75S](threeflags-protocol.md) reviews width, variance and survival amplitudes. The angle between a vector and the vector with each energy component rotated, the arc bound on its overlap and the triangle inequality are standard. Here the rotation argument is a numerical analysis of actual meter readings. Its parameter is inverse energy, not an inferred time.
* Public papers and indexes including current statistics, conservation, storage, quantum fluctuations, repeated interactions, optical inference, the speed limit and later works. No claim of priority for boundary terms, variance or the projective angle.

## Fixed checks

Use a coherent superposition of energies 1 and 2 with equal probabilities, a sharp reference at 1.5, and a store of range 1. Check 4 through 256 pulses, allowing initially coherent auxiliaries and repeated energy-conserving mixing. Compare a direct small quantum evolution, a different recursion for long blocks, a controllable classical delay and analytic transform limits. Verify identities through $10^{-8}$. Include correlated inputs with the identical individual law, an unmonitored reset, rare trains and a frequency alias. Test an input with the same first two moments but a different full law. Try to compare identical output histograms with a different input chronology.

For the finite primary comparison use pairs of independent 64-pulse totals, score the cosine of .25 times the difference in the chosen energy units. Allow .005 additive score bias, $2^{15}$ pairs, one-sided error .001 to reject a sharp source. Keep all pulse positions, no postselection, no optimization over phase. Use seed 76005, 20,000 synthetic repetitions. Check whether the direct Laplace estimator at inverse energy 1 can work at that size. Other comparisons exploratory.

## Search log

~~~text
scaled cumulant generating function current conservation bounded boundary term gauge invariance fluctuations current statistics finite reservoir
site:arxiv.org "gauge invariance" "current" asymptotic fluctuation statistics Markov currents Wachtel Vollmer Altaner scaled cumulant
site:arxiv.org quantum heat exchange large deviations bounded energy reservoir boundary terms full counting statistics conserved energy equality currents
site:arxiv.org scaled generating function bounded differences exponentially equivalent large deviations thermodynamic fluctuation theorems boundary terms
site:arxiv.org photon source full counting statistics inference input power output photon correlations finite detector memory quantum energy conservation measured noise
queue bounded buffer input output identical effective bandwidth lossless departures scaled cumulant generating function queueing stationary applications
site:arxiv.org quantum repeated interactions measurement source incoming energy law finite memory system large deviations energy currents exchange conservation laws
site:arxiv.org stationary single electron fluctuation transport quantum dot transmitted reflected zero frequency current noise conservation finite charge asymptotic
site:arxiv.org conservation first law energy transfers large deviations quantum statistics Benoist Panati direct cumulant generating function two times
site:arxiv.org Jakšić Landauer repeated interaction systems trajectory energy fluctuations large deviations entropy full counting statistics
site:arxiv.org gauge invariance current fluctuation statistics bounded term stochastic thermodynamics 2025 2026
site:arxiv.org empirical scaled cumulant generating function rare events estimation finite size convergence large deviation sampling
site:arxiv.org characteristic function work quantum speed limit Bures angle energy fluctuations moments time energy distribution distinguishability cosine fidelity Mandelstam Tamm
site:arxiv.org characteristic functions width survival amplitude Wootters quantum speed limit Fleming angle cos spectral width generator bound orthogonal time
site:arxiv.org quantum thermodynamics characteristic function full counting statistics energy conservation finite time bounds fidelity limits energy cumulants source battery
site:arxiv.org bounded perturbations characteristic functions distributions quantum Bures angle transport Wasserstein energy statistics commuting Hamiltonian powers
~~~
