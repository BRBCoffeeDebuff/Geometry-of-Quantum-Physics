# A clue in the wave

[One pulse](../ONE_PULSE.md) · [Previous guide](an-early-clue.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a receiver that writes down two predictions. Only later do we decide which to check. We sometimes substitute a reference signal for which one answer is certain. The test signal is supposed to give the rare sign 14.645% of the time for either question. Could a receiver predict perfectly, pass every matched reference check and still give the intended frequencies?

**Yes, if the incoming wave carries enough additional information.** One four-port mixer does it. Its extra input could be encoded in two temporal modes. No account of how the receiver picks a single port is derived here. The ordinary projector rule already predicts the mixer probabilities.

## Which comparison matters?

The overlap here is a number between zero and one. Identical pure shapes score one, perfectly distinguishable shapes zero. For pure waveforms this is the squared absolute value of their inner product. Compare each of the four reference waveforms with the target, weighting the references equally.

| Conditions | Exact result |
|---|---|
| All five inputs carry the same auxiliary state | [The two error rates add to at least 7.612%.](oneblind.md) |
| Four references share a pure waveform, the target may differ, and calibration is exact | [Minimum prediction error is 14.645% times waveform overlap.](targettime.md) |
| The references may all differ, prediction and calibration are perfect | [Mean overlap cannot exceed 85.3553%.](separateprobes.md) Reaching the limit forces a wrong target rate of 25%. |
| Both correct target rates are also required | [Mean overlap cannot exceed 83.1554%.](raterestriction.md) An explicit receiver reaches the bound. |

The last two numbers are **ceilings on similarity**, not estimates of experimental accuracy. A low overlap by itself never guarantees success for a particular set of signals. Near-perfect calibration does not justify assuming a perfect one. [Use the angle test with an independent interference measurement](separateprobes.md#checks-and-a-possible-experiment) for noisy data.

![Changing the time and frequency of a pulse affects predictability. A tiny admixture changes the meaning of perfect calibration.](targettime.png)

## Why this helps the original investigation

A measured delay and a distance between waveforms answer different questions. A change of frequency can leave the arrival histogram exactly the same and still change the receiver's information. The shape of the **complex wave** predicts this effect. A phase comparison reveals something that a single intensity recording misses.

The fixed-rate mixer also reproduces the proposed initial balance on target launches. On some checks it needs more than one spare pulse to honor either possible demand. Its success depends on an extra prepared mode, a sampling law and a prescribed unit to be paid. Conventional quantum theory still gives the shorter calculation of the signs. A common geometry of state and phase has not yet explained the size of a payment or the origin of an individual durable record. Nothing here establishes extra spacetime directions, a shorter route for light, or a holographic origin for the action unit.

The next comparison keeps the same budget even on the secret checks. That condition can be tested separately from reproducing a histogram.
