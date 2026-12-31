# 38N · How much can the detector itself store at one level?

[Prior work and plan](level-protocol.md) · [Proof](level-proof.md) · [Testing two widths](level-test.md) · [Numerics](level-check.md) · [Short guide](chain.md)

Imagine weighing the detector immediately after it flashes. Does every flash put it exactly one step above its starting point? The [previous bound](ceiling.md) concerned the wave going away. Here we watch the receiver left behind.

In the [translation model](meter.md) a number from a pulse moves a pointer. A blank means that a test finds it in exactly its starting state. The larger the push, the less likely that is. Even when the input is vacuum, the pushes have a spread and the control supplies work. **A lamp with only two readings can hide many distinct states.**

For the calibrated response the chance of a signal on vacuum input is 29.29%. Suppose the same stored action can occur in several distinguishable ways. Give the designer free choice of the states that have this value. Even with that generous allowance there is a limit.

| States at the chosen action | Most signals at this level | Fraction of all launches that signal outside it |
|---:|---:|---:|
| 1 | 66.971% | 9.6741% |
| 2 | 93.101% | 2.0207% |
| 3 | 97.909% | 0.6124% |
| 4 | 99.512% | 0.1428% |
| 8 | 99.9975% | 0.000727% |

For example, out of 10,000 launches the model predicts about 2,929 signals. The first excited state of the ordinary pointer gets about 1,768 of them. The best single state, a reshaped oscillator wave, gets about 1,962. If four states can have the same action, as few as 14 signals per 10,000 launches can miss it. A small sample can look perfect.

![At the specified Gaussian calibration the fraction outside one level falls nearly geometrically with its number of states. Under translation coupling a second input width tests the one-state case.](level.png)

## Why a limit appears

Move the pointer twice in the same direction. The two final positions overlap by an amount that depends only on the difference of the pushes. This is the decisive property of translations. The blank law fixes all those overlaps up to irrelevant phase choices. Compare the cloud of pointer states with a line, then a plane, then larger spaces, always leaving out the ready direction. The best fit keeps the directions carrying the largest weights. Every finite choice misses some.

Ordinary quantum mechanics gives this calculation directly by displacing the oscillator ground state, averaging its density matrix and projecting away the ground state. The geometric version explains how the **same** answer applies to any pure translation probe with this calibration. It uses the same probability rule. Even if we supply a ladder of equal steps and optimize its orientation, the minimum mean is about 1.427 steps per signal. The size of a step is still an input.

## A simpler measurement and its limits

Compare the chance that two independent vacuum runs give the same bit with the blank rate when the input quadrature variance doubles. The first exceeds the second by 0.844 percentage points in this model. With one possible signal state and translation coupling it cannot exceed it at all. The [test](level-test.md) needs no action meter. A single bit error or a missed launch still matters.

An ordinary two-state system driven by a suitably **nonlinear** angle reproduces the blank law exactly with one signal level. Allowing arbitrarily many states at one action also removes the obstruction. Both moves require additional physics. Neither explains why a detector should have the proposed spectrum, why one result happens, or why the unit should be universal.

[Data](level-data.csv) · [What fails if we change the coupling](level-proof.md#escape-routes) · [Research log](README.md)
