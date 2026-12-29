# 33W · Which output gets the energy?

A single meter can add up the energy arriving at two doors. Now give each door its own delay and its own meter. Will the two readings be statistically independent?

Under explicit extra conditions, yes. Suppose both pulses together carry the largest mean energy allowed by [the sheet calculation](height.md). Smooth them together. At each stage check that either pulse separately can still be delayed and smoothed within its own speed limits. Emptying one output must leave it with zero energy even while the other remains active.

There is no room for either output to fall below its allowance. If it did, the other would have to exceed its own limit. Smoothing together and then one port a little more lets us work out every joint energy probability. This [argument](ports-proof.md) requires compatible meters and preparations. A common delay by itself is insufficient.

## What 70/30 means

Use two outputs of the same frequency. Supply mean energies of 1.4 and .6 in units of that frequency times the action calibration. The predicted readings are independent Poisson variables. When their total is one, the first gets the unit 70% of the time. **Only 27.07% of launches have that total** here. Over the whole family the best possible fraction is $1/e$, about 36.79%. This leaves the preparation of a guaranteed single unit unexplained.

![A change in six joint probabilities leaves each port histogram and the total unchanged. Filtering catches the hidden difference.](ports.png)

The six changes in this figure preserve everything a meter at either door alone sees. They preserve every probability for the total. Still, the first door's share when the total is one falls to 62.61%. At an intermediate depth the new preparation moves too quickly under an individual delay. This is the step a test on the original pulse could miss.

## What a real readout would need

For the ordinary quantum comparator, a coherent input of mean two and vacuum enter a lossless 70/30 splitter. The outputs are coherent and their energy counts independent. The competing state is a separately prepared two-mode quantum control. It is not an additional prediction for the calibrated coherent source. A classical field followed by independent Poisson counters could give the same table as the ordinary source. The goal is to test the preparation and measurement assumptions.

Use two number-resolving counters over the same externally timed 10 ns gate and record every launch including zero, multiple events and unready periods. Separate pulses by 1 μs only if measured recovery plus the gate fits inside it. Independently calibrate efficiency, dark events in empty gates, gate acceptance, dead time, crosstalk, false counts and saturation. Use .8 efficiency including acceptance and independent Poisson dark counts of mean $-\log(.99999)$ per gate in each arm. For ideal number $n$ the count is a binomial thinning of $n$ plus this background. These are assumptions about a transducer. A continuous deposit supplies no such rule.

| Model with equal efficiencies | Neither | First only | Second only | Both |
|---|---:|---:|---:|---:|
| Independent | .201892 | .416885 | .124384 | .256839 |
| Correlated | .201892 | .416885 | .124384 | .256839 |

A threshold test fails exactly here. The probability of two no-clicks uses the generating function at equal arguments, where the change vanishes. The marginals are identical too. Unequal efficiencies .8 and .6 expose a small change in coincidences, about .00192. [Complete predictions](ports-record.csv). The independent arm model includes the full multiphoton distribution. Actual heralded single-photon sources require a different source model, as in the [existing anticorrelation benchmarks](../PhaseRouting/FollowUp/experiments.md).

Instead give the three orange count pairs in the figure score $+1$, the blue pairs $-1$ and all others zero, including missing records. The [primary score](ports-test.csv) changes from −.060574 to .000864. Require total systematic uncertainty below .005 per predicted mean including the missing-record budget. For 13,924 independent launches reject the independent prediction against this control above −.0298547654 and reject the control otherwise. The one-sided bounds $\exp(-n(.02571918)^2/2)$ are below .01 for either fixed model. If readiness or drift breaks independence, the calculation is inapplicable. No decisions are attached to the diagnostic variants. No actual measurements were made.

The conventional coherent calculation is shorter. The geometry identifies what additional comparisons make the joint inference possible. It still takes the gains, energy scale and recording rule as inputs.

[Proof and failed control](ports-proof.md) · [Code](ports.py) · [Search and protocol](ports-protocol.md) · [Record](README.md)
