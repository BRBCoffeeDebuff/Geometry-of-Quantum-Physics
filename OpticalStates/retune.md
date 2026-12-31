# 39Z · Which part of the limit belongs to the time window?

[First pair](twoaxis.md) · [Previous limit](alarms.md) · [Screen](retune-protocol.md) · [Proof](retune-proof.md) · [Checks and test](retune-check.md)

**The positive relative blank limit belongs to the chosen wave components. It disappears if we can keep changing what the instrument listens for inside the very same window.** There is a price. The useful signals become extremely rare and the required frequencies grow.

Keep the same photon. Picture a clock face running fast at both edges of the pulse and slowly in the middle. On this drawing put a smooth wave with two components, sine and cosine. A meter can sample them by running two prescribed weight functions in ordinary time. No clock has to run at a different physical speed. The drawing describes **when the apparatus is sensitive**.

![Two real sampling weights in one gate and the price of a more selective reading](retune.png)

The meter checks for exactly one excitation of the selected oscillator and sends that oscillator to its ground state on success. This can still leave light in its partner or in another wave shape. As we raise the carrier $K$ on the drawing, the meter overlaps ever less of the incoming photon. Yet the vacuum response falls even faster. That difference makes the rare selected trials increasingly informative and increasingly likely to leave the **entire** field empty.

|Carrier $K$|Signals per million photon launches|Signals per million blanks|Light remains given a photon signal|
|---:|---:|---:|---:|
|2|213,303|1,008|0.647%|
|3|26,839|10.88|0.0460%|
|4|1,458|0.0541|0.00379%|
|6|0.626|0.000000391|0.0000624%|

These are [ideal model rates](retune-data.csv), including every launch. The very small values are theoretical extrapolations. At $K=2$ a signal favors the photon by about 212 to one in likelihood. Under the [former restriction](alarms.md), where the two components include the quadrature making the incident photon, even the best choice of the other component cannot do that at this accuracy. The input, duration and vacuum readout are unchanged. Both sampling functions have changed.

## Two limits that survive

* Fix **any finite set** of ordinary local canonical modes in advance. No redesign of the readout alone can make both the relative blank rate and the conditional chance of remaining light tend to zero. Limiting the physical frequencies of all those balanced modes also imposes a cost.
* In the **full interval**, perfect silence and exact removal with positive success remain excluded for this photon. The sequence takes neither limit at positive signal rate. It also uses an ideal quantum operation whose hardware and energy supply are unspecified.

A geometry of the time interval explains the change in sensitivity. The same stretched coordinate was already useful for [estimating detector noise](../Fields/quiet.md). Ordinary quantum field theory supplies the vacuum, the input photon and the outcome rule. We have no evidence of a photon seeking the detector by a shortest path, a universal action payment to the meter or an additional spatial direction.
