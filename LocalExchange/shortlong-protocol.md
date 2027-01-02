# 84I · Can a linear number of wrapped phase comparisons certify the sampled waveform?

2 January 2027 UTC · [Source e9dd5da4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e9dd5da4977807bc56c2db198bdf9840a3a26655) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior results

Take $N+1$ equally spaced tones from 1 to 3, $N$ even. Apply the [84H](bendtest.md) tests to all possible endpoint-midpoint comparisons on this grid. Add each nearest-neighbor midpoint comparison. Seek a frequency-count independent bound in radians on the sampled phases, up to sign on each line and one time shift, without assuming a smooth interpolation.

* Bhandari, Krahmer and Raskar, [IEEE Transactions on Signal Processing](https://doi.org/10.1109/TSP.2020.3041955), [Proposition 2, Eq. (16)](https://arxiv.org/pdf/1905.03901#page=15). Differences commute with modular reduction after taking the final residue. The recovery scheme there assumes bandlimited sampling. Here compare the small second differences of two sequences, a lifted endpoint test and its principal values.
* Bendory et al., [IEEE Transactions on Signal Processing](https://doi.org/10.1109/TSP.2017.2775591), [Proposition II.2 and Proposition IV.1](https://arxiv.org/pdf/1705.00641#page=4). Stable bispectrum inversion with nonvanishing spectrum and signal-dependent constants, also frequency marching with given initial phases. We use a subset of second differences, uniform defects, unknown delay and unknown gate phase. [Gowers and Hatami](https://arxiv.org/abs/1510.04085) address approximate representations on groups. Full group composition would require other measurements.
* [84H sources](bendtest-protocol.md) cover real Jensen stability, shearing and absolute phase. Searches include modulo reconstruction, multiscale unwrapping, discrete convexity and subsequent bispectrum inversion. Access to selected manuscripts and abstracts. The ingredients are prior. No novelty inference.

## Checks fixed in advance

Require angular residuals at most 0.02 on both families and the folded phase, 0.01 on log reversal magnitudes. Try a sufficient common angle threshold below $\pi/5$. Use $N=8,32,64,128,512$, large arbitrary delays and independent sign flips. Compare a direct transfer build with an independent numerical lift and theoretical bounds at $10^{-8}$ precision. Remove each family. Try an isolated doubled-phase sign change, a slowly bending phase and an oscillation between the lines. Check the per-line sign ambiguity on complete signed matrices. Include a repeated measurement precision calculation with family error at most .05, plus a separate systematic budget, before inferring any bound on the actual response.

## Search log

~~~text
Ulam stability approximate character circle compact group elementary averaging proof additive bounded cocycle approximate homomorphism finite groups
site:arxiv.org approximate homomorphism circle finite groups stability Kazhdan Grove Karcher averaging dimension one cocycle
site:arxiv.org near homomorphisms Z_n finite cyclic group U(1) uniform stability bispectrum finite phase recovery shift
site:arxiv.org phase retrieval stable inversion bispectrum finite cyclic group Fourier finite triple product Bendory stability theorem
"approximate characters" additive circle group interval homomorphism Freiman integer interval stability periodic domain phases Hyers
site:arxiv.org phase synchronization multi shear shearing interferometry phase wrapping second difference error linear spectral phase aliasing grid
phase unwrapping second difference small multiple step modulo samples Itoh finite differences unwrapping phase curvature
site:arxiv.org modulo sampling higher order finite differences unlimited sampling Bhandari Krahmer phase unwrapping
site:arxiv.org bispectrum inversion selective O(N) measurement circular error robustness frequency marching stable recovery linear many measurements
site:arxiv.org multiscale circular second difference phase unwrapping modulo spectral shearing curvature wavelet wrapped multiresolution
site:arxiv.org Jensen stability discrete interval integers local midpoint equation bounded interval discrete approximate midpoint convexity
"phase unwrapping" "second differences" ambiguity linear phase discrete phase differences bound Itoh higher order polynomial spectral
~~~
