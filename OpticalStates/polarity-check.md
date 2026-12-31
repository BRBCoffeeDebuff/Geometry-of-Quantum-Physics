# 42L · A decision using blanks

[Findings](polarity.md) · [Proof](polarity-proof.md) · [Frozen comparison](polarity-protocol.md) · [Simulation](polarity.py) · [Plot](polarity_plot.py)

## Instrument and decision

Use two nonoverlapping gates of duration $2a$, centered $4a$ apart on one effective traveling free current. Read the normalized real semicircle quadrature in each window, with the source off. Each has ideal variance one. Model equal independent loss by mixing each reading at power efficiency .80 with an independent unit vacuum. Keep both signs for every trigger. Reversing one electronic input changes the sign of its correlation. No output count or pulse energy is measured here. A broadband chiral current and its filters would need separate verification in any analogue.

Primary comparison conditional on an independently bounded absolute bias of .002 in agreement probability under either convention, including uncertainty in the noise model. On **29,087** independent blanks choose matches for the relative wiring if agreements are fewer than half, reversed otherwise. Equivalently reject the matching hypothesis on a strict majority of agreements. The [worst directional error](polarity-bias.csv) is .009999 or smaller. Both signs are simple alternatives apart from that bias. No other comparison is used for rejection. A wrong decision on a blinded reversal challenges this calibration model at that level. It would need replication, including a check of independence. It cannot reject quantum theory.

To check systematic errors, measure receiver transfer magnitudes with separate local test drives, record impulse shapes, dead time and the common timing reference. Bound extraneous correlations with independently terminated inputs, swaps, blocked paths, lag scans and timing offsets. These controls cannot establish that all unwanted backgrounds disappear under operating conditions. For scale, to bound a single background agreement probability to .001 with two-sided error .001 by Hoeffding takes 3,800,452 independent control pairs. The other .001 would have to cover transfer to actual operation, filters, efficiencies, timebase and threshold drift. Such coverage is an assumption. For several bounds allocate the calibration error across them. If relying on an independent confidence statement, add its failure probability to the decision bound. The 1% figure above is conditional. These costs differ from the full signal calibration in [42K](twoprobes-check.md).

## Checks

* [Information and counts](polarity-data.csv). The theoretical floor divided by $I_D$ is evaluated numerically, without a certified integration enclosure. At $D=4$ it is about 479.09 copies before rounding up. This lower bound allows any quantum measurement of the two windows. For the two specified noisy amplitudes 7,049 copies suffice. With two bits per launch and no additional bias 17,389 suffice. The ratio approaches $\pi^2/4$. Treat counts in the billions as estimates given numerical tail evaluation and the impossibility of holding nuisance errors fixed at that precision.
* [Mode truncation](polarity-modes.csv). Use the projected covariances of 42J with 16 to 512 real test coordinates per interval. Compute the two separate Gaussian entropies minus the joint one via skew singular values, each conjugate pair counted once. Compare with Eqs. (5.74)–(5.75) by Gauss integration to 11 on three panels with 18 and 36 nodes each. The phase uses the branch from zero. Past 11 the principal-log tail is bounded by integrating $\pi^2 s/(2\sinh^2\pi s)$, below $10^{-27}$. Node refinement changes the answer by less than $10^{-15}$. The held-out 512-coordinate answers have relative discrepancies below .00003. At 80 the last difference has the wrong sign for a true restriction. Subtraction loses precision at $I_D\approx6.5\times10^{-9}$. Retain the discrepancy. The integral's rescaled values .26724 and .26681 approach $4/15$. No statistical errors apply to these grids.
* [Sampling](polarity-sampling.csv). Standard Gaussian inputs with the measured covariance, both polarities, three sizes and two statistics. Each row uses 8,192 experiments of the displayed size. Seed 4209. Largest absolute standardized discrepancy 1.56. The wrong convention inverts the success probability. The beta and F calculations and binomial and beta calculations agree within $10^{-6}$ through separation ten. The latter pairs use related special functions. The simulated samples are the independent check.
* [Array](polarity-chain.csv). At separation 32, the direct binary rule needs about 87 million pairs, compared with 29,371 independent preparations read at nine windows, 264,339 sign bits. These are predictions with perfect control of background bias. Dependence among edges within each preparation is allowed in the union bound. Only the separate-batch parity column assumes independent edges.

The entire observed family has an ordinary classical Gaussian process comparator with the same covariance on real test functions. The quantum bound concerns measurements beyond these commuting observations. The comparison supplies no distinctive fundamental effect.

## Replay

From the root run the following with the [study versions](README.md#replay). Run on a disposable copy to preserve the tracked results.

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/polarity.py
python3 -B OpticalStates/polarity_plot.py
~~~

Five tables and one figure reproduced byte for byte in a temporary directory.
