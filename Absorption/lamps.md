# 30L · What keeps two lamps from firing together?

[Research record](README.md) · [Screen and frozen comparisons](lamps-protocol.md) · [Proof and controls](lamps-proof.md)

Send a single excitation toward two separated detectors. Each detector can answer yes or no. Allow every result, including both yes and both no. We give the detectors one restriction. Neither can receive a message from the other during the measurement.

**If each detector is silent on vacuum, the two cannot fire together.** On the part of the wave in the left arm the right detector has vacuum. On the part in the right arm the left detector has vacuum. The double-report amplitude vanishes on each part and hence on their sum. If both detectors respond perfectly to one excitation, exactly one reports. With inefficiency both can miss.

This removes a rule that forced the two lamps to be exclusive by design. It still starts with one excitation, the quantum rules for combining amplitudes and the probabilities of local responses. It explains a forbidden pair of reports. It does not say why this particular launch chose the left lamp.

## The same two calibrations can hide three different machines

Let each site report on 5% of vacuum trials and 45% of single-excitation trials. Send a balanced wave, half the intensity to each arm. At each site the chance of a report is 25%, independent of the relative phase. How often can both report?

| Detector preparation at equal path phases | Neither | A only | B only | Both |
|---|---:|---:|---:|---:|
| Independent, insensitive to phase | 52.25% | 22.75% | 22.75% | 2.25% |
| Independent, phase sensitive at the maximum | 54.5% | 20.5% | 20.5% | 4.5% |
| Common enable switch at the maximum | 59% | 16% | 16% | 9% |

For the last line imagine a shared coin that activates both instruments on half the launches. When active they each use a phase reference and a projection with a 10% vacuum response and 90% one-excitation response. Half the time neither is active. Each device still passes the same two local tests. **Even sharing entanglement cannot exceed 9% under these calibrations.** Counting only the two local rates misses the difference.

![Phase changes the double reports without changing either local rate. On the right a separate experiment uses one shared auxiliary excitation and four trusted inputs.](lamps.png)

## A different test can expose a shared quantum resource

Now give the two sites **one extra excitation** in a coherent superposition across them. Each flags just the symmetric combination of one excitation from its signal or its auxiliary. Try four preparations of the signal. Plus and minus are balanced waves with either the same phase or opposite phases. Also try vacuum and one excitation in each input arm.

A quarter of plus launches give both flags. The other three inputs never do. Each local report probability stays at a quarter. For any pair of apparatuses that share only classical randomness the plus coincidence probability can be no greater than the sum of the other three. This follows from [Tsang's earlier measurement bound](lamps-protocol.md). An extra quantum resource in the detectors can break that inequality. The two flags do not require the signal photon to have donated two energies.

## How to test the assumptions

Use a fixed herald gate and record neither, either or both for every launch. Monitor every local timestamp and miss before any comparison of pairs. The two planned tests use different devices.

1. After [independent local calibration](lamps-proof.md#reproduction-designs-and-possible-failures), at least 600 double reports in 8,192 plus launches challenges independent apparatus preparation under the stated tolerances. The common enable switch shows why that alone cannot identify entanglement.
2. Randomly interleave the four inputs equally in probability. Add one for a double on plus, subtract one for a double on any other input, otherwise add zero. At least 512 points in 16,384 trials challenges the separable apparatus model with trusted probes.

The [sample calculations](lamps-cost.csv) allow .003 adverse bias in each test and require additional calibration checks. A small two-photon component can swamp accidental coincidences. In the [ordinary counter example](lamps-counter.csv), changing from one photon to a source with 3% vacuum, 96% single and 1% double occupancy raises coincidences from about 8 to 2,507 per million at a 10 ns gate. Independently check the source, dead time, losses, afterpulses, timing and leaked settings. Neither comparison is established experimentally here.

**Decision.** Local silence provides a simple conditional reason for exclusion. Ordinary quantum mechanics supplies the whole argument. It leaves the one-excitation assumption doing crucial work. The next step is to check that premise with more than one arrangement of the same two lamps.
