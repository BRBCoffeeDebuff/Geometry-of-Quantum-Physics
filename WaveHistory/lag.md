# 27D · How many clock readings describe a pulse?

[Record](README.md) · [Before calculating](lag-protocol.md) · [Proof and settings](lag-proof.md) · [Independent checks](lag-test.md)

Send a pulse that can occupy four successive time slots into a guide. At each stage a splitter gives one polarization extra travel time and lets the other go straight through. We can change which polarization is slowed. Allow up to three extra time steps in all. Close both output paths on the same clock.

Suppose each setting tells us just **the average arrival time** over repeated launches. How many settings are enough to predict this average for every guide in the family?

**Sixteen suffice. With arbitrary mixtures, fifteen cannot work in general.** The full state on four time slots and two polarizations would take 63 real parameters. There is a smaller exact description for this question. It does not tell us which slot will fire on a particular launch.

![Which slots can meet, how the count of necessary means grows and two output distributions with the same center](lag.png)

## Try it with two flashes

Put half the wave in horizontal polarization at time 0 and the other half in vertical polarization at time 1. Compare equal and opposite signs for the second amplitude. A clock sees the same two arrivals. A polarization test at either instant sees the same direction.

Delay the horizontal part by one step. Both parts now meet at time 1. Equal signs make the diagonal sum. Opposite signs make the diagonal difference. Delay only the sum by one more step. The first input now arrives at time **2**, the other at time **1**. A mixture with no phase relation gives a mean of **1.5**. [Calculated outputs](lag-pairs.csv).

This example explains the counting rule. One needs a step left at the end to turn a change of polarization into a change of time. With three extra steps in all we can compare slots one or two places apart. A gap of three can be closed only at the very end, too late to shift the average. Counting all final polarizations matters here.

## Where the sixteen come from

| What we need | Number of mean readings |
|---|---:|
| The starting average | 1 |
| Three components of the overall polarization | 3 |
| Three phase comparisons, each with two real parts, across a one-slot gap | 6 |
| The same comparisons across two slots | 6 |
| **Total** | **16** |

Each comparison adds up contributions from every pair with the same gap. This works because the apparatus acts the same way on each time slot. The [settings](lag-proof.md#measuring-the-list) require at most two delay sections per reading. A mean is an exact expectation in the theorem. Estimating it may need many launches.

On a simulated mixed input the sixteen measurements predicted **2.832 slots** for a separate sequence of three delays about different axes. The independent run gave **2.838**. The 99% uncertainty radius on their difference was 0.129 slots with the stated bias budget. The exact mean was 2.843. This checks the procedure for one sequence. It does not certify the same precision for all possible guides.

## What even unlimited mean readings can miss

Return to two slots. This time the two flashes have the same polarization within each launch. Use horizontal for half the launches and vertical for the rest. Prepare a second ensemble by reversing the sign of the later flash. Both ensembles have zero average polarization and every polarization-sensitive phase comparison cancels.

No sequence of the permitted delays can distinguish their means. Yet using three successive delays, horizontal, diagonal, then horizontal, the chances of arrival in the middle slot are **12.5% and 62.5%**. Both means are 2. The [full histograms](lag-shapes.csv) are on the right of the figure. This is a failure of a stronger hypothesis that a state sufficient for all means could also predict every timestamp.

## What geometry achieved

In ordinary wave optics we shift the two-component amplitudes and add the output powers. In quantum mechanics the same computation gives the time probabilities for one excitation. For one known pulse and one guide these are the shorter calculations. For many guides the geometry identifies precisely the phase comparisons a mean clock can see. In our example it cuts the unknown real coordinates from 63 to 16, assuming identical operations across slots, lossless delays and no access to the individual output labels in the statistic. It imports coherence, linear wave transformations and squared magnitudes. It does not explain why one event is observed, why action comes in fixed units, or why light should minimize travel time.
