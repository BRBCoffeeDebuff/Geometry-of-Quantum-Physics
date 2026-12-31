# 34A · Can energy fix how two different pulses interfere?

[What came before](../ActionScale/route.md) · [Derivation](clock-proof.md) · [Attempts to disprove it](clock-checks.md) · [Record](README.md)

A clock can measure how fast an individual state turns. To predict interference we also need to know how one state's phase lines up with another's. Surprisingly, one clock can provide enough information, under three strong conditions.

* A physical time shift advances every prepared state by the same clock, whose frequencies are nonnegative and whose vacuum has frequency zero.
* A small change of **any** waveform can move its quantum state no farther than the calibrated change of the wave. This includes changing the shape.
* Every sufficiently regular waveform carries the full mean wave energy in the same calibrated units.

Assume the usual quantum state and probability rules. On the moving part of the wave these conditions fix the whole ordinary coherent-state comparison, including its phase in a common reference convention. We need no separate rule saying that adding the same wave to both leaves their similarity unchanged.

## Why the clock can reach across shapes

Imagine two nearby drawings on the surface of [time and smoothing depth](../ActionScale/height.md). Slide one drawing in time while making a tiny change to its shape. The clock motion alone reaches the speed limit. If the projection of the shape change onto this motion were wrong, adding a time shift of one sign or the other would exceed the limit.

This fixes how the phase between neighboring drawings changes as we smooth them. Deep in the sheet both become silence. Working back from there fixes their relative phase change. Doing this around each tiny square forces the same quarter-turn operation on the state as on the wave. A [known rigidity result](clock-protocol.md) then leaves only the usual coherent comparisons. The argument uses a surface of possible preparations. Light has no assigned path through its depth.

![A phase twist invisible to energy measurements changes comparisons between shapes](clock.png)

## A worked failure and test

Keep the energies in two equal-frequency components unchanged. Rotate the second phase by one turn times the fraction of energy in the first. Every separate pulse has exactly the correct energy histogram and time response. But if we vary how the energy is divided, its state changes too quickly. A faster twist can even escape a particular two-input test.

Use total squared amplitude one, equal input phases and amplitude pairs at 45° and 30° measured from the first component. A signed swap of the independently prepared systems has mean .93412 for the ordinary source and .46059 for the twisted one. On 172 independent pairs, reject the ordinary prediction in favor of the specified twist below a mean of .69735407, or reject that twist at or above it. The [one-sided error bounds](clock-test.csv) are below .01 under each fixed prediction by Hoeffding for scores between −1 and 1, allowing .005 systematic bias in the mean.

Calibrate the input amplitudes, phase reference, state purity, pair independence and swap visibility. Keep every pair, assigning zero to absent results and including their effect in the bias. If the budget cannot be demonstrated, withhold the decision. The faster twist and the 22.5° comparison are held-out calculations. The test cannot establish a continuum law. Both sources use conventional quantum mechanics, and a programmed classical response can mimic these means.

## How much simpler?

Given a coherent state, standard quantum mechanics supplies the overlap in one line. This argument explains why a clock, energy calibration and local bound could suffice for that family. It uses just the input waveform and one clock but requires the premises across an entire range of preparations. It still assumes quantum rays, their measurement probabilities and an action unit. It supplies no physical preparation of a single quantum or permanent record.
