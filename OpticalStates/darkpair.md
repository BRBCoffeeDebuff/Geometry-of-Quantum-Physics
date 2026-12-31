# 45O · A detector can be smooth and still leave a gap

[Plan](../RESEARCH_PLAN.md) · [Previous bound](softturn.md) · [Screen](darkpair-protocol.md) · [Derivation](darkpair-proof.md) · [Checks](darkpair-check.md)

Suppose each detector fires on 80% of launches when all the light is sent to it. Missing signals are allowed. Can two local lamps, given correlated instructions in advance and independent noise thereafter, keep from firing together?

**The answer changes with the kind of smoothness we assume.** Consider one instruction at a time. If the left response starts smoothly from exactly zero, it might become positive at some power and stay zero below it. A different mathematical assumption, real analyticity, requires the local power series to give the answer. Such a function that vanishes on a whole interval must vanish everywhere along the connected scan.

This means that if true doubles vanish throughout the scan, an analytic pair must disable at least one lamp on each instruction. Such pairs can imitate the two single-photon rates up to 50% efficiency. Above that, they cannot.

![The one-harmonic coincidence floors on the left. At right, one smooth pair at 80 percent efficiency with an interval when neither can fire.](darkpair.png)

The right panel shows the escape. Pick one of six paired instructions at random. Each lamp turns on gradually, but only when its share is large enough. The two curves **never overlap**. Separate private noises decide what happens on the slopes. The dashed lines show the average over all six instructions. They give precisely the expected one-photon rates at 80% efficiency, including when light is diverted to a dump. The number of common instructions needed by this construction grows as efficiency approaches one.

## An experiment cannot certify an exact zero

For a restricted response containing only a constant and the first sine and cosine, four phase settings suffice. Measure each counter at its brightest and darkest settings. Then measure doubles at the two balanced settings. At 80% bright calibration the average double rate has to be at least 9%. If the opposite ports are also dark, the lower bound increases to 15%. An [example with imperfect counters](darkpair-check.md) can challenge this response class in 2,000 launches.

A waveform or a **mean rate** that looks sinusoidal does not justify this restriction on every hidden response. At degree 64 a constructed analytic imitation gives the same single rates with only about .0045% doubles at balance. Without a bound on complexity, the analytic impossibility for an exact zero has no uniform experimental margin.

Ordinary single-photon optics predicts no genuine doubles simply because one excitation cannot enter two ideal counters. None of the local imitations explains what would supply a fixed amount of action at a lamp that received only part of the wave.
