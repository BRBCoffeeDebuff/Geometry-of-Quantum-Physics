# Can the light hide a burst?

[Previous guide](paying-for-a-flash.md) · [Research plan](../RESEARCH_PLAN.md) · [Calculations](README.md#research-record)

**A flat average can hide all the energy a meter needs.** Try this experiment in your head.

1. Choose two random times in an eight-microsecond pulse.
2. Put one small flash of light in each tenth of a microsecond containing a chosen time. If the times land in the same tenth, put twice as much there.
3. Have the meter report the chosen times. Supply each payment from the flash in its own tenth.

Every pulse carries exactly two units. Every time bin receives the same average. The timings agree with ideal absorption of two photons in a single uniform mode. Still, the instantaneous incoming wave is concentrated almost everywhere it is needed. No reserve is necessary.

[We checked all 6,400 bin pairs](eightparts-bursts.csv). A measurement of average intensity and of total action on each launch would miss this difference.

## Ask one of two questions at random

Store the incoming pulse and flip a fair coin. In one branch, record the two times. In the other branch, delay eight successive pieces of the pulse to overlap, then add and subtract them in a lossless mixer. Read the action in the sum and in the seven other outputs together. Do this for every scheduled launch, keeping missing reports in the denominator.

If all eight pieces repeat the same wave, they cancel outside the sum. If only one lights up, seven eighths of the light emerges outside the sum. It is a test of **how the wave repeats**, independent of the particular shape being repeated.

The geometry is simple. At each instant in the mixer, the eight original amplitudes form a vector. Its component along the equal-amplitude direction feeds the sum. What is left goes to the other outputs. A large burst in one slot while both readings remain small is geometrically impossible.

![One component of a wave is bounded by the sum and the remainder. The second panel shows the predicted effect of longer payment windows.](eightparts.png)

In [77U](eightparts.md), any wave passing the imperfect check can supply at most .71645 unit in a microsecond. Two close payments need .75 even with the meter initially full. Thus for any prepared wave at most one of the two questions can earn a point on a good trial. A fair coin caps the average at half. Under ordinary quantum mechanics the two-photon reference passes the ideal wave check every time, and sometimes gives two close marks when tested for timing.

## What it would take to use the result

The result is sensitive to which piece interferes with which. Two sharp bursts can move into the same mixer instant when one path is delayed slightly. [77V](slotguard.md) shows how much to shorten the clock window and why the two arms must have sufficiently similar transmission. One unmeasured output can invalidate the conclusion entirely.

| Conditional design | Payment ceiling | Quantum lower bound | Launches | Power at lower bound |
|---|---:|---:|---:|---:|
| [Aligned](eightparts-trials.csv) | 51.50% | 53.52% | 20,000 | 99.56% |
| [10 ns guard, 82% check and 85% timing transmission](slotguard-trials.csv) | 51.50% | 52.08% | 200,000 | 98.02% |
| [Same guard, 82% in both paths](slotguard-trials.csv) | 51.50% | 51.83% | 200,000 | 43.56% |

These are design calculations, rounded for readability. Each row includes its assumed fault budgets. The last row is a sensitivity check. No apparatus has established those budgets.

**What survives?** The experiment would test a particular way of funding a click. A powered meter can reproduce the timing law. The geometry explains how the interference measurement limits a hidden burst. It still needs an independently established unit of action, a storage limit, a calibrated energy measurement and a physical reason to charge that amount for each mark. There is no evidence here for a shorter route through spacetime or a new quantum law.

[Earlier test using a mean spectrum](../WaveHistory/gaps.md) · [A test with separate receivers](brightest.md) · [Where this fits end to end](../ONE_PULSE.md)
