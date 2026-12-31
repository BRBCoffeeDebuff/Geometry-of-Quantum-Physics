# 43J · Curvature from measured overlaps

[Design](pulsecurve-protocol.md) · [Proof](pulsecurve-proof.md) · [Code](pulsecurve.py) · [Figure](pulsecurve_plot.py) · [Replay](README.md#replay)

## Three routes

1. [Shape integrals](pulsecurve-shapes.csv) on 600 angular points use the derivative limit of the second-power diagonal and zero for the fourth. Compare $2\pi D_4/A^2$ with three times the purity from the singular values of the positive-frequency crossing matrix. The finite Fourier profiles fit inside that matrix exactly. The largest allowed discrepancy was $10^{-10}$.
2. Prepare a Slater sea with components $(r\cos\phi,r\sin\phi)$ in blank standard deviations. Apply the inverse preparation for $(r,0)$ and measure the reference probability. The simulation multiplies the actual spin matrices, transforms to occupied and empty levels, and evaluates the probability of leaving the blank by log1p and expm1 on the singular values. No curvature enters the evolution.
3. Divide that loss by the squared change in angle. Use the Richardson combination at angular steps .001 and .0005, then the corresponding extrapolation at radii .01 and .005 for the curvature. These spin examples have even expansions by reflection and rotation symmetry. [Twelve comparisons](pulsecurve-data.csv) with 160 Fourier points and depth 14 agree within $2.0\times10^{-9}$, target $10^{-5}$. The held-out shape has curvature 2.45717443 at full spin strength. The same profile on A and B has half this value.

The [resolution table](pulsecurve-resolution.csv) varies each numerical control separately. Omitting levels can change even the leading metric. At depth one the held-out estimate exceeds 66,000 after subtracting the **full** leading term. This failed calibration survives smaller radial steps. The cutoff must resolve the state changes before extrapolation. All calculations are deterministic. The tables are not samples from an experiment.

## A finite test

Use the single-spin ring in [43C](twodrives-check.md), with two perpendicular internal axes, identical physical profile for preparation and inverse, radius one and a right angle between axes. Calibrate pulse strength by blank variance on a separate run. Count return to the complete reference pattern, including holes, after applying one preparation and undoing the other. The energy to prepare and reverse the state comes from external controls. The first and second harmonic predict reference probabilities .310514 and .217461. Independent Gaussian directions give $e^{-2}=.135335$ in both cases. These are specified quantum couplings. Classical controls and readout noise require their own model for a reference-pattern probability.

For one preselected blind identification of the harmonic under the spin model, classify first above .26398757 and second otherwise. Hard bias at most .00930534 in either probability and 1,663 independent preparations suffice by Hoeffding for one-sided size and miss below .01. Use the unrounded values in the [design table](pulsecurve-sampling.csv). Include inverse mismatch, drift of gain, unintended harmonics, lost patterns and failures of the blank readout in that budget. This is a finite test of calibrated alternatives, with no inference that 1,663 shots suffice to estimate a curvature limit.

The [radius scan](pulsecurve-finite.csv) includes the additional A and B models. At radius one with a cosine their blank probabilities are .217461 and .214630 despite their identical curvature. The equality between A with one cycle and a single spin pair with two cycles was observed after the comparison was set. A follow-up must treat it as exploratory.
