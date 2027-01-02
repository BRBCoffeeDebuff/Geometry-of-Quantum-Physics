# What a perfect use of the energy would reveal

[Proof](onlyclock-proof.md) · [Checks](onlyclock-check.md) · [Literature and protocol](onlyclock-protocol.md)

Here “perfect” means getting the best possible score at a given mean energy. Even the best reader still makes errors. The question is whether many fundamentally different clocks could tie for that score.

In the ideal periodic problem the answer is surprisingly restrictive. Every optimal preparation uses the **same probabilities for the occupied energy levels**. Every optimal readout contains a continuous phase angle. Extra labels can be attached, but once that angle is known they tell us nothing more about the input time.

![Probabilities of occupied harmonics and the high-frequency oscillations fixed by the two ends of the arc](onlyclock.png)

Why would a discrete list of possible answers require a continuous reading? The list is revealed only after detection and can come at any rotation. Each reading has to work well for every orientation. On a disk, there is a cheapest way to arrange the likely angles next to one another and a cheapest way to fill in the wave phase. Exact efficiency leaves only a rotation of that pattern.

The two edges of the correct arc leave traces even in very high harmonics. They rule out gaps in the **differences** between occupied orders that could have hidden a biased readout. We need this extra argument. A sparse set of ordinary frequencies can indeed hide such a bias.

The conclusion concerns the preparation and probabilities that were actually tested. It cannot specify unused components of the device. And no finite measurement of a good score establishes exact optimality, as the [continuous counterexample](nearclock.md) shows.
