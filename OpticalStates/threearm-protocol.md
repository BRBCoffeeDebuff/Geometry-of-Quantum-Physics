# 43T · Can three coherent paths test every integer shift?

30 December 2026 UTC · [Source 3d35208](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3d352088529430b072788bb958cc8adef9ff9337) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

In [43S](twomix-proof.md) full phase resolution detects a nonlinear preparation while a fixed four-setting array can be blind. Replace the array by a probability at a single nominally dark port. Try a random phase origin, two independent random increments and three coherent preparations on a progression. For more than two input components try partitioning the controls into two groups at random. Seek a dimension-independent lower bound despite signed shifts and arbitrarily high harmonics. Separate exact phase control from finite accuracy.

* [Annihilating filter Eq. (33)](https://arxiv.org/pdf/1502.07577#page=6), [IEEE TSP](https://doi.org/10.1109/TSP.2015.2478751), gives the polynomial filter with prescribed roots for exponential signals. [Cogwheel phase cycling, Eqs. (8),(11)](https://arxiv.org/pdf/2412.07492#page=7), [published](https://doi.org/10.1063/5.0233694), treats phase increments and unwanted coherences in optical spectroscopy. [43O](phasepair-protocol.md) covers aliasing. Treat filtering and phase cycling as established.
* [Optimal beam combiner design for nulling interferometers, p. 7](https://arxiv.org/pdf/1306.0179#page=7), [published](https://doi.org/10.1086/671816), explains nulling by coherent linear combinations. [43P](phasebill-proof.md) gives a specific three-path discrimination problem. Here the purpose is detecting **all** other modes by a positive averaged response, without an angular bandlimit. Weighted evolution in coherent branches is an extra physical resource.
* Also searched random restrictions, concentration of random sign sums and volume sampling. [Weighted least-squares approximation, Theorem 4.7](https://arxiv.org/pdf/2312.14057#page=10), manuscript, is related to projection with more sample points. An explicit count of signs suffices if the mask argument works. Prior art search from public sources, index and citation links, partly tangential or incomplete. No priority inference.

## Comparison before testing

1. Derive a normalized physical combiner. Test both active and missing components, an incorrect common phase character, negative shifts, the previous hidden device and cancellation by phase interference. Check whether two branches could perform the same universal one-sided test. Treat separately the continuum, shifts of a common origin, independent branch errors and a finite setting alphabet.
2. Compare direct propagation through a path analyzer with an independent Fourier calculation. Use exact polynomial quadrature where possible, $10^{-8}$ absolute tolerance when resolved. For high labels test a grid adversary and continuous random phases with a declared seed 430020, four sampling errors tolerance. Test the multiport guarantee by enumerating masks for small signed vectors and holding out a larger case. Preserve all failed variants.
3. Primary comparison keeps the two bases and the cubic preparation of [43S](twomix-check.md) with fresh uniform input per trial. Replace the 25-path readout by a single monitored output. Set one-sided size and miss .01 at total probability bias below one tenth of the predicted contrast. Compare resources, including coherence and phase precision.

## Queries

~~~text
1 site:arxiv.org volume sampling interpolation expected squared residual least squares determinant Andreief projection DPP continuous regression one extra point Christoffel
2 site:arxiv.org randomized volume sampling expectation square determinant matrix functions orthonormal projection DPP Ermakov Andreief identity
3 site:arxiv.org determinantal point process random interpolation expected L2 error kernel exact projection unbiased gram volume sampling
4 site:arxiv.org Fourier sparse testing linearity low degree torus characters property testing group Fourier linear functions rejection probability
5 site:arxiv.org character identity testing linearity homomorphisms compact group Fourier spectrum randomized property testing sinusoidal function
6 site:arxiv.org quantum interferometry programmable unambiguous subspace membership linear dependence detector antisymmetric determinant unambiguous comparison states
7 site:arxiv.org optical nulling interferometry noise leakage multiple beams kernel nuller beam combiner arbitrary coherent fields unwanted modes
8 site:arxiv.org random phase cycling coherent selection Fourier pathways NMR transition phase coherence randomized aliasing
9 site:arxiv.org annihilating filter Fourier finite rate innovation sampling polynomial roots frequencies Prony annihilator
10 volume sampling determinant expected prediction error interpolation one extra sample exact squared residual point processes orthogonal functions
11 site:arxiv.org random samples projection determinantal point processes closed form expected L2 error orthogonal interpolation nouy barthelme
12 site:arxiv.org approximation least squares volume sampling determinant identities exact expectation polynomial chaos interpolation projection dpp multiplier sample size
13 site:arxiv.org Littlewood Offord Erdos optimal small ball concentration middle binomial Rademacher sum unit coefficients Kleitman original
14 site:arxiv.org local test affine Boolean functions Fourier hypercube dictator testing BLR FKN first Fourier level random restrictions
15 site:arxiv.org finite rate of innovation annihilating filters Vetterli Blu Dragotti linear recurrence unit circle sparse exponentials
16 site:arxiv.org quantum computing polynomial transformation eigenstates polynomial filter linear combination of unitaries phase factors control references
17 site:arxiv.org generalized Mach Zehnder annihilating filters 3 path phase optical filter interferometer phase degree rejection dark port
18 site:arxiv.org random hashing projection sparse Fourier support filters rejection hashing buckets suppress aliasing random Fourier measurements
19 site:arxiv.org coherence pathway stochastic phase cycling signal selection random sampling leakage tomography NMR projection phase increments
20 site:arxiv.org "Littlewood-Offord" sharp probability sum Rademacher signs Erdős theorem 1945 central binomial coefficient
21 site:arxiv.org "linear combination of unitaries" Childs Wiebe lemma implementation probabilities LCU state preparation
~~~
