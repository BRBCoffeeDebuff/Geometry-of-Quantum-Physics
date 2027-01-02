# What a little loss reveals

[One pulse](../ONE_PULSE.md) · [Previous guide](before-the-light-stops.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Imagine a lamp that lights when it receives three eighths of a pulse, but would stay quiet at four eighths. Could we catch it doing that?**

We cannot try both settings on one pulse. We can send three eighths to this lamp and four eighths to its partner. Let the last eighth go into a dump. If the lamps always give opposite answers when all the light reaches them, the partner would light on four eighths. Now both light together. A detector model that could hide its reversal on every full split has given itself away.

This argument has a price. The lamps must answer from their own local signals and information available before we choose the setting. A lamp that can tell which partner signal we selected need not answer the same way. A calculation that compares all the arms at once also has more information than these lamps.

## The three outcomes on a line

Draw a line of length one. Mark off the first three eighths from the left and the last four eighths from the right. The uncovered interval is one eighth long. Drop a uniformly random point on the line.

| Position | Record | Probability |
|---|---|---:|
| First interval | First lamp alone | 3/8 |
| Gap | Neither | 1/8 |
| Last interval | Second lamp alone | 4/8 |

In ordinary quantum optics one photon goes through a passive splitter with three squared amplitudes 3/8, 1/8 and 4/8. The Born rule immediately gives this table. The line makes the meaning of a repeated local input easy to see. The remarkable restriction is that [testing adjacent gaps](missingstep.md) forces **every** local list of ideal answers on that grid to use the same ordering, up to zero-probability exceptions. A common random point is a known construction. The argument also explains when the observed tables force it.

On eight equal steps, nine full splits and six losses suffice. No more than one eighth need be diverted at a time. Skipping any one of the six lets a reversed pair through. The exact ideal statistics require three bits of discrete shared information for this model. The probability law of the point still comes from the desired outcome rates.

## How much can stay hidden?

![A narrow band of reversed answers and the disagreement that a random loss test can bound](hiddenreversal.png)

With continuously adjustable settings, an instrument that cannot divert less than a fixed fraction can miss reversals on **every** hidden list. [The construction](hiddenreversal.md) preserves all the one-photon probabilities it can check. Choose the loss differently to get a useful guarantee.

Pick two marks independently and uniformly along the line. Leave the gap between them unobserved. In another set of launches pick one mark and leave no gap. If no-gap trials average one click and gap trials give both clicks on just one launch in ten thousand, then any model meeting the local assumptions must agree with a common cutoff on at least 99% of answers averaged over lamps, instructions and uniform local fractions. This is an ideal population example. The finite-sample rule allows for errors and misses. An exceptional range of settings could still behave very differently.

## Which measurements tell us more?

A click tells us which counter responded. Measuring deposited heat asks a different question. The smallest useful experiment depends on which calibration we trust.

| What we can establish independently | What to compare | What can defeat the comparison |
|---|---|---|
| Same local signal under different loss choices | [Full splits and adjacent losses](missingstep.md), or [two randomized families](hiddenreversal.md) | A local timing or phase tag that reveals the choice |
| A single input, empty auxiliary input and independent steady counters | [Ordinary anticorrelation](tradeplaces.md) between the two outputs | Shared sensitivity fluctuations |
| Two unrestricted inputs with a known mixer | [Dim one arm](onefilter.md) with matched responses or [exchange the dimmer](tradeplaces.md) with distinct steady responses | Coordinated random thresholds can copy all two-counter ideal single-photon records |
| Three actual energy readings up to a cap, over two settings | [Separate arms or subtract them](dimexit.md) | A counter that discards part of the energy can imitate a quiet exit |
| Irreversible uptake and a complete energy ledger | [An early stop with an interference check](earlyfringe.md) and [bounded instruments](meterlimits.md) | An undersized meter or overlooked escape route |

For the energy comparison the geometry is particularly short. Two waves with amplitude lengths .9 and .1 leave at least .8 before normalizing their difference. So at least .32 energy units must reach the difference port. Standard quantum optics can give a whole deposit in one direct arm and a completely dark difference port when the settings are chosen on separate launches. Detecting that distinction would challenge the joint classical field and instrument model. A logic pulse from a biased avalanche detector does not establish what energy came from the light.

## What this does for the end-to-end explanation

* **Selection.** Two local fractions, one prior random coordinate and the requirement of identical repeated inputs give an intuitive explanation of this limited table. Conventional optics uses one normalized three-output column, two independent probabilities after ignoring phases, and one excitation. Neither calculation predicts the preparation or its calibrated gains. We have a simpler picture of the ordering, with no general reduction in physical assumptions.
* **Amount.** The interval construction presumes binary answers. The [earlier energy account](conefill.md) shows what local stores would have to supply for a full payment. No observation here fixes a universal action scale. The next useful comparison is whether the **same** variable could control the answer and the stored energy when the calibration is imperfect.
* **Time and holography.** The line is a coordinate for a probability assignment. The delay in the interference check physically aligns two temporal modes. Neither requires light to travel a shorter path in an extra time direction. A proposed boundary description must at least preserve distinguishable local inputs and the available energy. These calculations have established no physical necessity for such an encoding. A distance between wave histories alone has yet to predict the stored amount.
* **Evidence.** These are conditional theorems, counterexamples and reproducible forecasts. There are no new laboratory records or predictions in conflict with ordinary quantum mechanics.
