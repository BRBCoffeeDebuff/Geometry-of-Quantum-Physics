# 45A · Can a path test tell us how a detector responds to phase?

Imagine blocking some paths in an interferometer and counting a particular detector event on **every launch**. First open one path at a time, then every pair. If those readings correctly predict every larger group, we say that there is no higher-order path interference.

Can we conclude that the detector's fringe turns once when the phase dial turns once?

**No.** Here are two complete sets of readings that pass the path test. One oscillates three times as fast. A path test counts how many different alternatives must be open together. It leaves open how fast each pair responds to a phase shift.

![The same path order admits different phase harmonics. High phase multiples can nearly evade a fixed replacement test.](fourcopies.png)

## Replace one contribution with four

Draw an arrow of length one. Now draw four arrows of that same length, two tilted upward and two downward. Choose the tilt so that each arrow points one quarter of the way forward. Their sideways parts cancel, leaving the original arrow. A phase-sensitive meter can check this equality independently.

Add a reference arm. Ordinary wave addition says that substituting the four contributions leaves the selected port unchanged. For our particular splitter and a single incident excitation the ordinary ideal chance is **25%**. The triple-phase model gives **1.5625%** with all four, even though its aligned one-arm result was also 25%.

If the detector's interference with the reference is unchanged by this replacement **for every common angle**, and the copies behave identically in separate pair tests, only the ordinary first harmonic survives. This is an additional physical assumption about what a detector can distinguish. In the example we can perform the substitution because the original contribution is weak. We cannot copy a full-strength beam four times without paying for it.

The graph on the right shows why a finite test still needs care. A wildly oscillating rule can pass the replacement almost perfectly while giving wrong predictions elsewhere. This is a failure of inference. There is no evidence of such behavior in a photon detector.

[Proof](fourcopies-proof.md) · [Instrument and data](fourcopies-check.md) · [Prior work](fourcopies-protocol.md) · [Plan](../RESEARCH_PLAN.md)
