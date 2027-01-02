# Three readings can mean two different measurements

[Proof](anglebins-proof.md) · [Checks](anglebins-check.md) · [Literature and protocol](anglebins-protocol.md)

Suppose a detector can save one of three symbols before it hears which two opposite times were possible. One natural design reads a continuous phase and reports which third of the dial it fell in. Another interferes the waves directly to decide which symbol to save.

At a mean excitation of one half, the best version of the first design has about **17.23%** error. A direct detector with three outputs and the same energy budget achieves **11.02%**. Even holding the first design's input wave fixed, changing only the measurement can improve it.

![A direct three-symbol readout separates from binning a phase even with equal memory and energy](anglebins.png)

The distinction comes from when phase information is discarded. Once one angle is on file, the best way to summarize it is to use three equal bins. Inside a coherent detector the amplitudes assigned to different bins can still be mixed. The extra freedom improves the decision before a record becomes permanent.

This rules out one simplification of how the readout works. The standard quantum calculation already allows both devices. So does a classical wave calculation if each trial samples one output with probability given by its normalized intensity.
