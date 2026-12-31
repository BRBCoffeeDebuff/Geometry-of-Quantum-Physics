# 34L · What can a silent detector tell us?

[Research record](README.md) · [Prior experiments and frozen test](quiet-protocol.md) · [Derivation](quiet-proof.md)

Tap some light out of a pulse. Watch the tap and measure the energy that continues through. Keep every trial and mark the ones where the tap was silent. A pulse carrying more energy had more chances to trigger the tap. The silent group can therefore have a very different energy distribution from the original group.

For an ideal filter we can predict how the chance of silence changes as the tap becomes stronger. The rate of change depends only on the **average remaining energy in the silent group**. This is familiar in [photon statistics experiments](quiet-protocol.md).

The geometric connection is that the filter can be arranged to remove faster oscillations more strongly. It then acts on a classical wave just like moving into [the harmonic sheet](budget.md). If the silent group's mean energy follows that smoothed wave all the way in, the accumulated chance of silence fixes the entire original energy distribution. At infinite depth the probability of silence equals the probability of zero energy. It is the exponential of minus the wave action in calibrated units.

**The price of that conclusion.** We can omit the quantum spectral probability formula in this particular argument. We must instead supply an instrument rule for how every possible energy contributes to the silent group, plus a relation between wave energy and conditional mean readings for a continuum of settings. The arithmetic does not explain why an individual detector ever reports. A silent tap is a selective measurement, and its depth is a control setting, not the time light spent looking for a detector.

## Try to fool the test

The left panel shows the energy histograms of two one-mode sources. Both have mean two. After an ideal half-power tap, both give silence on 36.79% of launches and a mean of one energy unit among the silent transmissions. But one gives two units on 27.07% of unfiltered trials and the other on only 4.32%.

![Different energy histograms can have the same conditional mean at half and full transmission. They separate at the held-out tenth transmission.](quiet.png)

At 10% transmission the predicted fractions of silent trials are **16.53% and 15.62%**. A fresh check can distinguish this pair. A different pair can be built to pass any finite menu of checks. This is a mathematical limit even with infinitely precise instruments.

## Compare with the real pulse

Take the [signed wave](budget.md) of unit mean energy and action. At smoothing depth one the conditional mean energy is $1/8$ and the chance of silence is 47.24%. A source delivering exactly one energy unit every time also has the same original mean. At this depth it predicts silence on 13.53% of attempts and **still delivers one on every silent trial**. The distinction between a wave's mean and the amount in one record matters.

A useful finite check survives the counterexample. Measure conditional means at 17 equally spaced depths from zero to one. If these match the pulse exactly and the filter law holds, the chance of silence at the last setting must lie between 44.64% and 49.81%. This interval needs no fitted histogram. The [derivation](quiet-proof.md) gives the expansion for uncertain means.

## How to perform the one-mode comparison

Set power transmission 0.1 and use a clocked empty-or-triggered monitor on the reflected port. Use 184,159 independent launches. Under a total probability bias bound of .001, reject the specified Poisson law if even the highest compatible silent fraction lies below 0.16076289. Reject the specified alternative if even the lowest fraction is above it. Each model has one preselected rejection direction with error probability below .01. See [the full threshold](quiet-test.csv). Failures to arm or read the detector stay unresolved. Measure the transmitted energy on a separate calibrated channel and retain its joint record as a diagnostic.

Monitor efficiency is critical. With 95% efficiency and a .001 dark probability the Poisson silence rate rises to 18.07%, outside the allowed bias. The conditional mean still looks perfect. Calibrate transmission, frequency response, empty-gate dark events, launch jitter, recovery and loss independently. Use a new calibrated decision rule if the ideal test cannot be met. For the broadband version the tap must implement the specified frequency dependence and the transmitted meter must resolve energy. A generic attenuator does not produce this filter.

## Did this simplify the foundations?

The classical probability calculation and the quantum calculation agree under the stated conditions. An ordinary coherent pulse with shot-noise detection also gives the same silence curve. The argument makes the role of conditional energy transparent. It shifts the missing explanation into the measurement law. In particular it cannot derive the relative probabilities inside a degenerate energy bin, predict a post-measurement phase, or give a general rule for incompatible measurements.
