# 35Z · The first number can come from a dark port

[Proof and assumptions](passive-proof.md) · [Optical experiment and cost](passive-check.md) · [Prior results](passive-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

We wanted to give numbers to the symbols on a light meter. A circle could mean one, two, or an unknown mixture of amounts. In [35X](labels.md) we assumed a precise agreement rate on pairs of trials. In [35Y](receiver.md) we compared a specially prepared input with random waves. **Both comparisons can be dropped if the same geometry works throughout a sufficiently rich family of ordinary optical circuits.**

The important new requirement is physical. We must be able to take a preparation that produces a particular symbol with certainty and use it as an input to another circuit. The preparation must be fully described by the wave probes, and joint tests on separate waves must work independently. A device with a hidden internal label [can fail this requirement](receiver-proof.md#an-extra-direction).

## A scale with no numbered ticks

First build a test that never passes when no light enters, but begins responding in proportion to a small increase in brightness. Many ideal light meters already have such a symbol. Suppose we find only a symbol that stays dark on empty input and responds much more slowly.

1. Pass a small fraction through a splitter and demand silence in the other arm. This suppresses the higher powers of brightness faster than the first surviving power.
2. Use that first surviving response twice, once to prepare light and once to test it. Add an ordinary reference wave. Adjust its phase and strength so the ways to pass the joint test cancel on empty input. A tiny signal upsets the cancellation. Its **amplitude** enters linearly and the probability rises in proportion to brightness.
3. Divide the signal among several copies of this test. Two simultaneous successes start at the square of brightness, three at the cube, and so on. We can isolate each successive coefficient. A negative coefficient would predict a negative chance of a real event in some circuit.

![Changing a reference phase creates a zero for empty input while preserving a response to one unit. Attenuating impure reference ports lowers the joint event rate steeply.](passive.png)

For a worked example use the second power as the reference. The ideal joint event happens on **0%** of empty launches and **4.08%** of one-unit launches. Reverse a reference wave and empty launches now pass **1.83%** of the time. These are [calculated optical probabilities](passive-data.csv). With noise the zero fills in. Stronger filtering can improve contrast while making the required data impractical.

## Why the coefficients matter

The geometry of the phase-averaged waves gives every symbol a list of real coefficients. A perfectly sharp symbol that sees only brightness and lies completely in the wave geometry has a list of squared length one. The circuits force every coefficient to be nonnegative. Normalization across symbols then gives each column total one. Different sharp symbols are orthogonal, so they cannot both use the same column. The only possibility is a single 1 for each symbol, with no column missing.

In the wave comparison the columns already carry the familiar Poisson probabilities. The conclusion tells us **which physical tests have to coincide with those mathematical columns**. It also gives ordinary interference between occupied inputs once we compose modes. The familiar quantum calculation is shorter. It assumes positive operators on a space of amplitudes from the start, so negative diagonal entries are excluded immediately.

The result is conditional. An unlimited supply of independent matched inputs, phase control, exact zeros and complete wave access are expensive assumptions. No measurement here fixes the absolute action scale, explains why one result actually happens or demonstrates a difference from quantum optics.
