# 53W · Does positive counting at one time slice explain a dark port?

30 December 2026 UTC · [Source feb30f2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/feb30f2857f9d24bf6eb2b2cae48c59e1c82198f) · [Plan](../RESEARCH_PLAN.md)

## Smallest test

For a symmetric primitive nonnegative transfer matrix, multiplying the left and right surviving weights at a time slice yields squares in the long interior. This is **prior work**. Test the extra assertion that a fixed positive path sum at that same slice can also recover a different measurement basis, without recomputing the two boundary vectors using the chosen detector. Use the real preparations $x=(\cos\theta,\sin\theta)$ on the whole first quadrant. They may also be prepared as the normalized Perron direction of a positive rank-one transfer for interior angles. Endpoints are separately calibrated or limits. Fix the two report weights $x^TAx,x^TBx$ with any entrywise nonnegative matrices and a positive total on all preparations. Normalize jointly. Compare to the destructive output of a balanced recombiner, $f=(1-\sin2\theta)/2$. Include arbitrary variation of the common total and separately bounded contrast of total weights. Seek the sharp worst-case discrepancy, a finite witness and explicit escape conditions. Check whether the positive Perron square is even basis invariant.

## Established overlap

* [Burda et al., Eqs. 7–9](https://arxiv.org/pdf/0810.4113#page=2), [published](https://doi.org/10.1103/PhysRevLett.102.160602), and [Duda, pp. 5–6 and discussion of Born's rule](https://arxiv.org/pdf/1111.2253#page=5), [journal DOI](https://doi.org/10.1088/1742-6596/361/1/012039). [Wetterich, transfer matrices](https://arxiv.org/pdf/1706.01772#page=5), [published](https://doi.org/10.1016/j.aop.2018.03.022), develops a broader classical wave-function framework. The test here is for the specified two-coordinate, positive bilinear insertion only. It is not a refutation of every path model.
* [Johnston and Sikora, nonnegative amplitudes](https://arxiv.org/pdf/2110.13568#page=5), [published](https://doi.org/10.1016/j.laa.2022.08.016), and [quasiprobability negativity](https://arxiv.org/abs/0910.3198) discuss positivity in different representations. [Bernoulli factory experiment, Fig. 1](https://arxiv.org/pdf/1807.04297#page=1), [published](https://doi.org/10.1126/sciadv.aau6668), and [related experiment](https://doi.org/10.1103/PhysRevLett.117.010502) motivate checking an interior zero. A qualitative impossibility by nonnegative coefficients is elementary.
* [Post-selected classical query complexity, §2 and introductory reduction](https://arxiv.org/abs/1804.10010), manuscript, connects nonnegative rational approximation to postselection. [Positive denominators, Theorem 1](https://arxiv.org/pdf/2310.12053#page=5), [published](https://doi.org/10.1137/24M1632139), uses Bernstein coefficients. Search did not settle the sharp two-coordinate error here. Coverage of rational approximation, statistical physics and neighboring fields was selective.

## Checks

First derive the symmetric and asymmetric time-slice formulas and distinguish interior, initial and terminal statistics. Try the smallest equal-input cancellation. Seek a sharp bound under unrestricted normalization and under a fixed total. Test it using asymmetric positive coefficients in numerical feasibility searches, mesh refinement, and a deliberately signed measurement. Require $10^{-7}$ agreement at the selected finite certificate and within $10^{-4}$ on a refined angle mesh. Hold out intermediate angles and total contrasts 1.5, 3 and 10. Quantify a single prospective comparison incorporating errors, losses and uncertainty in the prepared angle. Measure every launch. Ordinary coherent field intensities and ideal one-photon probabilities both give the target.

## Queries

~~~text
1 maximal entropy random walk Born probabilities stationary distribution nonnegative interference measurement basis quantum mechanics Duda amplitudes Perron ground state phase stochastic
2 site:arxiv.org maximal entropy random walk Born rule derivation quantum amplitudes interference negative weights Duda Born rule measurements
3 site:arxiv.org Schrodinger bridge Born rule reciprocal processes ground state intrinsic semigroup Nelson forward backward wave function amplitude squared position energy eigenstate
4 site:arxiv.org positive transfer matrix stoquastic Perron Frobenius quantum phases interference nonnegative basis obstructions sign problem gauge flux graph quantum walks
5 site:arxiv.org maximal entropy random walk asymmetric stationary distribution product left right detailed balance smooth bridge quantum mechanics ground state long time
6 site:arxiv.org boundary conditions classical probabilistic theories complex structures unique jump Wetterich quantum mechanics transfer matrix Born probability wave functions
7 site:arxiv.org 2026 Born rule maximal entropy random walks measurement quantum interpretation critique complex amplitudes transition probabilities
8 site:arxiv.org maximal entropy random walks Burda localization network 2009 stationary entropy Perron eigenvector squared
9 site:arxiv.org positive quasiprobability representation negativity necessary quantum theory interference destructive positivity no nonnegative representation Spekkens Ferrie Emerson
10 site:arxiv.org positive transfer matrices classical path integrals stoquastic simulation X basis measurement Born probability sign problem interference off-diagonal nonnegative observables
11 site:arxiv.org Bernstein polynomials nonnegative coefficients approximation x minus half squared zero Bernoulli factory simultaneous quantum advantage Hong Ou Mandel quantum Bernoulli factory coherence single qubit phase
12 site:arxiv.org classical simulation stoquastic quantum theory measurement effects entrywise nonnegative qubit basis computationally positive pure state completely positive matrices quantum resource nonnegativity
13 site:arxiv.org measurement with nonnegative matrix entries positive semidefinite POVM off-diagonal negative stoquastic subtheory singleton beamsplitter bases
14 !minimax positive coefficients rational approximation destructive interference squared amplitude x minus y two port visibility ratio nonnegative matrix Bernstein coefficients best approximation (1-x)^2
15 site:arxiv.org positive rational approximation nonnegative coefficients Newman Bernstein degree rational functions positive Bernstein denominators approximation rate
16 site:arxiv.org postselection classical query complexity rational approximations nonnegative coefficients Bernstein basis photons interference probabilities calibration
17 site:arxiv.org quantum Bernoulli factory 1/2 sqrt p(1-p) Hadamard quoin measurement J Dale Rudolph Jennings constructive Bernoulli factory
18 site:arxiv.org measurement probability fixed endpoint partition function classical path counting Born rule destructive interference quantum maximal entropy random walk negative transfer matrix Duda
~~~
