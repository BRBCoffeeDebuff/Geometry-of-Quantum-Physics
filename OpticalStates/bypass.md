# 36G · Losing the time origin can leave interference intact

[Proof and costs](bypass-proof.md) · [Instrument and checks](bypass-check.md) · [Prior art](bypass-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

The [previous experiment](match.md) needed a reference for each frequency. If we send one excitation down a split path at every frequency, most of the energy can go around the object we want to study. Can we pay for **both paths** and still probe arbitrarily high frequencies?

**Yes, on average.** Choose a frequency at random before the launch. Split one excitation between the device and a bypass. Undo the split. The returning light should go to a known port unless the device changes its phase. Try high frequencies less often, but give every one a chance. Keep the idle launches in the statistics. In this design the energy per launch has a finite average and no upper limit.

When every frequency has an independent unknown phase origin shared by the two paths, we can prove the best possible energy cost for this comparison. With only a single unknown **time** origin, that proof fails. There is a way to save energy.

## One clock is different from many independent rotations

Consider three alternatives in superposition.

* One excitation of frequency three goes through the bypass.
* One excitation of frequency one takes the bypass and one of frequency two goes through the device.
* One excitation of frequency three goes through the device.

All carry three energy units. Start the clock a little later. The middle alternative turns by one angle **plus** twice that angle. The others turn by three times the same angle. Nothing changes between the alternatives. But if each frequency turns by an independent random angle, the middle alternative loses its fixed relation to the others.

![Three equal-energy alternatives. A common shift in time retains interference. Independent changes of the three harmonic phases erase sensitivity to a sign reversal of the second harmonic.](bypass.png)

With the proportions in the [worked example](bypass-check.md), reversing frequency two changes the rate of a failed match from zero to **75%** under a common time shift. With independent random phases the failure rate is **37.5%** with or without the reversal. Both rates include every launch.

## How much is saved?

Sharing this equal-energy comparison between two frequencies lowers the average energy needed for the specified all-frequency guarantee from **0.65309 to 0.64508** fundamental units. A modest change is enough to disprove the earlier minimum under this weaker restriction. It does not establish the global optimum. The construction needs a way to convert one quantum at frequency three into two at frequencies one and two and to recombine the alternatives coherently. That is a nonlinear optical resource. A row of ordinary beam splitters alone cannot do it.

The point for geometry is concrete. A change of the time origin moves different frequencies by **related** angles. Merely giving every wave a way to rotate its phase leaves those angles independent. A common clock relationship can preserve measurable information that separate phase averages lose. Standard quantum mechanics predicts this result. It gives no evidence that light had to take a shortcut in time.
