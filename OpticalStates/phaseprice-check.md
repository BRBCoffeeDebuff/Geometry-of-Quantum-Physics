# One matched sign checks a restriction on the pairs

[Reader](phaseprice.md) · [Protocol](phaseprice-protocol.md) · [Proof](phaseprice-proof.md)

## Apparatus and predeclared decision

Send exactly one equatorial qubit with phase chosen uniformly from six. Ensure there is no extra source-dependent reference, wavelength, timing label, copy or ancilla communicated to the distribution device. The device supplies two independent blank carriers, implements the fixed [central three-receiver isometry](thirdreader-proof.md) for the unrestricted prediction and sends one qubit to each receiver. Randomly choose a receiver uniformly after distribution. At the receiver, set the analyzer to the preparation phase through a separate control. The distributor must have no access to this command or the phase other than through the qubit. Count plus as 1, minus as −1 and missed or invalid outcomes as zero. Keep every launch and log all other outputs.

Under independent detection efficiency .90, the best constrained prediction is .5625. The ideal central isometry predicts .6000, given by .75 plus, .15 minus and .10 missed. The constrained optimum predicts .73125 plus, .16875 minus and .10 missed. Ideal dual-rail measurements have zero double clicks at an individual receiver and independent loss across receivers, with simultaneous registrations at distinct receivers allowed. An uncontrolled optical splitter with a single photon is a different preparation of the outputs.

Allow residual absolute mean bias .005 under each prediction. At [48,716 independent launches](phaseprice-test.csv) reject the constrained class for means above .58125. At or below it reject the specified central-isometry forecast in this comparison. The remaining margin is .01375 on either side. The one-sided Hoeffding risks are below .01 using score range two. This is a proposed single test with no data. The other channels and moment checks are controls.

This exclusion assumes standard quantum input dimension, deterministic channel dynamics, calibrated output qubits and analyzers. It is a test of whether this **quantum channel** can also admit the planar pair description. It does not bound arbitrary classical communication, test all hidden variables or demonstrate a deviation from quantum theory. With the actual setting supplied to the device the score can reach .90.

Independently calibrate source purity, single occupancy, side channels, channel fidelity and losses, phase commands, dark counts, timing windows, detector recovery and port imbalance. Bound the effect of multiple carriers and preparation failures on the unconditional score. Check unconditional local counts and times for dependence on other analyzer settings. Perfect label leakage on a fraction $f$ of trials can raise the constrained mean by $.3375 f$ if the rest already attain the bound. Thus even a leakage allowance of .0149 would consume more than the whole .005 budget in that scenario. Withhold the test if the full budget cannot be certified. Prior optical experiments cited in [49B](thirdreader-protocol.md) do not establish deterministic operation at this precision.

## Reproduction

Use [phaseprice.py](phaseprice.py) and [phaseprice_plot.py](phaseprice_plot.py) per [Replay](README.md#replay), Python 3.12.14, seed 4903. Five tables and one plot replayed byte for byte.

* [Spectra](phaseprice-spectrum.csv) come from direct six-state projectors on the 16-dimensional reference and three receivers. The largest eigenvalues are $2/3$ and $1/2$. The latter has multiplicity three. No symmetric restriction is imposed.
* [Channel checks](phaseprice-data.csv) compare Choi expectations to direct propagation for both equality constructions and 100 random asymmetric isometries with environment dimensions one to seven. All scores agree to $10^{-8}$ and the inequality holds. These tests can catch normalization and transpose errors. They cannot establish the supremum.
* [Pair controls](phaseprice-pairs.csv) trace out each of the three outputs in turn. For the six probes and three extra phases, test the entire two-qubit state against a separable decomposition and all signs at seven random analyzer pairs per margin. Maximum absolute error below $2\times10^{-16}$. The common arrow extension misses the triple contraction by .125 in every case.
* [Four designs](phaseprice-summary.csv) include measurement followed by preparation, the two quantum optima and a deliberately leaked input label. Fidelity is the probability of the matched plus outcome before losses. Treating the leaked label as free invalidates the inequality.
