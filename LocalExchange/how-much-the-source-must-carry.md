# How much the source must carry

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-quiet-port-reveals.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A source sends out two beams. One stays at home. A box takes the second beam and sends light back. When the returning beam meets the one at home, the two cancel at one exit of a beam splitter.

**Can the box get away with knowing almost nothing about the original light?** It could if both beams were always the same known waves. The box could throw its input away and make a perfect replacement. The problem gets interesting when the beam at home is unpredictable.

## Try the experiment in reverse

Imagine reversing the last splitter. There is light in just one input and vacuum in the other. Make the splitter send the smaller share to the beam at home. The two outgoing beams are then a brighter and a dimmer view of one signal. Starting from the bright view we could make a substitute for the dim one just by letting some light escape.

This works even if someone else kept a quantum memory of the source. Compare the beams with that memory, and the substitute gives exactly the same answers as the original dim beam. But the dimming loses some ability to distinguish **any** two different possible states. Both statements together put a limit on what that third party can know.

![How much extra uncertainty the signal must carry when part of its description is held outside the device. A corrected phase change leaves the exit just as dark.](sourceprice.png)

[The exact result](sourceprice.md) is about a box with only one incoming signal, with no other message from the source. Suppose the beam at home has the thermal state of a single mode with one photon on average. Allow at most that same mean in the signal sent to the box. Set the splitter to give the beam at home a third of the light in our reversed picture. Perfect cancellation forces the original pair to be pure and entangled. Its two photon numbers match exactly. The device may then measure its input, destroy the entanglement and make a new beam.

Two qualifications are essential.

* **A mean is insufficient to certify the reference.** A completely predictable wave can have the same mean. At an equal split even a mixed pair can meet the entropy minimum.
* **The original phases remain ambiguous.** Change the sign of just the two-photon part and undo that change inside the box. No downstream observation can expose the switch. A separate phase-sensitive [measurement before the box](sourceprice.md#independent-checks-and-a-small-falsification-test) can.

## From perfect silence to a finite test

Real measurements can establish an upper limit on the chance of a hit. We first [translate that limit into an angle](anglecost.md) between the actual and substitute descriptions. The angle is small if the two are hard to tell apart. A bound on average energy limits how fast uncertainty can change along this angle, even for beams that occasionally carry very many photons.

The next step uses the energy of a missing possibility. In a pure number-matched pair the first two possibilities are no photons in either beam, then one in each. If the pair is forbidden from ever having both beams empty, the least costly way to retain the same range of probabilities puts the two largest weights on one photon in either beam. That swap costs a definite amount at fixed temperature when the probabilities can readjust. It limits how much of a mixed source can hide outside one principal state.

[The worked test](mixedlimit.md) uses a fainter beam at home, about one photon per nine launches, and one share out of eleven on reversing the splitter. Here are conditional predictions for zero observed hits and at least 90% efficiency. The percentages are lower confidence bounds on the largest eigenvalue, the maximum weight the source can have in a single pure state.

| Independent launches | Exact marginal calibration | With the stated allowances |
|---:|---:|---:|
| 100,000 | 86.63% | 84.69% |
| 1 million | 95.77% | 93.84% |
| 10 million | 98.66% | 96.74% |

The confidence procedure is 99% for one preselected row conditional on calibration. Only the middle row is the primary proposal. With those allowances a separable source reaches at most 91.21%. These are calculated limits. No optical experiment has been run.

**The calibration dominates.** A deliberately conservative way to verify the input data for the middle row uses more than five quadrillion preparations. It also needs a separate limit on what the brightest unmeasured pulses could carry. This cost describes one method. It leaves open whether a few bounded readings could suffice. If two copies of both original beams can be brought together, directly comparing them is simpler.

## Where this fits in a geometric explanation

| Geometry | What it explains | What it assumes |
|---|---|---|
| Two fractions of one occupied direction | Why one returned beam can stand in for the other | A trusted lossless splitter and a vacuum mode |
| A shortest angle between descriptions | How much a small failure to cancel can matter | Quantum states, purification and an energy budget |
| The first two directions of the number ladder | Why excluding the joint vacuum has a price | A nondegenerate photon ladder at a specified frequency |

The minimum over ways of assigning the missing information is called entanglement of purification. The same quantity has a [proposed geometric interpretation in holography](sourceprice-protocol.md). Our calculation needs no gravitational interior. It also uses a different geometry from the minimum cost of [filling in a time waveform](a-turn-and-a-photon.md). Neither minimization demonstrates that light travels through an additional physical dimension. The major open step is still to get a universal action unit and an individual irreversible record from physical premises that do not already put them in.
