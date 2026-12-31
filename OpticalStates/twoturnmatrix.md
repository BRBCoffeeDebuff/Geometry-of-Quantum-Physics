# 57S · Two turns can hide two different clocks

[Proof](twoturnmatrix-proof.md) · [Checks](twoturnmatrix-check.md) · [Literature and protocol](twoturnmatrix-protocol.md)

**Take two mixers with the same minimum surface cost, the same mean energy and the same average charge in every channel basis.** After a balanced splitter the first gives one electron on each side on every trial. The second does so on only 68% of trials. Each has exactly two excess electrons in the ideal filled-level model.

## Move only the time of the second pulse

Use two identical one-turn pulses, one in each input, with wave shapes specified in the [calculation](twoturnmatrix-proof.md). Move one pulse half a period. Neither pulse has changed its shape or energy. Their overlap has changed.

| Probability of one on each side | Together | Half a period apart |
|---|---:|---:|
| Electrons from the ideal filled edge | 100% | 68% |
| Independently supplied photons with those same temporal shapes | 0% | 32% |
| Two fully distinguishable particles | 50% | 50% |

The second experiment needs its own source. These are predictions for ideal number measurements. The familiar calculation takes the squared overlap of the two temporal waveforms and adds it to one for electrons or subtracts it for photons, then divides by two. Both particles must be otherwise indistinguishable and the two input waveforms must be independently specified.

![Timing affects the two signs oppositely. Three basis choices give a mean predictable from boundary speed measurements](twoturnmatrix.png)

## A way to read the missing information from the boundary

A clock that records only the two separate average squared speeds misses when both pulses speed up together. Record also the **square of the total phase speed** and average that over time. For the two separate turns, dividing this new average by twice the sum of the two mean squared speeds gives the electron split probability directly. No pulse centers or widths have to be fitted. This shortcut requires the precise minimum family.

The [general formula](twoturnmatrix-proof.md) also works when the two mixing operations act on directions that are neither identical nor perpendicular. It predicts the average probability of a split for three settings. Use the original paths, a balanced combiner and a balanced combiner with a quarter-cycle phase shift. A particular setting can carry additional information.

**What has been simplified?** If the pulses are known, the ordinary overlap calculation is shorter. If only the mean channel matrix and two integrated clock readings are known, the geometric formula makes a prediction without reconstructing the whole waveform. A distorted pulse breaks the formula. The boundary time is the time of a specified drive. The filled reference, quantum statistics and the action unit still enter separately.
