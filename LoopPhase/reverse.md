# 29K · Reversing a wave, checking a payment

[Research record](README.md) · [Sources and frozen test](reverse-protocol.md) · [Proof](reverse-proof.md) · [Solver](reverse.py)

Suppose light from six arrival times reaches a recording surface. Can we use a single forward run of an unknown device to reproduce its action in reverse? A counter tells us if the attempt succeeded. If we need only a probability for each arrival time, a classical comparison of labels can suffice. If two arrival times can interfere, the same comparison can erase the very phase we hoped to recover.

**For disjoint groups the largest coherent group sets the cost.** Suppose there are n bins and at most k bins within any one group. We want a single circuit that works for every possible forward device, with the same overall scaling. On a simple transparent wire the best such circuit succeeds once in $nk$ launches on average. This assumes a fresh identically prepared input for each attempt. Even the successful branch can have a different probability on a different device. A known wire by itself needs just one use.

![Groups of coherent arrival bins and mean number of launches per success on a transparent wire](reverse.png)

The last two triples can be replaced by a triple, a pair and a single without affecting the cost. Two *different* triples that overlap raise a separate question. The proof here assumes a partition known ahead of time. These are groups of possible amplitudes on a recording surface. Their separation is unrelated to the physical distance light travels.

## A detector test can be much simpler

In [29I](exchange.md) a receiver reported gaining one unit even when it gained only three quarters. Suppose the observer can now measure the final energy and the report together. A receiver that ends with less than one unit could never have gained one from a nonnegative initial energy. **Look for that one contradiction.** No backward runs, initial energy measurement, or model of how the memory is erased are needed for this test.

* Prepare a uniform mixture of the 48 source and receiver states. At full contact, the specified diversion produces two such outcomes per 48 launches on average. A perfect meter gives zero. The other two wrong directions are missed. With an absolute rate uncertainty of .001, the [binomial design](reverse-cost.csv) needs **115 independent launches**. Reject the whole device for **two or more** contradictions. Worst-case size .00609 or less, power at least .9503 for the specified diversion.
* Calibrate the energy zero, the unit, pointer confusion, spectrum and preparation independently. A threshold of .875 separates .75 from 1 in this exact device family, with a margin of .125 on either side. A different spectrum needs its own bound. Count every trial. Treat uncertain readouts against rejection and include the loss of power in the .001 budget. A null result only challenges a diversion this large with this contact. This is a design calculation, without experimental data.
* [29J](memory.md) is a direct counterexample to generalizing this shortcut. The moving device reports zero change during every exchange. Every final energy could have been the initial one. The contradiction rate is zero though the uniform launch error is 1/9.

There is also a general way to estimate the **same thermal score** as reversal. Prepare a uniform mixture, run forward and weight each observed final energy and report by a specified number. Combine that average with the original thermal means. This reproduces the earlier gaps .018358 and .089640. It requires joint final readings and the same instrument under each preparation. It does not recover a phase or a backward history. This is the [established efficacy construction](reverse-protocol.md) with a payment-dependent weight.

## What is simpler?

For the specific receiver example, retaining one extra joint reading reduces the design from [2,018 reverse launches](exchange-label.csv) to 115 forward launches. The apparatus requirements differ. For a general test the forward weight can approach 48 at one setting, so small calibration errors can be expensive. For coherent wave reversal, a classical list of thermal probabilities misses off-diagonal terms. A calibrated device can be much cheaper to reproduce, but building the response one hopes to verify into the simulator makes agreement circular.

The calculations use ordinary quantum operations, including their probabilities, and yield no new action scale. The physical choice of a single result remains open. [Technical derivation](reverse-proof.md) · [Tests](reverse-data.csv) · [Coherence failure](reverse-broken.csv) · [External references](reverse-reference.csv) · [Forward estimates](reverse-thermal.csv) · [Plot source](reverse_plot.py)
