# The light that sets the phase

[One pulse](../ONE_PULSE.md) · [Previous guide](what-to-keep-between-readings.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Where does a detector get its idea of phase?** In an optical comparison it can come from a second light wave. That wave is part of the apparatus. Counting its photons changes both the predicted error rate and how much of the past the receiver must keep.

## One test, three predictions

Send a laser pulse with one of three equally spaced phases and half a photon on average. Deliver it in two equal portions. Ask the receiver to rule out one phase on every launch. It makes an error if it rules out the phase actually sent.

| Receiver | Wrong exclusions per million launches | What the number means |
|---|---:|---|
| Separate readings, classical communication and even an ideal reference | At least 2,237 | [Lower bound](pulsecut.md) |
| Ideal joint measurement with a coherent reference averaging 64 photons | 274 | [Exact model optimum, rounded](referenceprice.md) |
| Ideal joint measurement with a coherent reference averaging 256 photons | 17.5 | Same calculation |
| Ideal joint measurement with an unlimited phase standard | 0 | [Earlier idealization](onequbit.md) |

The [proposed test](referenceprice.md#what-changes-in-the-proposed-test) rejects separate readings if at most one error occurs in 2,992 independent trials. That includes missing reports as errors and allows a rate uncertainty of 20 per million. With 64 reference photons on average, even the best joint apparatus passes only about 78% of the time at the adverse calibration limit. With 256 the probability exceeds 99%. These are design calculations. No apparatus has been built here.

![How reference power affects the chance of a wrong exclusion and why many nonempty pulses still contribute errors](referenceprice.png)

## Why the best memory changed

With a reference of finite strength, the total number of photons varies. Imagine finding out only after the first two photons whether a third is coming. A measurement tailored for exactly two can spend phase information differently from one tailored for three. A receiver that has to be ready for both endings cannot always make either early choice.

The trick is to keep the coherent amplitudes for **three groups**. Sort the possible numbers of signal photons by the remainder after division by three. Numbers in the same group acquire the same phase factor when the sender changes the setting. Preserve the amplitudes of those groups until the next portion. Reading out which group occurred would destroy the phase relation. Ordinary data can keep track of how many photons arrived across both rails.

With a proportional split of the reference and signal, [three levels suffice](lastphoton.md#three-levels-really-work) for every ending in the ideal measurement model. When both rails are occupied and the dimmer carries at most about 14.4% of the total power, two levels cannot reach the exact optimum. This conclusion allows coherence between different early counts. It complements the [one-qubit construction](onequbit.md), which presupposed a fixed known subspace and unrestricted operations.

There is a catch worth keeping. At reference mean 64, the two rare totals used in the proof together occur less than once in $10^{23}$ launches on average. They can settle a mathematical question while telling us little about practical performance. A [separate six-input calibration](lastphoton.md#a-finite-diagnostic-with-a-bound-on-errors) deliberately arranges those endings. It tests a memory restriction under its own controlled preparations. We still need the cost of using a qubit on the **common** laser pulses.

## The end-to-end assessment

The [geometric time history](what-one-delay-fixes.md) assigns a continuous action by minimizing over interior extensions of a boundary wave. The three groups above follow from a threefold symmetry of phase. Both ideas compress a calculation. The second starts with a count distribution and quantum measurement probabilities. Neither supplies the physical reason why the first count should occur or why one action unit applies to every preparation.

A reference is a concrete resource, and one that the idealized picture had left out. The next decision is whether the third coherent level buys enough accuracy to matter at the proposed experimental tolerance. That comparison stays within conventional quantum mechanics.
