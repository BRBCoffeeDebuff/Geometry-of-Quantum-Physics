# Move one counter

[One pulse](../ONE_PULSE.md) · [Previous guide](why-sample-the-bright-beam.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can we tell whether the same apparatus could have done two different jobs?** On some launches it reports yes or no about a beam. On others it returns light that can interfere with a reference. The reference is the partner beam from the same source. We keep it out of the apparatus.

Take a weak detector that registers only 14% of individual signal photons. In the example below it gives a yes on about 4.46% of launches. We call each yes a tag. The pattern that matters is easy to describe.

1. On direct launches split the reference between two counters. Count tags for which the weaker counter fires and the stronger stays quiet.
2. On return launches leave the reference intact. Combine it with the light from the apparatus and count hits at the exit intended to stay dark.
3. Keep every launch. Compare the two records using [three raw counts](splitreference.md#fixed-rejection-rule).

At perfect cancellation a common apparatus allows the first pattern on **at most one quarter** of the tags at the specified split. The usual entangled source and phase-conjugating device predict about **one third**. If the assumptions hold, passing the finite test also excludes any separable preparation of the original beams.

![The conditional rate can beat a quarter even with a weak signal detector. Collecting the tags requires more launches as the detector becomes less sensitive.](splitreference.png)

## Why a quarter?

Imagine there were a single device capable of returning the beam and also supplying the tag with the required statistics. We could put the returning beams into piles according to the tag. If an exit is always empty, it must also be empty in each pile. Reverse the last splitter in your mind. All the light starts on one side. A known fraction would reach the reference.

Choose the split between the two direct counters so that for one photon the chance of missing **both** equals the square of the chance of missing the stronger one. The slight imbalance takes account of the fraction reaching the reference. For any fixed number of photons the same square relation holds, because multiplying the chances preserves it.

If the chance that the stronger counter stays quiet is $r$, then the chance that just the weaker one fires is $r-r^2$. Draw the parabola. Its highest point is at one half, where it reaches one quarter. Averaging over unknown numbers cannot raise that ceiling. An equal split would spoil the square relation. Seven photons provide a [worked counterexample](splitreference.md#checks-and-failed-variants).

## Why we moved the counter

The [previous design](why-sample-the-bright-beam.md) sampled the bright exit on return launches instead. At low signal sensitivity it leaves two different stories possible.

| What the old records can tell us | At 5% signal sensitivity | At 14% | At 90% |
|---|---|---|---|
| Could a separable source imitate these ideal data? | Yes | No | No |
| Could one device have made both records? | Yes | Yes | No |

[Two exact curves](twoceilings.md) show the difference. One is smooth and describes mixtures of coherent light. The other joins points representing whole photon numbers. In between, a common apparatus with an entangled source can work. The old data at 14% fall in that gap. [The finite version](halfsample.md) could test the first question using a slightly changed tap and 100 million launches in one demanding design.

The new arrangement records **which reference counter fired on a tagged launch**. This extra information exposes the common device that the old data could not rule out. Its [finite test](splitreference.md) uses 150,000 attempts in total. This is a change of measurement and statistical rule. The comparison does not imply a universal improvement factor.

All these numbers are calculated. The test assumes a stable splitter, isolated paths, calibrated reference and return counters, a common source and no hidden messages. It tolerates an uncalibrated signal detector. Misaligning the reference phase by just 0.06 radians in the example drops the calculated probability of success from 99.95% to about 7%.

## Where geometry helps and where it stops

The drawing tells us how to set a real splitter and why a parabola caps an observable frequency. Its key step is raising the one-photon probability to an integer power. That step is ordinary quantum optics. To explain the photon itself we still need to know why a physical amount should come in identical discrete steps and why one step leaves a lasting record.
