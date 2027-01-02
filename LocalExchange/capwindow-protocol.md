# 79R · Do mixed pulses pass the four readings, and can small angular neighborhoods close the gap?

1 January 2027 UTC · [Source 7aa360e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7aa360e78f47c5372e148543ef18751ec5191962) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Keep the arbitrary correlated nondecreasing meter of [79Q](polepair.md). Allow each normalized coherence matrix to have two nonzero eigenvalues. The same complex random mixer acts on every unresolved mode. Keep the spare input empty. Ask for a quantitative upper bound on mean axial deficit from the two randomized measurements and two small angular neighborhoods. Check whether the order of the error can be improved when the entire ordinary angular curve is given.

* [Dunkl et al., Remarks 4.4 and 4.5 and Fig. 2](https://arxiv.org/pdf/1010.4189#page=9), [Linear Algebra Appl.](https://doi.org/10.1016/j.laa.2010.12.003), describe the spline distribution of a Hermitian quadratic form in a random complex direction and point to earlier work of Ng. [78A](threeports.md) and [78D](dimonce.md) use its three-dimensional version for a different counting test. [Yaitskova](https://doi.org/10.1364/OL.34.001720), [Optics Letters 2009](https://arxiv.org/abs/0906.1060), concerns detection thresholds for partially polarized light in imaging, not arbitrary cutoffs correlated with the source.
* [Navascués et al., Theorem 2](https://arxiv.org/pdf/2306.00730#page=3), [PRL 2023](https://doi.org/10.1103/PhysRevLett.131.250802), study approximate overlap preservation in quantum self-testing. Our hypothesis is a classical decision on one intensity after a known random rotation. [79E](hiddenplans.md) already uses hinge bounds on the area of binary response sets. [79P](spareinput.md) supplied the change in projection weights. The proposed step combines threshold geometry with two small regions, even for discontinuous cuts at the edge of a mixed pulse's range.
* Searched polarimetry, Hermitian numerical shadows, random-matrix distributions, detector visibility and robust prepare-and-measure inference. Only the indicated texts and references were checked. Failure to locate the precise bound gives no priority claim.

## Before calculation

First try to defeat the old pole test including $B,H,L,C$, without using illegal feedback from the mixer. Then replace the point settings by uniform north and south caps with area fractions $a$ and $a^2$. Write $E_N,E_S$ for their conditional error probabilities, no at north and yes at south. For $0<a\le1/2$ attempt to prove or break
$$
 1-A \le R=(K-L)/(3a^2)+2(E_N+E_S)
$$
with $K,L$ as in 79Q and $A$ now the mean axial component including partial polarization. Challenge the small-error exponent on families reproducing the entire ordinary angular curve.

Compare a nominal ideal photon or linear intensity with independently calibrated affine contrast at least .99. Fix $a=.15$. Against the model with $A\le2/3$ reject for $\widehat R<.26$, using 15 million independent trials per random mixer and 200,000 per cap, absolute combined bias at most .009. Verify size and miss below .01 or declare failure. No estimates from the simulations are inputs to these choices.

Test against direct simulated mixtures with varying polarization, unpolarized and endpoint cuts, a matched ordinary angular family and a broken monotonicity control. Compare a direct numerical integral of the diversion probability to the proposed formula through at least three refinements or an adaptive check within $10^{-8}$. Include a search across at least 100,000 adversarial continuous parameters and record the cost of any surviving loophole. Seed 79018, at least 450,000 launches per simulation case per configuration, raw rates within .005 of their analytic checks and slopes within .017. These simulation sizes test the equations only.

## Search log

~~~text
site:arxiv.org qubit partially polarized classical light detection random projection coherence matrix thresholds Haar numerical shadow rank two eigenvalues distribution
site:arxiv.org self-testing degree of polarization purity detector classical randomized measurements rank two numerical shadow density matrix ancilla Haar average
site:arxiv.org "numerical shadow" density spline Hermitian complex Haar measure random state rank 2 matrix distribution B splines tetrahedron
site:arxiv.org robust self-testing qubit states measurements classical randomness polarization optical detector impurity matching angular visibility prepare measure self consistent calibration
site:arxiv.org rearrangement hinge convex order threshold mixtures uniform marginal majorization martingale hidden variables Malus law cap average overlap
site:arxiv.org polarized light degree of polarization statistical fluctuations random intensity measurement threshold distribution partially polarized photon detection
site:arxiv.org state estimation calibration optical Haar unitary intensity hidden thresholds monotone angular distribution classical pure states detection tomography polarization
site:arxiv.org detector randomized thresholds angular visibility sphere cap inequalities source polarization preparation measurement noise correlation self test 2026
~~~
