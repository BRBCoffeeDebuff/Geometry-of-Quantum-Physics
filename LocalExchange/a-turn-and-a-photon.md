# A turn and a photon

[One pulse](../ONE_PULSE.md) · [Previous guide](what-counting-erases.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A knob makes one full turn. Must the detector get one photon?** A turn can set a lower bound on the average in a specific quantum apparatus. Even a device that reaches that bound can give wildly different answers from one launch to the next.

Try predicting the result for two devices. They both reverse the angle of the mean signal in one selected optical mode. They agree for every input on this reversed mean. With the input blocked, both average one photon out. With one photon in, both average two out.

| What we measure | Familiar Gaussian device | Second possible device |
|---|---:|---:|
| Empty output when the input is blocked | 50% | 1.9802% |
| Exactly one out when blocked | 25% | 98% |
| Two or more out when blocked | 25% | 0.0198% |
| Mean number out with two in | 3 | 99 |

In the second device, those rare large outputs each carry 101 photons. The surprise is the bottom row. **Any** device giving the same calibrated mean response and the same 98% result must average at least 99 on the two-photon test. The [proof](secondprobe.md) uses the length of a projection. A large part of the response available to the device is tied up in the empty output. A small remaining part has to produce a specified amplitude in the next test. The smaller that part, the greater the required brightness.

![A measured response to two photons bounds how close an empty-input count can come to exactly one every time.](secondprobe.png)

These are predictions for ideal devices, including one deliberately constructed to challenge a tempting inference. They are not observations.

## How the same drawing enters three calculations

Draw two real wave components as the two coordinates of a point. Think of the horizontal axis of the page as time. For each time the controller gives a rotation of the point. We can plot its direction as a curve around a circle.

1. **A continuous wave.** The time geometry assigns a cost to drawing a curve. Imagine filling the half-plane above it as smoothly as possible. The cost is the minimum sum of squared slopes over the filling. Applied to the integrated traveling field this gives its continuous action. Applied to the change in the controller it gives the [leading energy amplification](turngain.md) for long filtered inputs. One turn puts a lower bound on this cost. Doubling the input amplitude still quadruples its action. The drawing of a controller does not choose a universal amplitude.
2. **Work done by the control.** At fixed action one might guess that no gate adds more energy per unit action than the fastest angular speed in the drawing. This works for a [family of simple turns](turnspeed.md). A rounded reversal beats it by about 7.9% in the worked example. Counting only signed frequencies loses an interference term. The turning speed here has units of inverse time. It is unrelated to how fast light travels.
3. **A quantum device.** Ask the controller to produce the rotated **average** field even on very small inputs. Standard quantum mechanics requires the device to allow extra fluctuations. A simple one-turn profile reverses the phase of one wave packet. The familiar conjugator supplies the first column above. For general profiles, separate the drawing into the two senses of rotation. The least mean emission on vacuum is the [sum of the crossing amplitudes](turnnoise.md). The classical drawing cost divided by $2\pi$ adds their squares. These agree for a full crossing. A second one-turn waveform with two extra partial crossings has a larger minimum mean.

This last step imports the vacuum, the oscillator commutator, the action scale and a detector model. The ordinary derivation uses the same mode decomposition and a positive matrix of quantum fluctuations. Geometry helps identify which directions cost something. It has yet to supply the physical reason for the quantum assumptions.

## A different kind of turn we can test now

If an instrument already records an additive amount over time, we can turn a pointer once per proposed unit. Compare the pointer positions for two randomly selected windows. Any whole deposits disappear from the comparison. So does a steady stream when every window lasts equally long. [A second clock](windowturn.md) gives unequal durations and exposes that stream.

This experiment could use the same raw recording twice. It needs a calibrated conversion between the measured amount and the pointer angle. Changing the windows must leave the record unchanged. It tests a proposed unit on a record. See also the [optimal pointer angle](what-one-turn-fixes.md) under a separate action budget. Turning a pointer after recording a pulse and rotating the incoming wave are distinct physical operations.

## Where this leaves the larger question

* **A useful simplification.** The same boundary extension explains why very soft inputs amplify easily and why a winding costs something. A single projection bounds how close an ideal reversal can get to one count on every launch.
* **An informative failure.** Winding, mean fields and minimum vacuum emission together still allow both columns of the table. A further assumption of the least output on every number input forces the familiar thermal count law. Independently establishing that premise is harder than assuming the law.
* **A decisive measurement for these devices.** Prepare vacuum, one and two photons in the same calibrated mode. Use a phase reference for the two successive transition measurements. Separately count all outputs including failures, with a bright-pulse monitor to bound the missed tail. The [splitter test](secondprobe-trials.csv) distinguishes the two examples with threshold counters. Testing the general bound requires an independent upper limit on the entire mean, including pulses that saturate those counters.

Everything above is compatible with conventional quantum physics. The filling is an auxiliary boundary calculation. No faster route in physical spacetime, universal action unit, irreversible outcome or physical holographic storage follows from it. The open experimental issue is how much the first few input levels can tell us when the response at high numbers is imperfectly known.

[83F · Two clocks](windowturn.md) · [83G · Wave energy](turngain.md) · [83H · Reversal](turnspeed.md) · [83I · Quantum noise](turnnoise.md) · [83J · Second probe](secondprobe.md)
