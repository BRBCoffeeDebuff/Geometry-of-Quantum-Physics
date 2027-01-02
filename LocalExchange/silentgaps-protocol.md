# 90I · Can interval counting rescue imperfect phase dials?

2 January 2027 UTC · [Source 69e81583](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/69e815832db09ff13d818812717ef635e72bfac8) · [Plan](../RESEARCH_PLAN.md)

## Smallest useful change

Is the poor sensitivity in [90H](twodials.md) intrinsic to phase errors? Replace the two-neighbour proof by a count of entire gaps between silent phases. A convex region containing zero and two points on a circle contains the triangle between them. Compare the number of phase targets outside this inscribed polygon to the number of mixed clicks. Retain arbitrary wave histories and detector memory under the local, setting-blind, real convex assumption in 90H.

* [Weiß, Some connections between discrepancy, finite gap properties and pair correlations, definition p. 2 and Theorem 1.4](https://arxiv.org/pdf/2112.11752#page=4), [published article](https://doi.org/10.1007/s00605-022-01742-w), studies estimates of discrepancy given gap conditions. Here the grid is finite with adversarially perturbed angles. The subset of points where a particular detector stays silent is arbitrary. Only elementary circle geometry and discrete counting will be needed.
* [Chrzanowski et al., manuscript §2](https://arxiv.org/pdf/2107.12118#page=6) and [Zhang et al., Fig. 1](https://arxiv.org/pdf/1207.3501#page=6) cover phase randomization and phase-sensitive detectors as in [90H](twodials-protocol.md). Followed related work on finite phase sampling, angular grids and convex hull interpolation. The optical criterion here concerns the unconditional probability of a double at independently chosen output phases. This is separate from tomography of a photon number distribution or numerical integration of a smooth response function. Screen limited to accessible texts, references and indexed summaries. No priority claim.

## Fixed comparison

At transmission 0.33 keep the same mixer and output error limits 0.02 and 0.01 radians. Try 12, 24, 36, 48, 60 and a held-back 72 phases per output. Use a half-step offset between direct and mixed grids, where the latter accounts for the known 30 degree shift of the inversion coefficients. Use the same bound on the ratio for every subset of silent phases. Try the all-silent, never-silent and just one silent orientation limits. Attempt to break an unpenalized count using a convex polygon. Independently enumerate all subsets for 12 phases and test random and sign-extreme perturbations on larger grids, including a geometry for which the error premise fails. Use direct propagation for arbitrary phase-sensitive counter examples. Seed 90009, tolerance $10^{-9}$, no smoothness assumption.

The only proposed experimental variant replaces the ideal 90H phase setting by the held-back 72-phase pattern. Apply its proven direct-double weight, with [90H](twodials.md) negative score, bias budget, 4,000 trials, evidence threshold 200, matched source and overlap and photon-number stresses. Use fixed-end power with exact binomial conditioning and 20,000 simulations at the proposed setting. Target 90% matched power. The other grids are diagnostic. Use at most one 90H or 90I plan alongside 90G for a total 0.01 error allocation. No trial data will be used to choose a variant.

## Search log

~~~text
convex hull missing vertices of regular polygon inner circle inscribed radius longest gap missed sampling arbitrary grid discrepancy largest gap covering angular gaps circle bound
"covering radius" convex hull points unit circle support function angles largest gap polar polygon inner disk discretization angular chord geometric approximation convex bodies
circular discrepancy circle gaps perturbed angular grid interval upper count low discrepancy points equispaced circle bounded jitter dispersion
quantum optics phase randomization discrete number phases randomized quadrature homodyne detection tomography phase insensitive operator continuous finite phases phase averaging discretization errors phase scanning
site:arxiv.org phase randomised homodyne detection quadrature tomography finite phase discretization systematic errors phase noise tomography optical phase sampling density operator finite discrete phases
finite phase randomization errors experimental homodyne phases arbitrary discontinuous thresholds detector phase random sampling detector sensitivity phase reference interference pulses errors
"star discrepancy" "gaps" circle points covering radius circle intervals discrepancy bounded jitter perturbed grids uniform sampling angular discrepancy pdf theorem
"erasure" "convex hull" vertices circle gaps threshold detectors discrete orientations angular sampling bound regular polygon inner disk convex closure circle holes
"discrete phases" "homodyne" phase randomised finite tomography detector phase averaging quadrature number statistics phase-randomized samples 2026
site:arxiv.org "Some connections between discrepancy" gaps discrepancy pair correlations theorem distribution one dimensional definition
site:arxiv.org quantum homodyne tomography "number of phases" informational completeness quadrature phase settings finite number measurement phases Sych
site:arxiv.org phase averaged photon statistics balanced homodyne measurement photon number dependence randomized phase reconstruction homodyne counting number of phases nonclassical squeezed states
~~~
