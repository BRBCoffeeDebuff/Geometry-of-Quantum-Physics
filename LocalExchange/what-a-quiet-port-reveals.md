# What a quiet port reveals

[One pulse](../ONE_PULSE.md) · [Previous guide](a-turn-and-a-photon.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Two beams meet at a splitter. One exit stays dark. What can we learn about their history?

Here is a puzzle. Start with an entangled pair of beams. Keep one as a reference and send the other to a device that measures it. The device discards the beam and makes a fresh one from the result. The entanglement is gone. Yet the fresh beam can cancel perfectly against the reference. **Can we still find out if the original pair was entangled?**

![The gap between a separable source and the entangled example depends on loss and how much information is extracted from the copies.](quietpurity.png)

## Two different questions

**If the source is known, test the device.** A [previously proposed experiment](darkprobe-protocol.md) uses a source with matching numbers of photons in the two beams and a definite phase relationship between the possible numbers. Instead of sending in different amounts one by one, it tests all amounts together. Arrange a precise cancellation, with the device unable to see the reference beam. Exact darkness then fixes what the device does to every possible input. Several different internal mechanisms could produce that same response.

[A finite test](darkprobe.md) asks a narrower question. Could that device put out exactly one photon on 98% of launches with the input blocked? With one photon on average in each probe beam, such a device must light the monitored exit at least about seven times per thousand test launches. A sufficiently low rate rules it out. This uses a single yes-or-no detector and places no upper limit on individual bursts.

**If the device is unknown, test the source.** [Three observations](quietpurity.md) can sometimes answer the puzzle. Measure how often an input detector stays quiet at a specified sensitivity. Compare two independent copies of the outgoing signal to estimate how mixed it is. Finally record how often the reference and signal fail to cancel.

In the example the signal has become more mixed even as it matches the reference exactly. With no entanglement at the source, any extra randomness made inside the device would hurt the match. And the device cannot obtain a perfectly accurate label for overlapping input states. Those two limits together give a minimum failure rate. The entangled source evades it.

The loophole is concrete. A shared random amplitude and a hidden wire feeding that amplitude into the device can mimic all three results. Every mode and every message the device receives has to be included in the preparation. This is an entanglement test with trusted parts of the apparatus. It is not a Bell test.

## Why the distinction matters

| What is trusted | What follows | What remains uncertain |
|---|---|---|
| A few ideal number probes and an extra response cap | [Bounds on the whole distribution](ladderlaw.md) | Very bright rare outputs and calibration errors |
| A specified entangled pair and an isolated reference | [One dark exit constrains the device](darkprobe.md) | Its internal realization and errors below sensitivity |
| A fixed local device, independent copies and calibrated counters | [Purity loss plus cancellation can certify input entanglement](quietpurity.md) | The exact source state and device |

The first bound comes from ordinary count moments. The second uses the distance between vectors of square roots of probabilities. The third uses purity, the overlap of a state with an independent copy. Each calculation assumes quantum states and a specified connection between fields and detector reports. None derives the photon unit or a permanent event from a drawing of a wave.

The open question is how much of the initial pair we can infer by adding just a resource measurement, such as the mean energy entering the device. Testing the controlled cancellation locally comes before interpreting the result as new physics.
