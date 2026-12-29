# 36E · One wave can test a whole family of phase shifters

[Theorem and derivation](phase-proof.md) · [Experiment and calculations](phase-check.md) · [Prior results](phase-protocol.md) · [Plan](../RESEARCH_PLAN.md)

Here is a place where the proposed geometry of time histories earns its keep. Put a known wave through each of two devices. Record the difference between the outgoing waves over one period. **A single distance calculated from that difference limits how differently the devices can act on any signal of bounded mean energy.** The other signal can even be entangled with a separate system.

The scope matters. The devices must be stationary, linear and lossless, changing the phase of each frequency without redistributing power. A device that recognizes an entire pattern of occupations, as in the [preceding counterexample](boundary.md), can be much harder to test.

## Turn the difference into a surface

Accumulate the wave difference in time. Draw this accumulated curve on the edge of a sheet. Ask for the smoothest extension into the sheet, minimizing the total squared slope. High harmonics fade into the interior more quickly. The minimum is exactly the [action of the wave difference](../ActionScale/boundary.md). The depth in the drawing measures smoothing. Light need not travel into that depth.

![On the left the twelfth harmonic of a difference wave fades with smoothing depth. On the right targeted changes approach the limit calculated from one match rate.](phase.png)

We have to choose the test wave carefully. Leave a frequency out entirely and a phase reversal there is invisible. Send too little light at high frequencies and a dangerous change can be difficult to see. An effective design divides the available **energy** among harmonics in proportion to $1/j^{1.5}$, where $j$ is the harmonic number.

## How to read the number

In the ideal coherent-light test subtract the original output and look for any light left over. Use one fundamental unit of mean energy in the test wave. Suppose the two devices differ by a sign on harmonic 12 alone. The match fails on only **0.306%** of launches. For any signal of mean energy at most one, our formula puts an upper bound of **57.74 percentage points** on the change in any event probability.

Is that upper bound needlessly pessimistic? Prepare mostly vacuum with a small coherent alternative of one excitation at harmonic 12. This is a superposition of two number levels. Its mean energy is also one. A balanced analyzer now sees **55.28 percentage points** of change. At still higher harmonics the fraction of the bound reached approaches one. A phase-insensitive record of the separate harmonic powers would miss the change entirely.

## What the geometry explains

The bound works because a linear phase device has to reuse the same phase every time a given harmonic enters the calculation. One wave tests all those phases at once. A direct quantum calculation using number amplitudes is needed to prove how large the effect on an arbitrary state can be. Once proved, the geometric rule avoids searching over all those states. It makes the comparison simpler.

We supplied the spectral phases, the quantum rule for their action on many excitations, a source with a known action scale and a calibrated readout. The sheet minimum is a measure of **difference between histories**. It does not cause light to choose a shortest route or cause one particular detector to fire. The calculated probabilities agree with standard quantum optics.
