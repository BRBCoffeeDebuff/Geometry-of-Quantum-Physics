# 54Z · What the lamps do when the source is off

[Proof](vacuumvote-proof.md) · [Checks](vacuumvote-check.md) · [Literature and protocol](vacuumvote-protocol.md)

Three apparatuses all show 60/30/10, exactly one lamp per launch, for the same reference wave. Now put the entire excitation in arm three. How often will the **first** lamp light?

| Apparatus | First lamp on the reference | First lamp on vacuum | First lamp with arm three alone |
|---|---:|---:|---:|
| Direct detection | 60% | 0% | 0% |
| Use a preset report on a quarter of launches | 60% | 15% | 15% |
| Swap in a stored copy of the reference | 60% | 60% | 60% |

There is a short rule for every new input under the assumptions below. **Keep the vacuum reports. Fill in just the blank vacuum trials using the incoming wave's squared amplitudes.** The resulting distribution is exactly the predicted distribution of reports. This is a way to calculate rates. It does not say the device actually runs a vacuum experiment first.

![Three readers agree at one input and have different slopes fixed by vacuum trials.](vacuumvote.png)

Why does this work? An isolated site sees only the difference between a local excitation and an empty mode. When the excitation is somewhere else, the site's input looks like vacuum. The [third-path result for count totals](weakarm.md) makes one report compulsory on other preparations once it is guaranteed on one full reference. Those facts leave very little room for changing the rates.

We have assumed one quantum on the signal side, local quantum meters, and an ideal count test at a reference with at least three occupied arms. Even a device with a shared entangled memory is allowed. If the meters never light on vacuum, the squared-amplitude rule for all the paths follows under those assumptions. This is a calibration result **inside** quantum theory. It leaves the origin of an excitation, the physical scale of its action and the dynamics of an irreversible report unresolved.
