# Reproduction and a binary contrast test

[Result](thinfringe.md) · [Proof](thinfringe-proof.md) · [Screen](thinfringe-protocol.md)

Run `python3 -B thinfringe.py` and `python3 -B thinfringe_plot.py` with Python 3.12.14 and the [pinned libraries](README.md#replay) in this directory. Four tables and the figure replayed byte for byte. [Code](thinfringe.py), [plot source](thinfringe_plot.py).

* [Envelopes](thinfringe-envelope.csv) compare the first bound with a linear program over distributions of conditional second moments, and the second with direct nested scalar optimization. Agreement within $10^{-6}$ including fractional exponents. No solver was used to prove the bounds.
* [Packet check](thinfringe-fock.csv) integrates in momentum by Gauss–Hermite quadrature and independently exponentiates the finite oscillator generator. Two padding levels were inadequate at packet index 32 (error .00228). At 64 levels of padding all four examples agree within $10^{-8}$. [Scaling](thinfringe-data.csv) uses the integral and analytic thermal remainder, storing natural logarithms. At $N=64$ the rare packet mixture gives log visibility −25.69, above the Gaussian separable cap −32. This tiny effect is a disproof of a universal scaling law, a poor practical fringe target. No random samples.

## A larger, directly readable comparison

Use the [64-receiver preparation](onenote.md) with $x=2,r=1,D=4$. Calibrate the product displacement on each branch separately and bound the local centered position budget, requiring $r\ge.98$. A lower bound on each squared displacement suffices. Calibration must include source independence, the blank interferometer, phase and receiver gains, losses and detector asymmetry. The alternative requires phase alignment to see the predicted contrast. Unexpected conditional operations, a shared source memory or biased missing starts can invalidate the inference.

At one fixed phase use the dark-port count on every independent start. Under depth at most eight, $V\le.107622$ so $P_{\rm dark}\ge.4461894$ regardless of the unknown fringe phase. The collective design predicts .43233236. With absolute probability bias at most .002 on each model, [55,100 trials](thinfringe-test.csv) suffice. Below 24,203 dark outcomes reject depth at most eight. Otherwise reject this design against the specified class. Worst binomial errors .009754 and .009996. Rejecting the design does not establish small groups. The calibration errors must be bounded separately.

A cheaper alternative tests separability alone with 1,700 trials, rejecting below 787. Choose one comparison in advance. Running both as independent claims requires multiplicity control. All rates are theoretical and standard quantum mechanics is the comparator. No departure or experimental verification.
