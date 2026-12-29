# 38I · Does separating two time windows give two independent reports?

29 December 2026 UTC · [Source a9c31cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9c31ccd81575cb87b043f54719352bbe15acb58) · [Raw gate](memory-proof.md) · [Record assumption](joint-proof.md)

## Scope and prior results

Use one right-moving current in the same positive-frequency vacuum as 38C, possibly coherently displaced. Test independent fresh meters applied at disjoint times to **one beam**. Distinguish the natural joint effect of two separate devices, any fixed joint device preserving the individual exponential probabilities of 38D, and the independence of physically separated repetitions assumed in 37O. Require products at each fixed wave, before randomizing a source. Investigate how much of the conclusion needs a Gaussian detector, including the possibility of exact independence at every multiple of one sufficiently long delay.

* [R. Arias, Casini, Huerta and Pontello, PRD 2018](https://doi.org/10.1103/PhysRevD.98.125008), [Eqs. 3.1, 3.3 and §5](https://arxiv.org/pdf/1809.00026#page=12) give the current commutator, the inverse-square vacuum two-point function and disjoint intervals. [M. Arias, Huerta, Rotaru and Tonni, preprint, §2 and ref. 8](https://arxiv.org/pdf/2601.04995#page=6) revisit the current for a different entanglement statistic. The real time field normalization here has twice the current variance before normalization. Gaussian conditioning, disjoint commutativity and vacuum correlations are established results. [Settembrini et al., Nature Communications 2022](https://doi.org/10.1038/s41467-022-31081-1), [Fig. 2, Eq. 3](https://arxiv.org/pdf/2111.02377#page=5), measure sampled correlations in another electromagnetic geometry. That measurement supplies no calibration for these two bits.
* [Heinosaari, Miyadera and Ziman, published 2016](https://doi.org/10.1088/1751-8113/49/12/123001), [Eqs. 2, 13, 18–20](https://arxiv.org/pdf/1511.07548#page=14) describe joint devices, marginalization and products for commuting effects. Compatibility does not require statistical independence on the input family. [Zhang et al., NJP 2012](https://doi.org/10.1088/1367-2630/14/11/115005), [Eqs. 2–9](https://arxiv.org/pdf/1207.3501#page=3) use coherent diagonals and effect positivity. Compare [38D's Gaussian norm calculation and sources](filters-protocol.md). [D'Ariano et al., PRA 2008](https://doi.org/10.1103/PhysRevA.77.032344), [Eqs. 92–100](https://arxiv.org/pdf/0712.0896#page=10), achieve Gaussian state decorrelation while adding noise. Here the exact calibration of two binary probabilities is fixed.
* Closest general argument found is the [conformal cluster theorem of Fredenhagen and Jörß, CMP 1996](https://doi.org/10.1007/BF02099249) as given in [Jörß, preprint §2.2, Eqs. 5–10, refs. Fre, FrJ](https://arxiv.org/pdf/hep-th/9609020#page=3). It bounds correlations from above using analytic continuation, locality and spectrum under conformal rotations. [Carpi, published 2003, §2 property vii](https://arxiv.org/pdf/math/0203027#page=3), [DOI](https://doi.org/10.1007/s00023-003-0140-x), records cyclicity and separation. Try translations and test exact zeros at large lags for a fixed bounded event against this framework. Treat the analytic tools as established. Limit the question to exact or quantitative implications for detector records.
* Searched through the date above, including follow-up work, older references, optical time bins, decorrelation, vacuum sampling, measurement theory and analytic clustering. Indexed texts and open versions only. No claim to priority for the implications or their combination.

## Comparison frozen before derivation or simulation

1. Use dimensionless time in units of a window half-width. Weight the raw field with $1-t^2$ inside $(-1,1)$ and zero outside. Use a translated copy centered at $d=2.1$. Normalize to unit vacuum variance. Each detector accepts a blank with probability $e^{-X_i^2/2}$ on its measured quadrature, with independent randomizers. Standard quantum and classical correlated Gaussian predictions are the same integral over two meter readings. The rival product prediction uses the very same one-window laws with independent fluctuations. Compare **both-blank rate at means $(1,-1)$ minus that at $(1,1)$**. The product prediction is zero. No fitting. Require a gap above .004 for a prospective midpoint test at overall risk .01 allowing .002 adverse bias in the contrast per hypothesis. One primary comparison. Keep all records, including vacuum backgrounds and missing data bounds. Trials of this test would require independent preparations or a separately proved error analysis.
2. Hold out $d=3,5,10$, zero means, inverted wiring and a signed weight $t(1-t^2)$. Check a tuned orthogonal pair, independent beam copies, a weaker sensitivity and deliberately replacing the raw field by white noise. Check whether flipping a calibration sign also changes the sign of the covariance. Keep the measured quantity separate from photon counts. Compare interval measurements with whole-mode counters.
3. Test arbitrary devices on all coherent inputs using tomography, an operator norm and positivity of all four outcomes. Distinguish maximal calibration from attenuated blank probabilities. Try an isolated zero and a sequence of shifts growing without bound. State the roles of locality, positive energy, resetting and stationarity separately. No identification of two ordinary time bins with 37O's independent copies without proof.
4. Independently integrate the covariance in time and frequency. Test the joint probabilities against deterministic quadrature, refine frequency cutoff separately from discretization, and check a proposed inverse response by reconvolution. Seek $10^{-8}$ absolute agreement for the primary resolved comparisons. Use no empirical fits. Reassess whether the harmonic boundary formulation buys a shorter explanation of independent records.

## Search ledger

~~~text
n9583  chiral current vacuum correlations two disjoint intervals real scalar two point function Arias Casini chiral derivative
n9584  quantum measurement coherent states independent statistics joint POVM gaussian marginal effects quadratures product probabilities tomography
n9585  homodyne detection vacuum correlations nonoverlapping temporal modes quantum optics time resolved vacuum fluctuations delays electrooptic sampling
n9586  product of Q symbols effect operator coherent states positivity joint gaussian inverse Weierstrass smoothing deconvolution
n9587  vacuum factorization cluster chiral conformal net correlation decay disjoint intervals product state split property translated operators
n9588  "joint measurements" "coherent states" product of marginal probabilities independent outcomes single copy factorization POVM
n9589  product of Husimi functions positivity quantum Gaussian measurements retrodiction coherent state detector tomography
n9590  time-separated temporal modes vacuum correlations electro-optic sampling chiral current disjoint
n9591  chiral conformal cluster theorem scaling exponents correlations translation vacuum disjoint intervals conformal dimension
n9592  quantum measurement postprocessing independence marginal effects product distribution commuting observables marginals statistical independence
n9593  site:arxiv.org conformal cluster theorem conformal net analytic expansion at infinity leading conformal dimension two point Fredenhagen Jorss
n9594  Gaussian Q function product deconvolution unsharp observables joint effect independent conditional coherent state quantum detector saturation
n9595  arxiv two intervals chiral current mutual information Arias Casini 2025 two intervals followup
n9596  arxiv nonlinear classical information cloning coherent states independent marginals decorrelation uncorrelated measurement outputs
n9597  site:arxiv.org vacuum correlations disjoint temporal intervals photodetection time bins chiral quantum optics orthogonal temporal modes white noise Markov approximations
n9598  "analytic at infinity" "cluster" conformal vacuum bounded operators local correlations vanishing sequence Reeh-Schlieder Schroer theorem chiral
n9599  chiral correlation functions analytic continuation bounded local operators conformal cluster analytic Fredenhagen Jorss zeros infinity vacuum product independence time translates discrete
n9600  "cluster" correlation analytic function cut complex plane translation locality conformal cluster theorem poles infinity vacuum bounded operators Jörß Fredenhagen
n9601  discrete translates temporal correlations finite-range dependence locality stationary quantum field vacuum time independent samples positive energy no-go
n9602  vacuum autocorrelation commutator compact support retarded Green function Hilbert transform zero temperature positive spectrum long time decay moment fluctuation dissipation theorem
n9603  Jörß Fredenhagen conformal Haag Kastler nets 1996 theorem DOI Reeh Schlieder chiral current vacuum cyclic local net separating proposition
n9604  "From conformal Haag-Kastler nets to Wightman functions" DOI
n9605  site:arxiv.org chiral local nets Reeh Schlieder property cyclic separating interval vacuum theorem conformal net
~~~
