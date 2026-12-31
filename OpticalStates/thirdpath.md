# 44I · A third path fixes the size of the step

[Plan](../RESEARCH_PLAN.md) · [Prior work](thirdpath-protocol.md) · [Proof](thirdpath-proof.md) · [Tests](thirdpath-check.md)

Suppose a pulse carries three units of action in our external meter. With two outputs the following uneven set of readings still adds up correctly in pairs.

| Clock label | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Actual amount | 0 | .6 | 2.4 | 3 |

Everything can go one way, or .6 can go left while 2.4 goes right. The [two-path phase comparison](sameblank.md) alone allows these numbers. It took a separate assumption about the average amount to rule them out.

**Add a third path.** Now the labels can come out as $(1,1,1)$. That would pay only 1.8. Where did the other 1.2 go?

The hard part is establishing that the three equal labels really must occur. Our [argument](thirdpath-proof.md) uses the same physical hypothesis as before, extended to turns of all three phases together. The probability of returning the entire pulse to the starting port depends only on the wave fraction displaced. We also require that averaging clock hands from the measured amounts and squaring the resulting length gives that probability. Both conditions concern separate experiments. Neither follows from conservation alone.

For an equal three-way splitter the conditions force the probability of $(1,1,1)$ to be $6/27$. More generally every way of dividing the labels must occur. Compare two possible records that differ by joining a single unit to one pile. Conservation says the new pile grows by exactly the amount that disappeared from the other pile. This makes every step the same size. No average splitting rule is required.

![Identical single-port histograms and different joint phase responses](thirdpath.png)

## How an incomplete experiment could fool us

We changed the probabilities of the six ways of assigning two units to one port, one unit to a second and nothing to the third. Every separate histogram stayed fixed. Yet the clock calculation predicted a full return one time in three at phase angles 0°, 120° and 240°. The ordinary wave components cancel at that setting and the conventional quantum return probability is zero.

The altered table is a mathematical control. The phase comparison eliminates it. This is a conditional explanation of a familiar quantum result for one occupied input. Conventional quantum mechanics gives the same answer by expanding a power of a sum. The physical origin of the phase rule, the existence of fixed-total preparations and the absolute size of the unit are still unresolved.
