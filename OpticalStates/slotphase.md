# 48N · Can changing the delay phase expose hidden light?

[Plan](../RESEARCH_PLAN.md) · [Earlier common phase](manyalarm.md) · [Protocol](slotphase-protocol.md) · [Proof](slotphase-proof.md) · [Reproduction and proposed measurement](slotphase-check.md)

Three photons arrive together or in different time slots. An interferometer adds each piece of the pulse to a copy delayed by one slot. A counter watches one exit. What fraction of launches must reveal at least three photons there?

Think of drawing one arrow on each delayed piece of light. If all the arrows turn together, a preparation can arrange cancellations between different arrival patterns. Give each arrow its own random direction, chosen after preparation. An advantage survives even against a source that knows our design.

* With one phase for the whole pulse, the guarantee across all lengths is **3.125%**.
* With four independent choices per slot and all photons sharing one internal state, it reaches **12.5%**. Imagine sending all three in one slot. Each has an even chance at this exit. No arrangement can do worse.
* With unrestricted hidden labels, the guarantee is **6.25%**. Three adjacent slots and three correlated internal states attain it. The correlations let exchanging two times reverse a sign, even though the whole wave obeys boson symmetry. When two alternatives use the same times, the arrows cannot tell them apart.

![Worst alarm rates in four slots and at general order](slotphase.png)

The left plot fixes the pulse length. The right asks for one guarantee valid at every length of at least the photon number. A common phase fares better on short pulses than its guarantee over all lengths.

A detector must count through three and accept **all** exit times. Switching phases costs timing precision and may exchange energy with the drive. Neither a single yes/no click nor the average intensity measures this event. The calculation uses ordinary quantum counting. It explains how time geometry can expose a number already in the model. It leaves the origin of the number unit open.

**Next question.** Could two simple yes/no detectors certify how often exactly one photon entered?
