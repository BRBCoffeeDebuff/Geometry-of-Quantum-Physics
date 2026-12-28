# 29O · Two independent readers on a clock

[Record](README.md) · [Mathematical proof](independent-proof.md) · [Precedents and comparison](independent-protocol.md) · [Check the numbers](independent.py)

Imagine two people looking at displays that report when a pulse arrived. They could both see copies of a single blurred mark. Or there could be two fresh markings, each with its own error. Which arrangement lets them tell the time more accurately while preserving the interference of the returning wave?

**The shared mark wins.** Under ordinary quantum measurement rules the difference can be calculated exactly, even when a detector reads some times more accurately than others.

![Accuracy against error for eight slots, with the tradeoff between two independent observers at one percent neighboring error.](independent.png)

## The size of the effect

Send an equal superposition of neighboring time slots in a periodic array. Recombine at the original phase, repeating at all positions on the clock. On average 1% goes to the wrong port, counting light diverted away from both ports as half an error. How well could two observers guess a uniformly chosen single arrival in separate, interleaved trials?

| Slots | Blind guess | Best independent mean | Best copied mean |
|---:|---:|---:|---:|
| 8 | 12.50% | 21.53% | 25.69% |
| 32 | 3.125% | 14.39% | 19.96% |

These are attainable upper limits at a **true** error of 1%. No laboratory readings went into the table. In each best case the two observers are equally accurate. For unequal accuracies the blue boundary on the right gives their exact tradeoff. At the right endpoint A reaches the single-observer limit and B is reduced to guessing blindly.

Here independence means that on repeated preparations of **the same slot** the two answer probabilities multiply. The stronger physical example uses two initially separate markers that interact independently with the wave. The weaker condition concerns just the reported answers. A shared timing offset can violate it even in separate electronics.

## Why the simplest calculation works here

Write 98% for the mean contrast, one minus twice the wrong-port rate. Two identical markers with uniform resolution each have to preserve at least the square root of .98, about 98.995%, because the two overlaps multiply. Each incurs only about .503% error on its own. Put that into the [one-observer formula](arrival.md) and the answer is 21.53% for eight slots.

Why couldn't a clever detector do better by having both markers blur the very same troublesome edges? That proposal really can increase the remaining contrast relative to multiplying their **mean** overlaps. The new step in [the proof](independent-proof.md) controls how much accuracy is possible given the **root mean square** overlap. It rules out the advantage in mean accuracy for two independent readers without assuming uniformity. The proof uses a standard matrix identity also found in the study of correlated noise on a ring.

## A test that needs only one report per launch

Keep both records generated in exactly the same way on every trial. Privately choose one of the following checks before sending the wave.

* With probability 1/5 send a uniformly chosen named slot. Select A or B fairly after the responses are committed. A correct guess scores one point.
* With probability 4/5 use a uniform neighboring pair and the four-phase test from [29M](arrival.md). A bright output scores one, a dark output zero, and a mode outside the pair scores a fair random bit.

At eight slots the independent model permits a point probability of at most **.8358**. The 1% optimal copied model gives **.843386**. The [exact conservative design](independent-cost.csv) allows .0005 absolute error in either rate. In **49,119** independent launches, **41,269 or more points** rejects the fixed, uniform-input, conditionally independent model at one-sided size below .01. Power for the stated copied alternative exceeds .95. This test uses one report on some launches and a wave reading on the others. It does not need to match two observers' answers to one another.

Complete missing labels by independent random slot guesses. Retain every launch and log the reason for any missing report. Random coding of true vacuum is part of the model. Unclassified detection failures require an uncertainty budget. Calibrate source leakage, clock offsets, nonuniform preparations, phase selection, stored settings, dead time and drift independently. The .0005 budget is demanding. A null result challenges the specified optimum copied model only at the designed sensitivity. Excess points can reflect common drift, a source side channel, or loss of independence.

**Which test would we use?** With both answers available, [29N](witness.md) detects a particular 20% admixture of common answers in 1,222 launches. It can miss other correlations, and it compares repeated preparations. The present test puts a global ceiling on conditional independence using a different comparison. It cannot distinguish the two matched-light devices of 29N, which agree on every statistic available here. Their extra unobserved marker costs enough interference to bring the copied display back to the independent ceiling.

## What is still assumed?

The inputs, measurement rule, linear wave model and calibrated relative phases are supplied. Geometry compresses the calculation to one function. Both a coherent interaction with later readout and a classical copying circuit downstream of a measurement can produce agreement. This result cannot date an individual outcome or set a quantum of action.

[Main table](independent-data.csv) · [Uneven links](independent-matrix.csv) · [Random checks](independent-random.csv) · [Optimization](independent-search.csv) · [Controls](independent-controls.csv) · [Exact certificate](independent-cover.csv) · [Simulation](independent-trials.csv) · [Plot source](independent_plot.py)
