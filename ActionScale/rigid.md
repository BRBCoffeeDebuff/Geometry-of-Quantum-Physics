# 33Q · What fixes the missing phase?

[Research index](README.md) · [Screen and assumptions](rigid-protocol.md) · [Proof](rigid-proof.md) · [Why the phase matters](three.md)

Imagine being given distances between every pair of sufficiently weak waves. Each distance tells you how easily the corresponding two preparations can be confused. Can you recover the phase around a triangle of three waves?

**The distances alone leave a choice. A clock with a lowest possible energy removes it for the moving waves**, under a specific distance law. This is a conditional way of recovering the quarter turn in the project. It does not yet explain the distance law itself.

![All models have the same pairwise transition probabilities. A change in orientation changes the phase and, for a clock advancing the label, puts weight below the vacuum.](rigid.png)

## Why the clock matters

Assume each wave is a pure quantum preparation. Suppose the squared overlap of any two such states is exactly the exponential of minus their squared distance. A first result [proved here](rigid-proof.md) is that the only phase freedom left, after choosing the vacuum as reference, is a signed area rule. The phase is linear in each side of the triangle separately and changes sign if we exchange them.

For a single oscillator, measure the area in units where the usual phase has coefficient 1. A coefficient anywhere from −1 to 1 gives the very same pairwise measurements. One construction divides the wave between a forward-turning component and a backward-turning component. More of the second component reduces the signed area.

Now require the same clock to advance the specified wave at **every time**. A backward component would allow the clock energy to descend indefinitely. Even an extremely small contribution gives nonzero weight arbitrarily far down. A finite lower bound therefore leaves only the conventional orientation. For a traveling wave this fixes how every frequency is turned through a quarter cycle. A component that never evolves can escape the argument.

This uses time evolution to recover a geometry of phase. It provides no reason for light to travel along a shorter physical route.

## Where a measurement can mislead us

A clock checked at 64 equally spaced times in a period can hide a backward component by running another forward component through 63 cycles. The two agree at every sampled instant. Halfway to the first sample their complex predictions differ by **.3931** in the [example](rigid-alias.csv). More generally no finite, evenly spaced test proves continuous covariance without additional frequency constraints.

Likewise a nonlinear phase on a single line of preparations passes a five-point positivity check. Two additional points expose an impossible negative squared norm. These examples distinguish an exact mathematical premise from a laboratory calibration.

## A direct phase measurement

Use three independent oscillator preparations labeled by vacuum, a unit wave and the unit wave turned through a quarter cycle. Compare the identity with a cyclic permutation of the three registers in a controlled interferometer. Fix the orientation with a known reference and measure the ancilla's signed quadrature. Its mean is the imaginary part of the product of the three overlaps.

The standard oscillator gives **.113881**, while a zero-area alternative gives **0** despite identical pairwise distances. With an independently bounded .005 bias in this signed mean, use 3,415 independent triples and a midpoint cutoff .0569404. A higher result rejects the zero-phase value and a lower one rejects the standard value at at most 1% one-sided error under the corresponding simple hypothesis. The [table](rigid-test.csv) uses the unrounded cutoff and $2\log(100)$ divided by the squared remaining margin, rounded up. Use bounded outputs in $[-1,1]$, count every triple and include misses in calibration. This design was selected for illustration. Other choices require a fresh test. A .9-area alternative is too close at this calibration.

The measurement needs a controlled permutation, a stable reference, independent copies and the usual quantum readout. It tests a single triangle. It cannot establish a global spectral bound. No hardware measurement or evidence against conventional quantum theory is reported.

## Simplicity accounting

[26L](../Fields/ladder.md) used a beam splitter and independent output states to explain one oscillator's overlaps. Here the full probability-distance law replaces that device assumption. The proof covers several components and a continuous time history. Its advantage is identifying the separate roles of the probability law and the energy floor. It has not established that the new premise is easier to justify in nature.

[Data](rigid-data.csv) · [Frequency grid](rigid-grid.csv) · [Number cutoff](rigid-cutoff.csv) · [Nonlinear phase](rigid-phase.csv) · [Negative direction](rigid-vector.csv) · [Solver](rigid.py) · [Figure](rigid_plot.py) · [Replay](README.md#replay)
