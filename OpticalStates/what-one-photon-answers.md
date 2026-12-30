# What can one photon answer?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-two-chords-test.md) · [Study index and replay](README.md#replay)

Imagine a compass with a hidden needle. It points right, left, up or down. A pulse brings a message about that direction. **Write two signs now.** Only later will someone tell you whether to score the horizontal sign or the vertical one. A camera image, a photon and a phase reference are different resources for this task.

## One picture that works

![A four-output sign sorter and its dependence on photon statistics](fourlamps.png)

Print a pair of signs at each of four output ports. An incoming wave and its clock interfere. When the signal points right, the two ports saying left go dark. Light can go to either remaining port. Both say right. The same trick works for each of the other three directions. One detected photon answers the later question with certainty, although it need not identify the direction on its own.

[How the ports work](fourlamps.md) is the shortest positive explanation in these notes. Ordinary optics gives the same calculation by adding and subtracting fields. Half the mean optical action must go to the clock for the optimum in this family. A coherent pulse containing one photon **on average** still draws a blank about 37% of the time. Guessing then gives an overall 81.61%. A definite one-photon input gives 100% in the ideal experiment. The interference pattern alone cannot explain the difference.

## Which distance matters?

Think of the wave over one period as writing on the edge of a disk. Fill in the disk as smoothly as possible, minimizing the integral of squared gradients. For a single sine and cosine this costs just a constant times squared amplitude. Applying this to a difference of waves gives a useful measure of how well they match. This is a boundary representation of a calculation. We have no evidence of a physical disk or extra travel through time.

[The first failure](maskwave.md) is that even the whole family of match distances does not determine which signs can be recorded together. [A sharper optical example](areacost.md) puts the four signals on a square. Turn the phase forward in one path and backward in a second. Changing the share in each path leaves every length on this real plane unchanged. A clock can still tell the order of the oscillations. The signed area, read from a time integral on the same boundary, changes.

At 0.1 mean signal photons and with an outside clock, the best one-path score is 72.43%. A simple two-path receiver should get 75.37%. [The proposed comparison](areatest.md) sets a numerical rejection rule and explains why input verification could cost millions of pulses. That would test a distance-only ceiling **given the single-path quantum benchmark**. The calculations and all the numbers here are theoretical.

The [apparent disappearance of the penalty](pulsebits.md) above 0.754 mean photons assumes the clock is free. [Sending the clock with the signal](paidref.md) leaves a strictly positive penalty for every nonzero signed area at finite positive powers. Equal budgets localize that penalty entirely to launches with one photon. Discarding the common time origin also changes mixed-state fidelity, so these two comparisons should be kept separate.

## The useful minimum is over possible records

Now allow many questions. A single photon is shared between a reference and a signal mode pointing along one of the possible directions. Make a table of their **complex** overlaps. A perfect record requires that the table also be obtainable by correlating lists of ordinary signs.

![A triad with no consistent zero-sum signs](signspace.png)

With three directions 120° apart the arrows sum to zero. A sign list cannot. [The distance to the nearest attainable table](signspace-proof.md), with entries weighted by question probabilities, determines the smallest possible error exactly. In the conventional Bures metric the error is one quarter of squared distance. For this example it is 2.86%. A second calculation constructs the receiver and bounds every rival measurement.

* [An entire circle](allaxes.md) costs more. Randomly rotate the receiver and save the setting. A real plane permits 95.02% guaranteed accuracy. The circle of phases in one complex mode permits 81.83%.
* [Counting zeros](howmany.md) gives an exact rule for many photons. To be perfectly reliable the wave amplitude for a record must vanish for one end of every line. With $k$ photons a real signal plane can cover $2k$ lines and a single phase mode can cover $k$. Separate prepared arrivals attain this. Fixed passive mixing of photons in one occupied mode can fail at every finite count.

This is a minimum over compatible answer tables and a limit on the angular detail in an amplitude. Neither is a literal trajectory of a particle.

## Is geometry earning its keep?

| Task | Geometry | Ordinary calculation | What is still supplied |
|---|---|---|---|
| Match a time history | Minimum over disk fillings | Fourier norm | Wave primitive, allowed changes of time, calibration of the action scale |
| Compare coherent squares | Length and signed area | Complex inner product | Two real invariants $n,m$ up to a passive basis change, the reference and coherent-state law |
| Read one photon | Nearest sign table | Optimize a measurement | Same mode Gram matrix, same priors, fair signs and quantum probability rule |
| Count questions | Zeros on the circle | Symmetric tensor powers | Chosen photon number, phase control and accessible measurement class |

For $m$ possible signal directions in $d$ complex modes plus a reference, the raw direction list has $m(2d-1)$ real coordinates before a common mode basis change, or $m(d-1)$ for real directions. There are $m-1$ independent axis weights. A single primary accuracy is predicted with no fitted readout parameter in the ideal model. The sign-table calculation uses up to $2^{m-1}$ opposite pairs as optimization variables. It can be more expensive than the ordinary measurement formulation. The elementary zero count really does avoid that optimization.

The minimum adds explanatory value for this restricted measurement problem. The scalar time distance alone failed. The boundary must retain orientation and a rule for how records are made. No part of this calculation selects an absolute $\hbar$, a microscopic irreversible detector or a definite count source from geometry. No observed deviation from quantum mechanics is claimed.

## Reproduce or resume

From the repository root in the [pinned environment](README.md#replay), run `python3 -B OpticalStates/verify_answers.py`. This replays Notes 50R–50Z in a disposable directory, covering 27 tables and nine figures. Each reader note links the literature screen, source commit, assumptions, derivation and checks. Next, keep three possible axes and two photons. Vary the signed area continuously at the same time-boundary distances. The degree bound alone cannot tell whether every allowed zero pattern can coexist in a complete measurement.
