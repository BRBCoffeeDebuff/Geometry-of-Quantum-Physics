# 42T · Two sources with identical single-frequency readings

[Plan](../RESEARCH_PLAN.md) · [Prior work and comparison](bandpairs-protocol.md) · [Proof](bandpairs-proof.md) · [Measurements](bandpairs-check.md)

Can we make the fluctuating surface into a signal that somebody can actually send? **Yes, over a finite band, if we start with a quantum vacuum.** Use the drawing of [pairs of times](chords.md) as instructions to displace an ordinary wave. Send only frequencies within the receiver's band.

In a single directed channel each admitted oscillator now has half a photon of mean excitation above vacuum. Doubling the highest frequency from 5 to 10 GHz with the lower end at zero doubles the number of modes in a fixed time. It also doubles the average energy per photon. The power rises fourfold, from 4.14 to 16.57 femtowatts. This explains why an [unrestricted version](noisefloor.md) fails. One can test that cost with two calibrated phase settings and a power balance. A Gaussian source can have exactly the same cost.

## A way to see the pairs

Draw the random time pairs **once** and use them for both the low and the high note. Now try the same thing but redraw the pairs for each frequency. If you listen to either note alone, every statistic is identical. Jointly they differ. A pair that changes the low note can also change the high note. The ordinary correlation of signed readings vanishes. The correlation of their squares survives.

![The power cost of the band and a two-frequency test even when individual distributions agree](bandpairs.png)

The right-hand plot keeps 1 and 2 GHz and lengthens the repetition period. At 1 ns a bounded joint score averages .269 for shared pairs and .220 for independent pairs. A power-matched Gaussian gives .150. Longer periods average over more fluctuations, making these particular narrow frequency components less revealing. The loss of contrast is a useful warning when designing a test.

**What geometry bought us.** The endpoint picture gives a simple inverse-frequency rule for the excess correlation. There is no need for an extra physical mode, entanglement or an exotic detector. An ordinary classical random drive on a quantum input realizes the full rule. It takes one chosen jump size, an independently supplied action scale, a band and a prescription for coupling to the field. The vacuum alone costs less and has none of these excess correlations. We should now ask why the actual blank might have the simpler Gaussian form.
