# Which inputs can fool the two detectors?

[Reader](onein.md) · [Proof](onein-proof.md) · [Plan and references](onein-protocol.md)

Use [onein.py](onein.py) and [onein_plot.py](onein_plot.py) as in [Replay](README.md#replay), Python 3.12.14. Three tables and one plot reproduced byte for byte. No random seed or time stepping.

* [Operator checks](onein-data.csv) build the maps to the unused output, loss and observed arms for each phase pattern. The calculation maximizes the claimed score in the full time tensor space and its symmetric part. Independently propagate the extremal amplitudes into each rectangular silent subspace. Norms and compressed effects agree to $10^{-8}$ or better for 1–4 incident photons in three times, efficiencies .20, .90, 1, plus a four-slot pair at .90. The larger time space is conservative. The analytic equality pair has a physical two-label realization.
* **Failed controls at .90**. The naive correction certifies .50 on a pure adverse pair. With the correct unrestricted coefficient, keeping the phases fixed can falsely certify .667 and losing the last bin .833. [Mixtures](onein-pairs.csv) compare the single-state and unrestricted examples with the common-phase long-pulse limiting $b=1/8$ from [48L](pairalarm.md). Do not interpret expected rates or grid points as independent data. No classical Poisson model of the type in the proof can reproduce the worked .90 example since .000759375 is below .0426.

## One predeclared decision

Use one stable source, iid launches and fresh independent phases within each pulse. Independently calibrate phase pattern, .90 efficiency, vacuum inputs, detector equality, loss across the band, complete time aperture, dark events, gate assignment and recovery. Require the combined residual bias to be at most .0005 on **each** probability relative to the ideal model. A device with efficiency varying unpredictably with the wave does not have this guarantee. Count every launch including both silent. No internal state assumption.

In [20,000 starts](onein-test.csv), reject $P_1\le .80$ if **at least 8,061 any clicks and at most 39 coincidences**. The Clopper–Pearson lower and upper limits at .005 each, expanded by the bias, give $q\ge.39361489$ and $r\le.00340664$ at these cuts, implying $P_1>.8001$. The overall risk is at most .01 by a union bound. The design alternative has .90 one, .01 minimizing pair, .09 vacuum. Worst marginal binomial miss probabilities sum to .00887 or less after bias. The trial count comes from scanning multiples of 100 for the stated design before any data. The other variants are mathematical controls. A miss leaves the lower bound unresolved. This cannot test the origin of a photon. No laboratory data.
