# 33V · One mean and two speed limits fix an entire energy histogram

Imagine collecting the whole energy of a pulse in one instrument. Repeat with an identical preparation. Sometimes the instrument reads zero. Other times the reading varies. Can the geometry of the waveform say how often each reading occurs?

**Yes, conditionally.** The [previous result](height.md) places a ceiling on the mean energy. The conditions limit how rapidly a pure state changes when a pulse is shifted in time or smoothed on a sheet. They must hold along the whole smoothing path. Reaching the ceiling for one pulse determines every probability in its energy histogram.

There is a simple way to draw the predicted histogram.

1. Measure the size of the waveform by its action divided by an independently chosen unit. Draw a Poisson random number with that mean.
2. Draw that many frequencies independently from the fraction of the pulse action at each frequency.
3. Add them and multiply by the same action unit. An empty sum gives zero.

This recipe produces exactly the conventional coherent-pulse energy distribution. We derive it without assuming separate emission events. It gives no way to decide from a broadband energy reading alone how many events happened or which detector received them. The [proof](spectrum-proof.md) gives a second realization that uses just one energy variable.

![Equal mean energy and variance conceal different histograms. The three-level control exceeds the speed limit at intermediate smoothing depths.](spectrum.png)

## Why does the sheet know so much?

Move into the sheet, and each frequency fades at its own rate. Higher frequencies fade faster. Reaching the ceiling forces the prepared state to follow a corresponding filter on its energies. Knowing the remaining size at **every** depth tells us the original distribution, much as knowing many differently filtered pictures can identify their ingredients. The smoothing coordinate is part of a calculation. No beam has to travel into an extra dimension.

For our [smooth pulse](height-checks.md) the mean energy is one in calibrated units, the variance two and the chance of zero about 36.79%. A deliberately different three-level system matches all three and both rates of change at the boundary. Deeper in the sheet it changes too fast. The computations retain this failure.

## A bounded measurement

Use an energy-resolving instrument on the whole output, with the action and time units fixed independently as in [33U](height.md). For a reading $Y$ in those units, score $e^{-Y}$. A genuine zero scores one. Preassign missing measurements a zero score and clip noisy results into the unit interval. Count every launch. Calibrate the score response over the spectrum, blank offsets, efficiency, saturation, drift and missed pulses. Require total systematic uncertainty at most .005 per mean. Unbounded missing energy and poorly characterized blanks can defeat the comparison.

For the calibrated continuous pulse law the expected score is .606531. The competing levels give .570280. On 13,366 independent launches, a mean below .5884054 rejects the specified continuous prediction against this competitor. A mean at or above the threshold rejects the competitor against that prediction. One-sided Hoeffding errors are at most .01 for each model with the stated bias. The [decision table](spectrum-test.csv) presumes exact theoretical premises. For a known small energy shortfall, [the uncertainty bound](spectrum-proof.md#3-what-follows-at-finite-precision) must fit within the budget or the test must be redesigned. The other two scores and the histogram bins are descriptive.

A conventional coherent-state source gives the same distribution immediately by independent frequency modes. A noiseless deterministic classical meter would always return the same energy, scoring $e^{-1}$ here. A classical random source or readout can imitate the histogram. This test compares calibrated preparations. It offers no separation from standard quantum mechanics. Deriving an absolute action unit and an individual record remains open.

[Prior work](spectrum-protocol.md) · [Derivation and control](spectrum-proof.md) · [Reproducible simulation](spectrum.py) · [Cumulative record](README.md)
