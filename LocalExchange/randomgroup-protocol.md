# 77G · Can one random group expose fractional deposits in a finite array?

1 January 2027 UTC · [Source 28e89620](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/28e896207ca4b3111639f3fbd4a67a3cf143d581) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

[77F](threescores.md) required exact invariance of a distribution over all pairs. [37O](../OpticalStates/joint-finite.md) uses a trusted blank and independent subdivisions. [73T](threeenergies.md) uses an infinite refinement for an exact result. Try a different target at **one finite resolution**. Conditional on a vector of nonnegative deposited amounts in calibrated units, choose a random group of the cells after deposition. Measure the group total. Can a bounded periodic function of that one sum control both the squared distance of the vector to the integer grid and the **net amount** left after rounding, independently of the number of cells? Allow arbitrary correlations between cells. Try fair independent inclusion, exactly half, and first choosing the size uniformly from zero through all cells.

## Prior ingredients and limits

* [Nguyen and Vu, Eq. (12) and immediately following inequality](https://arxiv.org/pdf/1004.3967#page=12), [Advances in Mathematics](https://doi.org/10.1016/j.aim.2011.01.005), bounds the product of cosines by squared distances from integers. Compare [Tao and Vu, Eq. (8)](https://arxiv.org/pdf/math/0511215#page=13). We use a fixed counting angle and vary inclusion probability, with no search for arithmetic structure in unknown weights.
* [Owen, Multilinear Extensions of Games](https://doi.org/10.1287/mnsc.18.5.64), Management Science, and [Okhrati and Lipani, Algorithm 1](https://arxiv.org/pdf/2010.12082#page=3), arXiv version, for the integral of Bernoulli subset averages. Here the sum of measurements is tested modulo one. [Riwar, detector resolution, Eq. (4) and discussion](https://arxiv.org/pdf/2012.13012#page=5), [SciPost Physics](https://doi.org/10.21468/SciPostPhys.10.4.093), and [fractional charges from counting statistics](https://doi.org/10.1103/PhysRevB.100.245416) concern periodicity and physical detectors in electronic circuits.
* Also screened Poisson approximation and direct comparisons of total histograms. Those can be appropriate for testing a specified output distribution. They do not by themselves check individual coordinates of a correlated vector. Indexed sources and accessible texts only. No priority claim.

## Design

Test a candidate unit calibrated separately. Score $\sin^2(\pi Y)$ on a dimensionless group sum $Y$. Check many individually tiny shares summing to two, paired opposite errors at large total and an occasional large error. Check uncertainty in selecting a group and a device adapting to the chosen group. Seek a size-independent positive lower bound when either the squared rounding residues sum to at least .25 or the net residue has magnitude at least .5. Investigate whether absolute discrepancies can be similarly controlled. Distinguish comb spacing from fundamental unit and from Poisson statistics.

For the one experimental contrast use 64 cells with a total of two units. Compare any whole allocations against a 10% mixture of launches with uniformly divided continuous energy. Use uniform group size and uniform sampling without replacement at each size. Keep 20,000 independent attempts. Assume total mean score bias at most .002 with .001 joint calibration risk. Reject the whole-step model for a large mean with one-sided sampling risk .001. Seek power .95. Treat all other settings as diagnostics. Enumerate small masks independently and compare larger trials to the exact integral. Refine samples and quadrature separately. Aim for .005 absolute agreement. Seed 77007.

## Search log

~~~text
characterization Poisson binomial independent nonnegative infinitely divisible law concentration Wasserstein coupling rare small values compound Poisson Le Cam bound marks
simple Poisson approximation rare events independent triangular array Wasserstein marked random sums coupling Binomial process Le Cam total variation Chen Stein
one dimensional empirical Wasserstein distance DKW quantile transform distribution confidence bounded interval integral CDF two sample
approximate compound Poisson decompounding Wasserstein metric gains Lévy measure Laplace transform moment stability finite support
quantum photon energy calibration transform bounded detector signals exponential model independent finite subdivision nonnegative noise Poisson common jump
site:arxiv.org Wasserstein distance empirical distribution Dvoretzky Kiefer Wolfowitz bounded measure confidence intervals distribution free
site:arxiv.org Poisson approximation Le Cam independent Bernoulli Barbour Hall upper bound total variation Chen
random subsets sum near integer inverse Littlewood Offord modulo one characteristic function product cosine Bernoulli random vector concentration
quantum optics fractionally charged quasiparticles full counting statistics periodicity charge quantization characteristic functions independent partition random detector subsets
streaming algorithms roots of unity estimator pth moments F3 random cube roots sketch frequency moments Kane Indyk Li
random thinning unknown subset totals random masks integrality property testing real-valued vectors distance integer lattice modulo one Fourier random projection
single electron charge quantization modulo charge partition noise cumulants electron bunching instrumental resolution period characteristic function
site:arxiv.org inverse littlewood offord characteristic function cos proof concentration modulo integers random sum distance to nearest integer
site:arxiv.org frequency moments estimator complex roots unity sketch Fk p norm streaming random signs
uniform cardinality random subset membership probability uniform beta distribution Shapley value integral multilinear extension Owen 1972
site:arxiv.org Shapley value integral marginal contributions sample probability p uniformly multilinear extension Owen Eq.
site:arxiv.org inverse Littlewood Offord theorem sharper cosine bound nearest integer Nguyen Vu 2011
site:arxiv.org counting statistics fractional charge current detection resolution quantization Riwar periodicity
"Multilinear extensions of games" Shapley value Owen 1972 DOI formula diagonal integral
"Optimal inverse Littlewood-Offord theorems" DOI Nguyen Vu
site:arxiv.org Shapley multilinear extension Bernoulli p uniform samples permutation formula integration Castro Okhrati Lipani
~~~
