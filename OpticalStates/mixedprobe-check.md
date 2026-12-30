# 43D · Testing the weak limit

[Protocol](mixedprobe-protocol.md) · [Theorem](mixedprobe-proof.md) · [Solver](mixedprobe.py) · [Plot](mixedprobe_plot.py) · [Replay](README.md#replay)

## Numerical check

Use [43C's regulator and drive](twodrives-check.md) with both rotations multiplied by a common dimensionless $s$. Extract the singular values $\sigma_j$ of the occupied-to-empty block of the product of four applied matrices. Evaluate the excitation probability with log1p and expm1 as $1-\prod(1-\sigma_j^2)$. Compare to direct determinant subtraction. Independently integrate the product profile's positive harmonics on a separate 513-point grid up to harmonic 63. For two unit axes $a,b$ the conventional spin algebra predicts the coefficient $\frac12|a\times b|^2\sum_{n>0}n|(fg)_n|^2$. No such term enters the applied matrices.

* [Five profiles](mixedprobe-data.csv) give limits .125, .0625, .125, 0 and .3179 in the order of the table. At $s=2^{-10}$ all deviations are below $4.8\times10^{-8}$, target $10^{-5}$. The reciprocal profiles yield a constant product with zero harmonic cost on this ring. At nonzero strength there can still be excitation.
* [Resolution](mixedprobe-convergence.csv) at $s=.25$ shows a held-out ratio of .17454 at depth 4 and .31463 at depth 24. The remaining .00327 discrepancy from the limit survives Fourier and depth refinement. It comes from the finite angle. Grid points are deterministic and no seed is used.
* [Failures and controls](mixedprobe-controls.csv) include a full turn, a parallel drive, rotated and oblique axes. At $s=10^{-5}$ direct subtraction reports zero while the stable expression retains the .125 ratio. No claim about arbitrary precision follows.

## A small signal with an expensive readout

Use the [same two-ladder apparatus](twodrives-check.md) with the first drive $.25\cos t$ radians and a uniform .25 radian second drive. Record any departure from the filled reference, keeping every trigger. Both independent additive waves and uncoupled quantum currents give zero ideal departures. The specified spin currents give .0004819102 by determinant, compared with .00048828125 from the asymptotic formula. Use the finite prediction for the decision.

Assume independent trials and an independently established absolute error of at most .00005 per probability. At 30,346 preparations, reject independence for six or more departures. Exact binomial size is at most .00471 and the miss probability for this spin alternative is below .01. [Other bias allowances](mixedprobe-sampling.csv) are sensitivity calculations. No other setting determines rejection. Inverse runs, blank runs and injected particle-hole patterns must bound dark records, preparation failure, phase mismatch and missed events. A zero-error blank calibration alone would take about 92,102 trials at 99% one-sided confidence for a .00005 upper bound, leaving no budget for other errors. If those limits are statistical, include calibration failure in the error allocation.

This is a costly way to distinguish the two specified examples. Use [the stronger finite rotation](twodrives.md) for that task. The weak coefficient has the different advantage of a general interpretation under the line hypotheses. A useful next step would avoid the four-drive sequence altogether.
