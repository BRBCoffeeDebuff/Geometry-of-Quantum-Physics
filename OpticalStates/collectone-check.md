# Replaying passive collection

[Guide](collectone.md) · [Proof](collectone-proof.md) · [Protocol](collectone-protocol.md)

Use Python 3.12.14 with [pinned dependencies](README.md#replay). Run `python3 -B collectone.py` and `python3 -B collectone_plot.py` here. [Solver](collectone.py) · [Plot](collectone_plot.py). Four tables and one figure reproduced byte for byte.

* [Networks](collectone-check.csv). For four spectra, draw independent complex unitary input and output basis changes by QR and arbitrary input superpositions at one through four excitations (seed 4811). Propagate creation operators into all six modes including the lost three. Compare the exactly-one weights with independent coefficient extraction by roots of unity on the input generating operator, and with the singular-basis convolution. All three agree within $10^{-8}$. The known basis defines the exact half threshold, avoiding a floating-point classification of a tied eigenvalue.
* [Controls](collectone-controls.csv). One transparent mode and two dark ones can give perfect counting from a three-particle input. Two half-transmitted excitations give mean one but success one half. With 32 incident excitations at transmission .2 a threshold clicks .99921 of the time and the probability of exactly one is .00634.
* [Time geometry](collectone-data.csv). Diagonalize the full rectangular delay map through $M=64$ via its Gram matrix. Check the shape and difference penalty independently. At $M=8$ the flat pulse gives .9375 and the pair gives .94151, exceeding the flat single but below the best single. At $M=64$ the pair gives .99883.

## A single blind test

Calibrate the complete one-particle transfer matrix including end bins, mode mismatch and losses. Prepare either one in the eight-slot sine mode or an input with no excitations anywhere in the more-than-half subspace. Count the whole collected port with number resolution at each start. Missing, zero and multiple counts are failures. Characterize dark events, saturation, dead time, incident preparation and the spectral threshold independently. Require .005 total absolute bias, including any systematic error from misclassifying the strong modes.

At least 14 successes in [17 independent starts](collectone-test.csv) challenge the weak-only account, fewer challenge the specified sine preparation. Worst binomial risks .00713 and .00252 or less. This test does not separate a good sine preparation from one with a hidden companion. Checking that requires more access or a second setting. No measured data.
