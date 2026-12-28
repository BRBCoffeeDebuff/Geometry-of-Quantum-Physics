# 31S · What a single flash and two short pairs can certify

28 December 2026 UTC · [Source 7140a54](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7140a54c48a512b32286e3494412fadd628e683d) · [Impulse versus band powers](colors.md)

## Prior results and remaining comparison

Work in the established slot model. For one input mode and fixed accepted outputs, measure the total transmitted fraction for a unit flash and coherent neighboring pairs. Infer the sharp supremum of first-slot transmission consistent with causality, linearity and passivity. Ask whether incomplete timing records give a usable one-sided certificate.

* [Pavon and Ferrante, SIAM Review](https://doi.org/10.1137/120862843), [§5, Theorem 5.2 applied to Burg's spectral problem](https://arxiv.org/pdf/1112.5529), the maximum log spectrum with specified initial covariances is the reciprocal of a positive trigonometric polynomial. This prediction problem is prior. It does not automatically enforce an upper optical transmission of one. [Errors from measured covariance lags](https://arxiv.org/pdf/2303.11084), abstract, discusses noisy covariance estimators. We need a bound without choosing a particular estimator for unseen lags.
* [Borwein and Lewis, SIAM J. Control Optim.](https://people.orie.cornell.edu/aslewis/publications/91-duality.pdf), §2, Theorems 2.4–2.5, duality of integral objectives subject to linear constraints. Maximizing pointwise subject to an interval constraint is conventional convex optimization. [Lieb and Loss, Analysis](https://bookstore.ams.org/gsm-14-r/), Theorem 1.14, the bathtub principle provides the extremal first harmonic under a density cap. The elementary special case is proved below.
* [Classical logarithmic gain, Eqs. (3)–(5)](https://arxiv.org/pdf/1610.06310), [local Darlington synthesis](https://ilt.kharkov.ua/bvi/structure/depart_e/d25/golinskii/dwnload/On%20a%20Local%20Darlington%20Synthesis%20Problem.pdf), p. 3 on the logarithm of a nonzero bounded analytic function. Check the complementary output as well as transmission. [31Q](early-proof.md) supplies the finite polynomial loss completion. [31R](colors-proof.md) already bounds first transmission by the geometric mean and uses positive polynomial approximations for fixed band averages.
* Searches also covered truncated moment problems, pointwise spectral masks, optical pair spectroscopy, finite-time readout and censored estimates. Several older sources were accessible through author copies, indexing or partial text. No priority assertion for entropy maximization, pointwise saturation, spectral factors or two-pulse interferometry. The task here is to combine them for prompt arrival including physical realization and finite observation.

## Comparison before calculation

* Set $m$ to the total transmitted fraction for a unit impulse and $u$ to the magnitude of the first Fourier coefficient of the accepted power. Measure the complex correlation with phase-varied neighboring pairs before the registered experiment or use a fixed externally chosen real axis. Rotate coordinates to the positive real case for calculation. Compare the ordinary one-lag prediction optimum, the exact passive interval constraint and the first tap of explicit passive filters. Test $m=.5$ at $u=0,.10,.20,.30$, and hold out $(.35,.26),(.70,.19)$. Include infeasible .33 at .5, zero or complete throughput, the boundary of the feasible set, and unknown phase.
* Check the optimizer by two distinct methods, including numerical quadrature, independent finite convex optimization on a grid and physical finite-order factors. Check both output and loss. Require $10^{-9}$ analytic identities, $10^{-6}$ refined quadrature and convergence of the finite filters with approximation bias stated separately. Keep the failed unconstrained design and the effects of clipping without restoring moments.
* One prospective test for the fixed-axis .5,.30 case with ideal full pair transmissions .8 and .2. Use one common finite gate to count successes on the in-phase pair and complementary exits on the opposite-phase pair, plus prompt successes on single flashes. Allow .001 of the population to remain uncounted from each intended pair record in the design example. Derive a safe bound even if the missing rate is larger. Keep all launches. Preselect the supporting linear bound on log prompt at the designated moment point before sampling. If signs preclude those one-sided data, withdraw the design. Use .0002 systematic and .0008 statistical allowance per probability with 8 million independent launches per cell. Reject only if lowering the measured prompt fraction by .001 still violates the upper bound computed with the two observed favorable pair rates each lowered by .001. Check size below .01 and miss below .05 against an inconsistent .31 first-slot example. Test seeds 3119001–2 at .8 and 8 million launches per cell with 99% simultaneous binomial ranges. This is a consistency check of the postulates and calibration. The nonphysical comparison can be simulated by a change of apparatus.

## Search ledger

~~~text
n6385  maximum entropy spectral estimation covariance extension spectrum bounded above inequality cap Burg log reciprocal trigonometric polynomial spectrum upper constraint
n6386  maximum entropy covariance extension problem constrained bounded spectral density 0 1 inequality power spectrum cap log Burg entropy L infinity bound moment problem
n6387  trigonometric moment problem bounded density upper bound 1 maximum entropy log rational covariance extension Markov Krein L infinity spectrum
n6388  measured correlation lag one prediction variance maximum under passive gain cap bounded spectrum geometry zero delay transfer Schwarz causal spectral factor
n6389  finite time measurement arrival probability upper bounds spectral factorization covariance conic dual linear predictor passive source control early time finite window detection optical
n6390  Szego moment first two coefficients energy prediction Kolmogorov log maximum no greater than one constrained AR(1) entropy water filling capacity
n6391  phase dependent two coherent pulses total photon transmission measured spectral Fourier cosine sine pulses lag overlap average interferometric spectroscopy waveguide spectral filter
n6392  maximum entropy spectrum "upper bound" spectral density inequality constraint log reciprocal truncated Burg method bounded moment spectral reconstruction
n6393  covariance extension "capacity constraint" bounded above log spectrum maximum entropy moment problems scalar function likelihood constrained integral inequality
n6394  capped spectrum maximum entropy spectrum trigonometric moment power spectral density bounded above finite number autocorrelation moments Szego Lewin
n6395  maximum entropy signal processing solution spectrum bounds inequality "maximum entropy spectrum" bounded pointwise autocorrelation pdf log burg Kullback water filling spectral mask
n6396  circle trigonometric moment problem density bounded above 1 phase lag moments Markov L problem cosine sin sharp bathtub principle Fourier first coefficient
n6397  prediction error variance geometric mean upper bound given first moment spectral density lag one bounded spectrum stationary passive impulse response Szego spectral theorem
n6398  bounded power spectrum maximum entropy moment problem hard constraints density Burg dual Borwein Lewis integral constraints upper lower function
n6399  maximum entropy under bounded density interval moment constraints convex conjugate log integrand pointwise bounds spectral density linear functional dual integral Borwein Lewis best entropy
n6400  maximum entropy method of moments upper and lower bounds on density finite temperature Fermi entropy Hausdorff problem densities bounded 0 1 log constraint
n6401  bounded trigonometric moment problem upper and lower boundary bounded function Fourier coefficients Krein Nudelman trigonometric moment arXiv
n6402  extremal entropy integral passband filter maximum logarithmic integral power spectral density linear moments masking constraint upper bound trigonometric convolution
n6403  bounded density trigonometric moments entropy phase optical coherence first visibility interferometry maximum spectral density passive spectral response passive absorption bounds
n6404  "On the Geometry of Maximum Entropy Problems" Burg spectral entropy Georgiou published DOI Theorem 5
n6405  "bounded" "spectral estimation" Burg entropy power spectra cap spectral density autocorrelation active constraints maximum entropy method pdf
n6406  bathtub principle rearrangement first harmonic Fourier coefficient bounded density magnitude Lieb Loss theorem 1.14 pdf
n6407  passivity complementary outer factor Darlington synthesis logarithmic condition defect function non extreme Schur functions analytic passivity log 1 minus |b|
n6408  finite time input pulses two-pulse autocorrelation total output energy spectroscopy transfer function frequency response autocorrelation power spectrum pair Fourier cosine measured no spectral phase
n6409  maximum entropy spectral estimation covariance lags finite sampling censored data lower upper bounds complementary outcomes robust moment constraints correlation lags dual support functions
n6410  robust worst case prediction covariance interval uncertainty upper lower bounds lag one spectral density maximum entropy rational solution dual FIR filter bounded
n6411  passive causal filtering first tap upper bound in terms of measured missing counts censored unknown late events visibility autocorrelation paired pulses Schur log Jensen spectral density maximum entropy
n6412  logarithmic loss upper power mask optimal prediction variance spectral density upper bound two moments censored passive energy optical interferometry
~~~
