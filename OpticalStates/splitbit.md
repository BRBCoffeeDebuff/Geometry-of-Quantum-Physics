# 56G · One photon, a bypass and two ordinary counters

[Proof](splitbit-proof.md) · [Checks](splitbit-check.md) · [Literature and protocol](splitbit-protocol.md)

Divide one photon equally between two paths. One path goes through the unknown machine. The other bypasses it and keeps the phase reference. Recombine the paths. A perfect machine makes one port bright and the other completely dark.

**With efficient counters it is enough to record which ones click.** Give a point for a bright click and subtract one for a dark click. Two clicks or no clicks earn zero. Average over every launch. The usual calculation assumes a single incoming photon, a protected bypass, a calibrated beam splitter and a fixed quantum channel. It allows the machine to emit arbitrarily many photons into the tested mode.

At perfect efficiency a mean of 0.99 certifies at least **96.58%** fidelity to ideal entangled transfer. Distinguishing two photons from three at each detector would add complexity. In this particular score, taking just the sign of the difference of exact photon numbers actually gives a smaller separation from the closest wrong pair.

![Exact number signs and two clicks give different responses to higher pairs. The response of the wrong pair can overtake the target when detection efficiency falls.](splitbit.png)

## A bad surprise at half efficiency

Suppose the device sends the empty input to one photon and the one-photon input to two. A small loss of phase coherence can make its mean difference exactly 0.5, just like the ideal channel. Yet the two output states of light before recombination have zero fidelity with the desired pair.

| Detector record | Ideal channel | Wrong channel |
|---|---:|---:|
| Neither | 50% | 25% |
| Bright only | 50% | 59.375% |
| Dark only | 0% | 9.375% |
| Both | 0% | 6.25% |

The shortcoming belongs to the subtraction. The original records are quite different. We should keep the two click rates separately.

This result removes the need for a bright laser reference at the measurement, and avoids scanning a continuum of phase angles. It requires an intact bypass and an independently supplied photon. It tests how a quantum message travels.
