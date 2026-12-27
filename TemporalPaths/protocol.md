# Frozen comparison for Notes 18–19

27 December 2026 · [Prior work](search.md) · [Original test design](../RESEARCH_PLAN.md#predeclare-the-first-comparison)

This is a mathematical prediction and simulation protocol. There are no lab data. Commit before numerical runs. The benchmarks are held out from parameter setting, with the expected analytical answers visible to the implementer. No empirical blinding is claimed.

## Shortest histories

Fix source, detector worldline, apparatus and a rest frame. Compare three costs in seconds.

1. The ordinary optical time along each route is $\tau=\int n\,d\ell/c$. Retain a single fastest route. Test against reflection, refraction and a dimensionless point lens with source offset 1.
2. In vacuum allow a second time $\sigma$, null increments $dt^2+d\sigma^2=d\ell^2/c^2$, fixed equal endpoint $\sigma$, increasing lab time. Minimize projected elapsed lab time. Test for attainment, causality and stable scalar waves.
3. On the optical network add a circle coordinate $\chi$, a prescribed phase transport $A$, and the nonnegative cost $\tau+b\int_0^\tau(\dot\chi-A)^2du$ with $b>0$ in seconds squared. Test fixed and free endpoint phase. Each arm contributes a single best proposal, with its phase if desired. Ties resolved by a total order fixed before comparing the two proposals. The detector sees the winner alone and any prearranged random seed. No setting from the losing arm reaches it.

Cost 3 represents a clock hand in the apparatus. It is a trial model with a new scale, independent of the second time in cost 2. Consider also the detector-only minimum after ordinary propagation. No identification of a dimensionless score with seconds.

## Switching and timing

Choose independently uniform bits $x,y$ setting phases $0,\pi$ in the two arms. The equal-delay ideal coherent calculation predicts plus for matching bits and minus otherwise. A fixed choice of one input can be correct half the time. Test the stronger hypothesis that a switching minimum, including arbitrary correlated local responses independent of the choice of settings, can exceed three quarters. Include losses as marks. Distinguish the least hidden cost from the first observed event.

Predeclare the candidate criterion. Add the full laws for 00 and 11, and separately for 01 and 10. Take the pointwise minimum of these sums using a common dominating measure. For arbitrary priorities require mass at least one. For first arrival require its cumulative mass at each cutoff to reach the largest of the four cell probabilities of arrival by that cutoff. Count misses at infinity. A single disagreement with exact enumeration or a verified mixture is a failure. A solver failure requires investigation.

* Enumerate four local proposals and all 24 tie orders. Compare direct realizability with the criterion for every deterministic table in alphabets of 2, 3 and 5 records (one bin, one bin plus miss, two bins plus miss).
* Test mixtures independently by linear feasibility over the resulting deterministic tables. Include every distribution with denominator 2 in the three-record case. For five records include seeded arbitrary laws, realizable mixtures and boundary cases on either side of contrast 1/2. Use seed 190018. Require successful fits to have maximum absolute residual below $10^{-8}$. Control examples include an early suppressed response, an early perfect fringe with late random outputs and a phase reversal between bins.
* Do not claim a bound on postselected visibility under unknown losses. Compare scores on all launches. No statistical p-values for enumerations or grids.

## Pulse propagation

Use the units of the input intensity standard deviation $\sigma=1$, a lossless pair of balanced splitters, matched polarization and no dispersion. For the Gaussian $g(t)=(2\pi)^{-1/4}\exp(-t^2/4)$ use phase and delay zero as the reference. Freeze all coefficients. Hold out the pulse proportional to $g(t)+(0.4+0.7i)g(t-3)$, phases $\pi/3,\pi/2,\pi$ and delays $\sqrt{8\log 2}$ and 14. No fits. Use the amplitude convention $[f(t)\pm e^{i\varphi} f(t-\Delta)]/2$. Single photon probabilities and normalized classical energies agree. Their individual records differ.

Compare exact Gaussian products, direct propagation in time and a frequency-domain delay with inverse transform. Compare each port in the two half-lines about zero as well as the totals. Refine window and grid separately. Require maximum absolute error in probabilities and normalization below $10^{-8}$ on the final grid. Keep coarse failures. Include a common delay, a blocked arm (loss 1/2), orthogonal polarizations and a sign flip on the late half of one arm. Switch off phase sensitivity and require at least 0.9 error on the equal-delay phase reversal. Include the losing arm's phase at nonzero delay.

The original two-rate phase contrast remains the primary simple comparison. The four-setting test extends the model class. Treat it as a separate planned experiment, or allocate a joint error budget. Do not infer a physical extra time or a new quantum prediction from a numerical pass.
