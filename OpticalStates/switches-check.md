# Verifying the continuous local representation

[Reader](switches.md) · [Initial protocol](switches-protocol.md) · [Noisy test](switches-design.md) · [Proof](switches-proof.md)

Python 3.12.14, seed 4906. Run [switches.py](switches.py) and [switches_plot.py](switches_plot.py) per [Replay](README.md#replay). Six tables and one figure reproduced byte for byte.

## Independent checks

* A linear program proposes the support of a probability law. Rational elimination determines its weights. The separate function `certify()` reads the [saved rows](switches-rules.csv), expands every permutation and checks all 343 ordered signed coefficients using fractions. The identity for the three-body term is checked in Cartesian coordinates. Exact equality for the full angle range follows by interpolation.
* [Direct propagation](switches-data.csv) forms the channel state plus .02 of the maximally mixed state, weighting the channel by .98. It compares the complex local effects with integrals of the sign rule, splitting each arc at the sign changes. All sign strings, the dark configuration, its neighborhood, common settings and thirty held-out triples were checked. Maximum ideal error below $3.4\times10^{-16}$ and all 27 loss records per triple within $10^{-8}$ at .90 efficiency. The local construction is nonsignaling by summing each private response to one. Ordinary local erasure preserves this. No remote timing mechanism was added.
* [Local curve](switches-response.csv) demonstrates why matching the ensemble first harmonic does not establish a sinusoidal hidden response. The [finite family](switches-scan.csv) checks other angular knots. Its best numerical result is only an optimum within a particular finite basis. [Variation checks](switches-mass.csv) refine an independent necessary test. A numerical lower mass below one provides no sufficiency certificate.

## What the same apparatus would report

For the [49E common configuration](twodials-check.md), keep the same weights, losses, time windows and scoring, with a fresh independently randomized replacement operation of probability .02. Use the indicated single input and three output carriers. To realize this as a state mixture on replaced launches, prepare three independent unbiased qubits before selecting any analyzer settings. This replacement procedure differs from a common phase error and from a dropped launch. Independently verify that replacement is uncorrelated with the settings and losses.

The [projected-arrow comparison](switches-test.csv) has ceiling .59090909 versus .61472585 from **both** the noisy quantum state and the local switch model. For a fresh single comparison under .005 mean bias per model and independent launches, above .6028174715909 reject the projected arrows. At or below it reject this calibrated pair of coincident forecasts. Hoeffding gives 192,985 launches for one-sided risk below .01. Do not pool tests with the earlier ideal-state designs. Reassess multiplicity before combining variants in a single experiment.

Use the [49E calibration controls](twodials-check.md), including independent verification of the combined .005 allowance, background, sign validity, herald errors and missed launches. Check unconditioned local rates and times against remote settings. A different time distribution is outside the sign model. No number of trials of the specified equatorial sign and independent erasure experiment separates the two coincident models. There are no experimental data.
