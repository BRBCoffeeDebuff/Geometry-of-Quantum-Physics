# 34S · A drawing of a pulse can tell a memory how to collect it

[Research record](README.md) · [Comparison, prior work and search log](collect-protocol.md) · [Proof and numerical details](collect-proof.md)

Pin a drawing of a wave along an edge of a sheet and let the sheet relax. Move away from the edge. Fast ripples fade first. A wave oscillating three times faster than another keeps the **cube** of the fraction the slower wave keeps. When the slow amplitude has fallen to half, the fast amplitude has fallen to one eighth.

**Use this drawing as a control instruction.** Give each frequency a matching empty storage oscillator. Turn energy out of each source mode into its matching memory. Control all the exchanges so that the wave left behind is exactly the one drawn at a common depth in the sheet. The remaining fractions refer to amplitudes. Their squares give energy fractions.

This does more than reproduce a picture. Under the [same source restriction](budget.md) that led to a distance between pulses, the drawing tells us how to avoid a failure in [the previous transfer experiment](exchange.md). When energy can come back through internal states we have never seen, the common depth keeps the unwanted paths cancelled. One initially saturated wave suffices for the proof.

![The high tone rotates faster at first and slows near the end. Its total angle matches the constant-rate control. The shaped exchange stores both excitations, while the constant exchange leaves some behind.](collect.png)

## Same rotations, different result

Try two tones, at frequencies one and three. Give each one excitation. Use the deliberately extended source with one additional internal state. Rotate the low tone at constant speed. For the high tone either use the same constant speed or follow the cube rule. Each link makes a quarter turn in both experiments.

| What is predicted at the end? | Same constant rates | Common sheet depth |
|---|---:|---:|
| Ordinary source, both excitations stored | 100% | 100% |
| Extended source, both stored | 78.57% | 100% |
| Extended source, mean energy in memory out of four units | 3.467 | 4 |
| Extended source, largest occupation of extra state during the exchange | 8.49% | 0% |

The two-excitation test uses a whole family of prepared states to identify its two number modes and requires a number preparation. For a single wave at the energy minimum the result is different in kind. The entire wave transfers with its phase, apart from a known quarter turn, and the source finishes empty. If the initial wave has uncertain energy, the stored energy still has that uncertainty.

## Why that drawing?

Returning energy can reveal paths inside the source that steady forces did not reveal. Their cancellation depends on the **fractional rate of decrease of each remaining amplitude, divided by its frequency**. To keep cancellation for every allowed internal extension throughout the exchange, those rates must agree. Calling their accumulated common value depth gives precisely the smoothing of the minimum sheet. The derivation assumes real resonant links that mix matching modes and applies before the first complete turn. It does not rule out an excursion followed by a later recovery.

The single-mode rotation formula is [known](collect-protocol.md). The useful result here is a reason to coordinate different rotations this way even when we know little about the reverse links. With ordinary bosonic source modes known in advance, constant rates are simpler.

## What it costs

We assume independent control over each frequency and matching storage oscillators. With a bound on the coupling relative to frequency, the slowest tone sets the shortest permitted time. A spectrum extending down to zero presents a real obstacle. For [the example pulse](budget.md), using frequencies .05 through 12 takes 31.42 time units at the specified maximum relative strength. If both the full and restricted waves reach their source minima, the full input then leaves the source empty with probability at least 99.53%. The squared overlap with the ideal full transfer is 99.07%. Covering slower waves takes longer. [Other bands](collect-bands.csv)

This calculation concerns access to modes. A local receiver intercepting a passing light pulse has additional restrictions on time, space and bandwidth. The depth of the drawing is programmed into an apparatus. There is no evidence that light travels through a second time direction.

## An instrument test

Engineer two resonant source and storage pairs with the specified additional two-excitation state, turning its coupling off for the ordinary control. Calibrate the relative signs, frequencies, individual exchange rates, joint input and loss independently. Supply the same total angle and turnaround time in both schedules. Verify the sampled control profile as well as the area. Read both memories and remaining source energy on every trial. A charge of four units in memory must be resolved as one excitation in each tested mode or verified using the restricted sector. Use separate runs for intermediate observations.

For the extended source, [221 independent trials per schedule](collect-test.csv) distinguish the two ideal final probabilities at a cut of .892854, given .005 combined probability bias and one-sided risk below .01 under each law. Reject the flat prediction if the entire range of possible observed fractions lies above the cut. Reject the common-depth prediction if the entire range lies below it. Apply the test to each corresponding schedule. Include missing attempts in the ranges. Timing errors, drift, extra levels, detuning, thermal inputs, dark counts and recovery must fit the calibration budget. The controls are exploratory.

This would test a proposed exchange in an engineered system. Both laws use quantum mechanics. Emptying one system into another still permits a reversal. The origin of the action unit, the final recorded event and the physical construction of a local receiver remain open.

[Proof](collect-proof.md) · [All schedules](collect-data.csv) · [Time traces](collect-time.csv) · [Code](collect.py)
