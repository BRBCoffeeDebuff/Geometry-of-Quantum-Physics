# Numerical controls and a three-preparation experiment

[Reader](extralight.md) · [Proof](extralight-proof.md) · [Literature and protocol](extralight-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B extralight.py
OPENBLAS_NUM_THREADS=1 python3 -B extralight_plot.py
~~~

[Program](extralight.py) · [Plot](extralight_plot.py) · [601 rows](extralight-data.csv)

## Independent calculations

* Set $a=1$. Sample covariance $e^{-k|x-y|}/(4k)$ directly at 8 to 256 subdivisions of depth three. Solve for the squared Mahalanobis shift and check against the sum of squared innovations. The harmonic shift gives ratio one at every resolution. Add a normalized sine with zero ends on one side of the sheet, extended by zero outside. Its amplitude is $\sqrt{2(h-1)/((\pi/3)^2+k^2)}$ for a unit edge action. Initial normalization used twice the required excess and gave 79 instead of 40 in the limit. Correcting the one-side amplitude and adding a limit check exposed and resolved the factor. At the finest grid $k=1.7$, the raw estimate is 39.99822. Three stages of even-power Richardson extrapolation agree within $10^{-8}$ with the continuous target. The shift cost and the stochastic field variance are distinct.
* Use Gauss–Hermite integration at 12, 32 and 80 nodes **per factor**, up to 24 modes. Directly average the inferred response over displaced unit normals at held-out input strengths. Compare the determinant with rotated anisotropic matrices and their mean eigenvalue bound. These rows use exact probability formulas up to quadrature or arithmetic error. Deterministic checks at final refinement use $10^{-8}$. Seed 55618.
* Independent samples use 12,000 and 250,000 launches, six standard errors for regression checks. The optimal opposite-sign classifier gives $0.057668\pm0.000466$ against 0.057707 at $u=0.25$. With the added imprint at ratio 40 the simulated **quiet** fraction is $0.810852\pm0.000783$ against 0.810543. A sufficiently noisy counter with $c=0.6,\eta=0.8$ needs only the harmonic shift. This tests the attainable side of the bound.

## One proposed rejection rule

Prepare the vacuum and two sign-reversed coherent pulses in one independently characterized mode. Choose blank versus illuminated and the illuminated sign privately, with equal sign probabilities. On every assigned gate record one binary result. Include misses, saturation, dark reports and recovered and unrecovered gates. Monitor any dependencies between gates. A fixed common detector effect and independent trials are required for the binomial calculation below. Use sufficient spacing and check afterpulsing and timing on held-out runs. Keep path, duration, mode and power unchanged across signs. No sign or blank tag may reach the apparatus except through the stipulated displacement.

Calibrate the signed wave, blank symmetric noise, losses, electronics and mode purity independently. Use the projection of the displacement in units of its measured noise to upper-bound $u$ by 0.26. Allow absolute rate systematics of 0.002 on each arm, including residual sign imbalance, with joint failure probability at most 0.004. These are design requirements. Verifying that all physical input reaches the reader only through this Gaussian displacement is itself a model assumption.

Stop at 20,000 independently assigned gates in each of the blank and combined pulse sets. Obtain a one-sided exact binomial upper limit on blank clicks and lower limit on pulse clicks, each with risk 0.003. Add the rate allowance to the former and subtract it from the latter. Reject the **classical harmonic sheet with a common response** only if the lower pulse limit exceeds $L(\delta_U,0.26)$. Total risk at most 1%. This test only uses the two signs and the blank. It makes no inference from fitting the entire curve.

For illustration, 200 and 3,789 clicks give $\delta_U=0.0140944$ rounded up and a lower pulse limit 0.17989 rounded down. The sheet permits 0.07590 at most with rounding. If the imprint is linear but unknown, the same limits imply a cost ratio along that one direction of at least 2.27 by inverting the finite bound. The ratio 40 requires the **full** noise-calibrated off law. All these rates are illustrative. No physical data were taken. A rejection would agree with conventional quantum optics and challenge a classical readout assumption.
