# 35E · Getting the right wave statistics without a readable wave

[Sources and design](weak-protocol.md) · [Derivation](weak-proof.md) · [Previous phase test](scan.md)

**Put exactly 64 photons in a mode. Let each photon have one chance in 256 of going into a second, empty mode.** The diverted light has a quarter photon on average. Its photon counts are almost indistinguishable from those of coherent light with the same mean. This is a quantum beam splitter. The language of independent chances describes the counts.

Let one of three paths choose the phase of this small diverted part, one third of a turn apart. A fourth path leaves everything in the original mode. Nobody looks at the light yet. Interfere pairs of the original paths as in [the four-path test](silence.md). The mean plus reading is **75.767%**, already close to the ideal coherent result **75.753%**. Start with more photons and divert a smaller fraction at the same mean. The discrepancy tends to zero.

Now try to tell two of the outer paths apart from **only the diverted light**. With exactly 64 photons initially, even the best possible reader is correct only **50%** of the time. With a phase-locked coherent input of the same mean, a simple sign test is correct **80.68%** of the time.

![Convergence of the path overlaps with incident number and the different quadrature distributions available from the small tap. A shared brightness fluctuation prevents convergence.](weak.png)

## Where did the phase go?

If one photon went into the tap, 63 stayed behind. If two went in, 62 stayed behind. Those are perfectly distinguishable states of the retained beam. Ignoring that beam removes interference between different photon numbers in the tap. For a fixed number in the tap, changing its phase rotates the whole state by one common angle, which no measurement on it alone can detect. The phase survives in **relations between the two beams**. With both available the best binary reader at 64 photons can reach 86.34% accuracy.

A coherent input behaves differently. The splitter sends out two separate coherent states. The small beam can be compared against a reference on its own. Forget the initial phase relative to that reference and the advantage disappears, even though the number law and the unobserved path evolution stay unchanged.

## What the limit assumes

The same path geometry emerges with independent inputs averaging one photon apiece. Tie all their brightness fluctuations together and it can fail. In the simulated control, every input has either zero or two photons according to the same hidden bit. Its average is still one. The overlap error remains finite. The [proof](weak-proof.md) explains which concentration property makes the difference.

The limiting procedure spends more and more incident energy to divert a fixed small mean. It already uses photons, an absolute action calibration, a controlled beam splitter and the quantum rules for composing amplitudes. It offers a way to obtain the coherent *overlap* without assuming a coherent source. It cannot derive a universal photon unit or put one particular record into the world.

## Instrument

Randomize two definite outer labels equally and hide them from the reader. Take only the tap. Mix it with a strong oscillator aligned with the difference of the two coherent amplitudes. Guess by the sign of the detector difference, assigning exact ties by a fair coin. Compare a number source with a calibrated coherent source. Keep the oscillator present in both cases, with no path information or access to the retained mode. The ideal continuous reading assumes the strong-reference limit. Independently bound finite-reference bias, losses, amplitude and phase drift, mode mismatch, number impurity and any unintended reference leakage. An exact 64-photon preparation is demanding.

Use [225 independent attempts per source](weak-test.csv) at absolute difference bias at most .01 and directional error .01 per law. Reject equal accuracy if the smallest possible coherent advantage exceeds .153381. Reject the specified contrast if the largest falls below the unrounded midpoint. Use the table value and include all ambiguous, unready or lost attempts. No experimental counts are claimed. A hidden source-phase flag would change the experiment. Next check the effect of giving the reader some of the retained light.
