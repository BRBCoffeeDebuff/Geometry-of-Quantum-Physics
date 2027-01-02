# Who knows the gain?

[One pulse](../ONE_PULSE.md) · [Previous guide](the-brighter-port.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Here are two ways to get a 70/30 split.** Draw a uniform number between zero and one. If it falls below .70, send the signal to the first port. Or prepare a single photon with first-port probability .70 and count which way it goes. The histograms can agree perfectly even when the two procedures choose different answers on **42%** of the same trials.

The calculation fits on one line. For independent decisions, the first method alone chooses port one with probability $.7\times.3$ and the second alone with probability $.3\times.7$. Their sum is .42.

What if we give the comparator's random number to the photon detector? Surely it could use that information to make its answers agree more often.

## Two calibration settings settle it

Require the same ordinary quantum receiver to work for an unknown incident qubit. Let the random share change any part of its measurement, including the mixing angles or the behavior of a memory. Keep the share independent of the source.

1. Send light entirely into the second input. To have zero first answers on average, the receiver must give zero for almost every share.
2. Send light entirely into the first input. The receiver must now give one for almost every share.
3. For each such share the two diagonal entries of its first-answer measurement matrix are fixed to zero and one. Any nonzero off-diagonal entry would give a negative probability for some superposition. The matrix is therefore fixed.

For the 70/30 superposition the first probability is .70 at almost every share. The [sharp measurement argument](honestcounts.md) forces the independence used in the calculation. This is a familiar consequence of ordinary quantum measurement theory. It tells us which assumption the geometric proposal must change to do more work.

![Conditional decisions become closer to a step when a receiver is supplied many independent source preparations](honestcounts.png)

## Why the geometric picture looked so compelling

With the gain $p$ and share $x$ already written on two dials, the preferred alternative in the binary race is simply the sign of $p-x$. A phase proportional to their difference is a convenient picture. For a limited exposure [one uninterrupted drift](driftlimit.md) is even the best possible clock for converting that difference into average count rates, through 2.27145 radians per unit difference. **Best still leaves 13.80 percentage points of worst rate error at that exposure.**

An ordinary source qubit does not come with a dial showing its exact probability. [Programming the dial from fresh copies](phasecopies.md) has a cost. To rotate a separate probe through $ap$ with the source discarded, the best leading worst error is $a^2/(16n)$ for $n$ copies and fixed scale $a$. Requiring all the source copies back undisturbed and uncorrelated with the probe changes the error to order $1/\sqrt n$.

If the goal is just calibrated counts, the extra phase gate is unnecessary. Count the marked outcomes on $n$ copies and compare their fraction directly with the share. The average remains exactly right and the hidden comparison gets easier to follow. At eight copies and 70/30, disagreement falls to 13.34% with the numerical share or 17.88% with eight share copies. These extra resources require repeated identical preparations. There is no procedure here for copying one unknown photon.

## An experimental distinction we can actually check

An exact zero on a calibration scan is a strong assumption. The [finite-error result](hiddenbudget.md) uses a controlled trial with a referee who can record the random share. Require a forced answer on every launch. Allow 1% mean error across the two extreme inputs. The best receiver designed for a 70/30 test must still disagree with the referee at least this often.

| What reaches the receiver | Minimum disagreement |
|---|---:|
| Source phase known | 33.01% |
| One of two opposite phases chosen privately | 40.60% |

The first strategy can bias the intermediate rate. The bounds use the endpoints alone. A violation would call for checks of input labels, extra copies, leaked phase, correlated sources and the readout model. This experiment assumes that the referee can program the share. What if the share is genuinely unobservable? The next test would compare **two receiver records** after the same hidden preparation, keeping every failure and checking for common noise.

## End-to-end assessment

A length on a probability interval explains the race once its distribution and gains are supplied. The time spent turning a relative phase has a precise cost. Standard quantum mechanics gives the same predictions with a two-component state and a measurement. It already supplies the probability rule these tests use.

A holographic boundary carrying only an independent share and the same qubit still obeys the two calibration constraints. A boundary carrying a separate physical record of the preparation would be an additional input. Its origin, accessibility and independent signatures would need to be derived. No calculation here establishes a shorter path for light in spacetime. We still lack a derivation of the source, a universal amount of action and a durable individual record.
