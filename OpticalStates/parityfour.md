# 48Q · The fourth photon changes what a clock can tell us

[The two time groups](paritytime.md) · [Protocol](parityfour-protocol.md) · [Derivation](parityfour-proof.md) · [Reproduction](parityfour-check.md)

A pulse can reach an exit at odd or even times. Suppose we save both counts. No disagreements are lost to detector noise. We can repeat the experiment at any setting of the phases in the delay line.

**Through three photons, this is enough to learn the entire distribution of the incoming number. At four it can fail exactly.**

![Different input histograms and identical probabilities for all combinations of even and odd counts](parityfour.png)

The two sources use three input times. All photons share one internal state. Source A never emits just one photon. Source B does on **12 out of 59** launches on average. Yet the right panel is the same for both, including the chance of seeing nothing at all. Changing the phase or reducing efficiency independently in the two groups preserves equality.

Here is why three is special. Counting triples made from two even arrivals and an odd one overweights some paths that interfere. A count of triples entirely in even slots carries three copies of the same error. Subtraction removes it. At four arrivals two independent exchanges can occur. The data have a precise ambiguity. The [proof](parityfour-proof.md) gives the biggest possible discrepancy for a single internal state, a four-photon cap and access to every link phase. It grows from 20.34 percentage points at three time slots to 21.82 at seven, then stops growing.

**A small change in the clock breaks this example.** Keep a flag for a hit in the very first slot. At 90% efficiency the two sources give about 4.32% and 9.53%. This separates these particular preparations. It does not certify every source that could have produced the histogram.

Coarsening time can lose information even with ideal equipment and complete statistics. The geometric method tells us what the record forgets. It assumes both the occupation ladder and the counting law of ordinary quantum optics.
