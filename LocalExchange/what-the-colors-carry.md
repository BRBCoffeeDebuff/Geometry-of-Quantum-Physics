# What the colors carry

[One pulse](../ONE_PULSE.md) · [Previous guide](move-one-counter.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**If a pulse delivers the same energy every time, could the colors inside it be different?** Yes. One share at twice a reference frequency delivers the same energy as two half shares at one and three times that frequency. A meter that adds all the energy cannot tell them apart.

Try a delay. Combine a direct wave with a weaker copy that arrives half a reference cycle later. At the middle color this is a whole cycle, so the copies reinforce each other. At the outer colors it is an odd number of half cycles, so they partially cancel.

Watch the exit where the missing light goes. On trials when that exit is quiet, read the total energy at the other exit. Also count and keep all the failed trials. With an independently calibrated rule for when an exit is quiet, the same two energy histograms before the delay can give **1.929 and 1.700** on average after it.

![The ordinary energy comparison misses the difference and the delayed paths reveal it.](oneenergymean.png)

### Three different questions about a unit

| Question | What we found | What is still supplied |
|---|---|---|
| [Can a source prepare an identical independent half?](pulsezeros.md) | One turn of a curve computed from an energy histogram can exclude every such subdivision. Even a continuous histogram can pass this test. | Independent addition and an ordering assumption are needed to obtain a whole ladder of preparation sizes. |
| [Does a ladder apply to other colors?](carrysizes.md) | Repeated interference can take any spectrum arbitrarily close to another with the same available frequencies in the measure-theoretic sense. | A successful branch must retain its action label and the family must admit limits. That branch can be very rare. |
| [Does action come in whole amounts on each trial?](oneenergymean.md) | A single energy average at each of many filters can force a fixed total and integer amounts in every color bin. The total was allowed to fluctuate. | A common spectral description, an independently calibrated rule for silence and a finite positive band with at least two colors. |

These are separate conditional results. The last one does not require the first two as physical premises.

### The shortest picture of the proof

Imagine that each pulse has a hidden total amount. A gray filter reduces the chance of seeing a quiet exit more strongly for larger amounts. If the mean energy on the successful trials stays the same for every gray setting, each possible total must give that same mean. A color filter can then push the mean toward either edge of the band. A total that is too large fails at the low edge. One that is too small fails at the high edge. That leaves one possible total.

The remaining calculation uses how the mean changes as the filtering varies. It recovers a probability law identical to drawing a whole number of colors independently from the input spectrum. This is the ordinary prediction for a fixed number of photons all in the same mode. Classical random packets with the unit supplied in advance can also agree.

### Which geometry helped?

On the [auxiliary half-plane](../OutcomeGeometry/delays-proof.md) the least gradient energy continuation of the integrated wave has a simple depth dependence. Higher frequencies fade faster. This gives a useful curve computed from boundary data. But the [two-unit counterexample](oneenergymean-pair.csv) agrees at **every depth**, even though the individual amounts differ. Physical interference between two paths supplies a different comparison.

This establishes no extra travel direction for light. The minimum on the auxiliary surface does not choose an individual outcome. The quiet response contains the action scale. Deriving that response, understanding how one record persists and connecting the construction to matter remain open. The calculations and proposed measurements are all within conventional physics.
