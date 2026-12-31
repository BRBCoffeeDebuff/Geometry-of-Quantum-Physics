# 31Y · Can a shutter expose a hidden pair?

[Research record](README.md) · [Comparison fixed before calculation](mask-protocol.md) · [Proof and limits](mask-proof.md)

A counter can beep once and go deaf. How can we check if two photons arrived too close together to hear separately? Move the test in front of the counter. On one set of launches, toss a fresh coin for each time slot and block it with probability 80%. On the other, let through 20% of the power everywhere. Record just whether the whole run stayed quiet. Include every launch.

For a single photon both arrangements give the same chance of reaching the counter. Two photons in separate slots get separate chances either way. Put both in one slot and a closed shutter stops both together. A partly transmitting mirror can separate them. More launches now stay quiet behind the shutter.

![Predicted no-report fractions and the worst signal for four and eight slots](mask.png)

## How much can this tell us?

With 80% detection efficiency the expected quiet rates in percent are

| Input | Random shutters | Uniform dimming |
|---|---:|---:|
| One photon | 84 | 84 |
| Two separated | 70.56 | 70.56 |
| Two together | 80.80 | 70.56 |
| 90% singles and 10% together | 83.68 | 82.656 |

In four slots even the most awkward launch with at least one shared slot produces a difference of at least 6.069% in **probability**, averaged over settings and detector noise for that input. One binary observation cannot identify the launch. Given just the exact last contrast of 1.024 percentage points, the sharp range for the fraction of launches with a shared slot is approximately **1.28% to 16.87%**. The lower endpoint can be approached with rare bright flashes. Knowing the maximum number per pulse could tighten the range.

The calculation allows any mixture, internal labels and quantum coherences covered by the same loss model. It needs a fixed number of slots. With many filled slots, both settings can report almost every time. Choosing the best blocking probability matters. In four slots the best worst-case signal rises from 3.456 points with fair coins to 6.160 points at 76.53% blocking. [Optimization](mask-opt.csv) · [Very many slots](mask-dense.csv)

## Where the explanation ends

[One distinct time](void.md) can hide a pair. Two carefully changed measurements help under the usual photodetection law. An ordinary laser with mean 0.5 photons in one slot already gives a positive contrast of 1.095 points. A continuous pulse with a random sensitivity threshold can also give the same two rates as the single photon. Neither the sign nor a detector beep establishes a unit of action. The standard calculation takes one product of no-click probabilities. The temporal geometry supplies the grouping into slots. It adds no independent prediction of how the counter responds.

## A test to try

Calibrate four nonoverlapping modes and all internal labels with independent probes. Measure the actual transmission in every pattern, leakage into adjacent slots, the switching times, dark probability, dead time between launches and any dependence on the previous setting. Check the full pattern distribution. Randomize settings independently of a stable source. Log the packet identifier, setting, mask and bit including all misses. A detector blind after its first report is sufficient if it is ready at the start of every trial. A detector blind **before** the first report can hide the pair.

At 1,048,576 independent launches per setting, reject the calibrated no-shared-slot hypothesis for an absolute difference above .004 with total systematic shift bounded by .001. A negative result beyond tolerance in the wrong direction would challenge the apparatus model itself. There was one predeclared decision on the pair alternative. The separated case tests false positives. The simulated differences were .010471 and .001019 respectively. The smaller run was a check only. The [proof](mask-proof.md) gives the uncertainty budget. These are simulated counts, with no hardware evidence.

[All counts and misses](mask-test.csv) · [Error budget](mask-design.csv) · [Controls](mask-controls.csv) · [Independent mask enumeration](mask-data.csv) · [Pattern extrema](mask-grid.csv) · [Plot values](mask-curve.csv) · [Code](mask.py)

**Next question.** Can a source of classical waves of arbitrary fluctuating brightness and shape reproduce the two quiet probabilities jointly if we calibrate the counter independently?
