# 26O · When has a receiver really decided?

28 December 2026 UTC · [Research index](README.md) · [Literature and protocol](watch-protocol.md) · [Proof, controls and statistics](watch-proof.md)

Think of a detector taking a long series of faint glimpses at two paths. Every glimpse slightly changes the odds. Once the odds reach nine to one, we can announce a result. If we keep watching, one in ten of those announcements will ultimately be wrong in the ideal model.

**A confident report can arrive in finite time. Exact certainty takes an infinite amount of evidence when the information arrives continuously at a bounded rate.** The rate needs to be bounded even after unusual earlier records. Abrupt measurements behave differently.

![Twenty-four simulated records, the distribution of first decisions, and three different abilities to distinguish the two paths](watch.png)

## One wave, two ways to read the same probe

Prepare one excitation with 75% of its squared amplitude on path A. Couple it to a row of small probes. Each probe rotates through a slightly different angle depending on the path. The coupling leaves both paths in place.

Read each probe along one axis and we get a noisy clue to the path. Read along a perpendicular axis and we get a fair coin toss. The second reading tells us how to correct a random phase shift. It tells us nothing about the path. If nobody uses the probes, the interference between the paths fades at exactly the same rate in both experiments.

Before an inaccessible record is made, one can also reverse the joint interaction as in [Note 26N](choice.md). The measurements we choose determine what kind of evidence becomes available.

## The first call differs from the final answer

Call the time needed to reduce interference amplitude by a factor $e$ one decay time. Consider the fastest ideal continuous monitor under the same rate limit on every interval. Stop a run the first time its confidence reaches 90% for either path.

| By half a decay time | Calculation | 80,000 simulated launches of a finite probe chain |
|---|---:|---:|
| First called A | 71.31% | 71.42% |
| First called B | 9.64% | 9.63% |
| Still undecided | 19.05% | 18.95% |

[Exact calculations and refinements](watch-chain.csv) · [Simulation counts](watch-sample.csv)

The mean decision time is 0.302 decay units. Given enough time **81.25%** first call A. Why more than 75%? If a fraction $f$ first calls A, that group ends up on A 90% of the time. The rest end up on A 10% of the time. Thus $0.9f+0.1(1-f)=0.75$. A threshold changes the reported outcome statistics.

## Which distance describes the approach?

Draw a normalized pair of amplitudes as a point on a quarter circle. A fair random walk along its arc from the 75/25 position would choose A only **two thirds** of the time. In the monitoring calculation the useful coordinate is instead half the logarithm of the odds. Each identical probe adds or subtracts one fixed step in this coordinate. The two endpoints of the short arc are infinitely far apart on the evidence scale.

That picture makes slowing down near certainty easy to see. It still leaves the probabilities of the steps to be explained. If we simply toss a fair coin to choose each direction in log odds, the walk keeps coming back. It never settles. The usual calculation assigns each entire probe record its squared quantum amplitude. A classical hidden sign with the same starting probabilities in noisy observations gives the same stream of data. **The geometry has organized the update. It has not supplied the probability of one actual history.**

## A test without seeing the observer's thoughts

Prepare definite A and B inputs in separate randomized runs. At a fixed deadline let the observer report yes or no using only the probes. Subtract the yes frequency for B from that for A. Include every launch. After half a decay time the largest possible difference is **68.27 percentage points** under the continuous model with the conditional rate guarantee. A single stronger probe at the same total interference loss can give **79.51 points**. The [proof](watch-proof.md#3-the-comparison-at-a-deadline) covers any rule for interpreting the continuous stream.

These are calculated predictions for different instruments. Both fit conventional quantum mechanics. A strong probe can give a sudden change in evidence. It falls outside the continuous comparison. The next question is whether an apparently smooth interference curve can also hide large changes in the strength of a continuous measurement.
