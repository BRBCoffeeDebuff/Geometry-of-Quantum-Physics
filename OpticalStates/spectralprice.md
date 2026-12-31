# 53O · How much does a switch change the colour of light?

[Proof](spectralprice-proof.md) · [Checks](spectralprice-check.md) · [Literature and protocol](spectralprice-protocol.md)

Send in one pure tone. A switch moving in rhythm can produce tones above and below it. Sort the outgoing light by frequency and count how many steps each part has moved, counting both up and down as positive. **The average distance moved is the cost of the smoothest disk filling the switch history**, in the ideal envelope model.

A switch can move equal amounts up and down. The average energy change is then zero while the average distance moved is positive. The surface therefore gives a measurable spectral quantity. It leaves open why a controller should minimize it.

![First moment errors shrink at a large carrier. With a harmonic that tracks the carrier, the second moment stays near half the envelope value.](spectralprice.png)

There is a catch. The textbook envelope calculation allows steps below zero frequency. Simply discarding them loses light. An existing correction for a sinusoidal modulator suggests how to build a reversible model with only positive frequencies. In that model a high carrier protects the first average and the gated reading. A weak rapid ripple can still fool a test based on the **square** of the distance.

For the [half-transfer trial](onehump.md) at 1,024 carrier steps, the calculated mean distance is .079826 steps, very close to the surface value .079828. This numerical agreement assumes a particular frequency boundary. A photon energy per step has to be supplied separately.
