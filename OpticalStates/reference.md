# 39G · Can an unknown receiver recognize nonclassical light?

[Short guide](one-signal.md) · [Screen and design](reference-protocol.md) · [Derivation](reference-proof.md) · [Instrument and tests](reference-check.md)

**A laser and a blank can replace two hard calibrations.** Previously we needed to know how the receiver behaves with exactly one and exactly two photons. That could require a better source than the one being tested.

Take four equally large batches of trials, randomly interleaved. Keep misses. In one batch count receiver hits on the unknown light. In another count how often a separate instrument warns of three or more photons in that same preparation. Use the receiver again on laser pulses averaging one photon and on empty launches. Scramble the optical phase each time.

For every hundred launches in each batch start with the first count. Subtract the warnings, four fifths of the laser hits and all the empty hits. The result can be negative.

| Input | Expected score per hundred |
|---|---:|
| Any mixture of coherent pulses, with any one fixed receiver | At most 8.12, rounded |
| One photon with the [swept receiver](poisson.md) | 17.46 |
| Coherent light with the phase control deliberately removed and a phase-sensitive receiver | 44.31 |

![The sharp coherent-light limit is below the one-photon prediction. Ignoring the reference cost on bright pulses overestimates the limit.](reference.png)

Why does this work? A receiver that is unusually impressed by bright pulses pays for that behavior twice. On the unknown light those pulses set off the warning. On the reference light they sometimes give a hit that we have to subtract. Counting only the first cost gives a loose limit of 14.55. The [stronger calculation](reference-proof.md) includes both. An ordinary ideal detector that responds to every nonempty pulse reaches the bound when the unknown laser averages about 1.414 photons per launch.

This is a test for light outside the coherent-mixture class. Several states could pass it. The phase scramble, a stable receiver, the laser brightness and the bright warning are still trusted. We used quantum optics to supply the possible responses and predict the one-photon score. No observations have been collected. If an instrument already distinguishes exactly one photon, [use that directly](reference-check.md). Next ask whether two simple click records can dispense with both the references and the number monitor.
