# 40P · How soon can two signals agree on a split?

[The energy map](fraction.md) · [Literature and design](pairtime-protocol.md) · [Proof](pairtime-proof.md) · [Reproduction and experiment](pairtime-check.md)

Imagine a device that turns one light signal into two. Ask it to give the second output about forty percent of the energy. Then ask it to make the signals arrive together. Give it one point for meeting whichever request you check. Choose the check independently of how the device prepared its outputs.

A very precise split leaves little freedom in the second frequency once we know the sum. To make a sharp peak in the **difference of arrival times** we need a range of those frequencies. This is the same reason a pure tone has no sharp beat. The *sum* of frequencies can stay extremely precise throughout.

## Two clocks would spoil the test

Send a pulse and a copy compressed sevenfold in time. Require the same shape of the wave over possible splits, including its phase. Keep the same physical stopwatch for both colors. Allow 35% through 45% in the share test. For the timing test use a window extending one time unit either side of zero. The two central total angular frequencies are 2 and 14 per time unit, each spread uniformly in probability over ±0.1%.

![The optimal amplitudes in the shaded target band and outside depend on color. At 2 and 14 the best common score lies about two percentage points below the retuned score.](pairtime.png)

The best common shape passes the share test 89.74% of the time. Its timing scores are 18.06% and 69.88%. Across four equally common checks this gives **66.86%**. Let the device change its shape with color and it can reach **68.82%**. Both figures are predictions for ideal waves. The [bounds](pairtime-bounds.csv) include the error from representing a continuum by finitely many numbers.

Now shorten the allowed timing error sevenfold for the faster pulse. The same shape becomes optimal for both. The difference was a way of testing the response of a receiver against an external clock.

## What changed?

The previous argument ruled out a perfectly sharp fractional payment under specified conditions. A narrow spread could still fool a coarse energy meter. Here the spread has a second observable consequence. A timing measurement on fresh launches helps test that explanation.

The conventional calculation is just Fourier propagation of a two-frequency wave. Geometry shortens the explanation by identifying the direction **along a line of fixed total** as the coordinate paired with relative delay. It supplies no new probability rule. Both receivers are allowed by ordinary quantum theory. A click alone gives neither a share nor two arrival times. Actual pairs, a calibrated way of measuring them and a common clock are substantial new assumptions.
