# 34V · What survives a readable record?

[Research record](README.md) · [Prior work and fixed comparison](marks-protocol.md) · [Mathematical argument](marks-proof.md)

An eight-element memory can [store two tones and pass them on](array.md). Suppose a second device keeps a record while the tones are inside. What could a reader learn from it without spoiling the transfer?

**It matters what the record distinguishes.** In this model, checking total energy leaves the probability of recovering the intended pair at 98.17%. Keeping a readable list of which two elements held the tones cuts it to 3.51%. Labeling each of those sites with its tone cuts recovery again to 1.75%. Every attempt is counted.

## Why those numbers?

The two tones can land on any of 28 pairs of sites. Each pair has two ways to arrange the low and high tones. There are 56 alternatives in the calculation. For the transfer to succeed reliably their amplitudes must add together.

* On all 56 alternatives the bank holds four units of energy. Its energy report can be identical across them. An incomplete transfer might give a different report, but it could never yield the desired endpoint in this setup.
* A perfect record of the occupied sites lets only the two arrangements within each pair add together. This costs a factor of 28.
* An exact location for each tone separates all 56 alternatives. This costs a factor of 56.

The result assumes a fixed receiver that does not use the report to correct its motion. The record may stay sealed in another device throughout. The physics is the same whether someone reads it or leaves it alone.

![Exact recovery for five ways to mark the memory and the sharp upper limit when the reader can make two different kinds of guesses.](marks.png)

## How about an incomplete record?

Suppose an independent calibration shows at least 80% accuracy at identifying the two sites and at least 60% at identifying both tones in their correct places. The [joint bound](marks-proof.md) gives at most **35.63%** exact recovery for the same marker on the working memory. This holds even if the two scores require different measurements. The bound is attainable in the model.

Two reports can tell quite different stories. Give each a half chance of leaving a complete record and otherwise leave the same blank. If both fail together, recovery is 49.96%. If they fail independently, recovery is only 25.86%. The resulting records look equally good when examined separately. The second reader matters most when it can fill the gaps in the first reader's information.

## A failure of the reverse inference

Give the two possible tone assignments on each site pair opposite signs. Store no information anywhere. The final amplitudes cancel exactly. **Even zero recovery cannot establish that a readable record exists.** Conversely, if one assignment carries almost all the weight, a detailed record can leave recovery high. The equal sharing of amplitudes needs checking independently.

## What an instrument would test

Use the eight-element apparatus with at most one excitation per element. Pause the interaction. Couple a separate memory either to the occupied set or to the full tone assignment, without changing the occupations or injecting uncontrolled phases. Leave that memory inaccessible during the second exchange. Read the final pair, source vacuum and empty intermediate bank together. Calibrate the record on known assignments, including swapped tones. Verify that unresolved assignments within the same group retain their coherence, that the unmarked transfer is stable, and that losses, dark events, incomplete reset, state preparation and readout fit the total bias allowance.

The [fixed design](marks-test.csv) uses 50,305 independent attempts per configuration at .002 absolute probability bias and .01 one-sided risk per law. Reject the site-only prediction if the entire possible recovery interval is below .02629669. Reject the full-assignment prediction if the interval is above it, using the unrounded midpoint for both. Apply each rejection rule to its own configuration. Carry missing results as an interval over all attempted launches. These are tests of two specific calibrated devices. Other markers are controls.

Classical interference explains why signed amplitudes can reinforce or cancel. The calculations for an entangled register, an exact pair input and a final success probability assume quantum measurement. No part of this argument selects an individual assignment. It bounds what an external record could say. Keeping that distinction is essential if the eventual aim is to explain the existence of one detector outcome.

[Rates](marks-data.csv) · [Numerical checks](marks-grid.csv) · [Proof](marks-proof.md) · [Simulation](marks.py)
