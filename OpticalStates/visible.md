# 40V · Can both counters see the split?

[Octave example](octaves.md) · [Prior work](visible-protocol.md) · [Proof](visible-proof.md) · [Testing the prediction](visible-check.md)

One vibration enters a junction. Suppose it emerges as several. The earlier calculation left a loophole. Almost all the energy might have gone to one vibration, leaving the others too faint in energy to register. Counting them with a perfect instrument would tell us little about a real counter.

**In this particular model at least 66.77% of launches have two or more vibrations above a specified frequency cutoff.** Give two counters 80% efficiency in the accepted band and split the output equally between them. The resulting lower bound on both counters firing is **21.36% of all launches**. A device preserving the single incoming excitation predicts zero under the same ideal conditions. Both predictions use quantum field theory.

![The spectrum of converted energy at two inputs and the guaranteed fraction of launches giving multiple visible excitations as the threshold rises.](visible.png)

## How to count without seeing every vibration

Imagine dividing a fixed sum among recipients. If only one receives a visible amount, either that person got nearly everything, or the amount missing from the ledger must be substantial. We can bound both possibilities.

* For the input band near one reference frequency, the instrument ignores frequencies below 2% of the reference. The theory limits the **mean energy** missed to less than 4.97% of the total. A direct numerical calculation at the band center gives about 0.49%.
* An outgoing vibration carrying almost the entire total is also constrained. Once we exclude the possibility that no conversion happened, there are very few ways to give nearly everything to one vibration.

The calculation uses a circle. At fixed total, place one point on it for each way of dividing that total between the particle and hole of [40U](octaves.md). The mean squared chord joining points a given distance apart on the share axis determines how much converted energy appears at that frequency. Small separations give the part the instrument misses.

## What one trial would tell us

Send one excitation, direct the output through a balanced splitter with vacuum in its other port and ask whether **both** receivers fired in the same trial. Keep launches where neither did. With two visible excitations, the probability of different ports is one half. The probability that both register in that case is at least $0.8^2$. Multiplying these by the conservative two-excitation fraction gives the bound above.

These are counts in a model with a calibrated band, loss law and adequate collection time. A limited time window still needs its own error estimate. A source emitting several excitations, detector cross-talk or other energy inputs can imitate coincidences. Even a positive result would test a junction and readout, leaving the origin of the action scale and the appearance of a single stable record open.
