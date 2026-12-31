# 29S · Three marks rule out a simple law of selection

[Research plan](../RESEARCH_PLAN.md) · [Literature and test design](distance-protocol.md) · [Proof](distance-proof.md) · [Reproducible table](distance-data.csv)

**The total angle between two possible records does not say how many independent things are keeping the record.** That distinction matters even for an otherwise ideal, reversible apparatus.

Here is the idea we tried. As marks on a surface become easier to distinguish, perhaps a single outcome becomes permanent more quickly. Make the strength of this effect depend only on the distance between the two possible marks. If six independent patches each reduce interference a little, let their effects multiply. Can both rules apply continuously as we wait?

The answer is **no** for this model. Three arrival times and two real components per mark expose the problem.

## Draw the three arrows

A wave arrives at A, B or C, or in a coherent combination of them. Each possible arrival turns a pointer to the corresponding arrow. After a wait, undo the known pointer rotation and recombine the wave. If nothing else happened, the undoing is perfect. Measure how much interference survives. Contrast one means a perfectly bright matched output, zero means bright and dark are equally likely.

Choose the same angle from A to B and from B to C. The squared overlap, the square of the cosine of that angle, is about 0.618. From A to C it is about 0.0557. The useful trick is that the second number is **exactly the sixth power of the first**.

![Three arrows and a contrast comparison. Six independent patches predict 53.14 percent, less than the 62 percent minimum for the outer pair of three marks.](distance.png)

Now compare A with C on one pointer, or B with C on each of six separate pointers. Their total squared overlaps match. A rule that sees only the total distance must give the same contrast in both experiments.

* Suppose a neighboring comparison on one pointer retains 90% contrast. Six independent patches then retain $0.9^6=53.1441\%$.
* A consistent response to a wave spanning all three times requires **at least 62%** between A and C. One way to see this is to draw three new arrows representing the surviving correlations. If the first two and last two make angles of at most 25.84° each, the outer ones cannot be more than 51.68° apart.
* Assigning 53.1441% to the outer pair would predict a probability of about **−1.13%** for one output of a three-port analyzer. That rules out the combined assumptions before building anything.

There is no need to assume a particular clock rate. [The finite proof](distance-proof.md) rules out even a slow start to the effect. All three possible pointer marks have nonzero mutual overlap.

## Two ways to repair the model

**Use the actual pieces of the detector.** Let each independently coupled patch contribute a rate proportional to one minus its own squared overlap. Add those rates. This model distinguishes the two experiments and retains the 53.14% result for six patches. It needs a physical specification of the independent couplings.

**Use the state of the whole surface.** Apply the same rate law once to the total squared overlap. This gives **77.07%** for both experiments at the same single-pointer calibration. A common fluctuation of the apparatus can implement this response. Independent contributions from each patch have been abandoned. The proof shows this is the lowest outer contrast for a continuous, time-homogeneous, dimension-independent distance law at this calibration.

Both alternatives are ordinary dephasing models. The arrow picture identifies the missing physical input. The conventional calculation multiplies each off-diagonal element of the wave's density matrix by its surviving contrast and checks positivity. Identifying this loss with the actual selection of one result is a further hypothesis. In fact, random phase noise alone gives the second prediction.

## A possible test of the detector

Use a two-time source and a controlled pointer rotation on either one or six calibrated two-level registers. Hold for the same duration and undo the rotations. Apply the same four-phase recombination as [29R](patch.md), using a fair sign for every missing or out-of-pair result. Bright is +1, dark is −1. Scramble the order of arrangements and isolate the analyzer setting from the recording device.

In each block toss a fair coin. On heads record one sign from the six-patch apparatus. On tails take six fresh single-patch launches and record **minus the product** of the six signs. Independent composition gives fair odds on the final sign without fitting the one-patch value. The calibrated common-rate example predicts positive signs in 55.98% of blocks.

[Primary design](distance-cost.csv) · Count at least **733 positive signs in 1,370 independent blocks** to reject exact multiplication. Expect 4,795 launches and allow up to 8,220. Conditional on absolute bias below .003 in the final positive rate, the one-sided size is under .01 and the worst-case power exceeds .95 for the stated alternative. A null constrains this difference at the achieved sensitivity. It cannot establish independent physical causes. All other variants are exploratory.

**The calibration cost is the main weakness.** A conservative direct check against trusted reference responses can require over four million calibration shots per sign type. A fluctuating coupling shared within a six-patch launch can also trigger the test, and a missing patch can hide the signal. See [controls and budgets](distance-proof.md). An engineered analogue is the first practical comparator. No experiment has been run.

## What this says about light and geometry

The marks are points in a space of states. The physical time here is the measured wait before erasure. The argument neither assumes nor establishes a new shortest route through a time space. Its lesson for holography is specific. The total distance between two surface states can discard the way the information is distributed across physical interactions. A real detector theory needs to specify which of those interactions matter.

A universal action step, a reason for a single result and the origin of the probability rule all remain open. The next question is how often a perfectly readable outcome **could** already exist given an observed reduction of contrast.

[Solver](distance.py) · [Figure](distance_plot.py) · [Patch counts](distance-copies.csv) · [Powers](distance-powers.csv) · [Random cases](distance-random.csv) · [Numerical steps](distance-step.csv) · [Sampling](distance-sampling.csv) · [Calibration](distance-calibration.csv) · [Synthetic trials](distance-trials.csv)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/distance.py
python3 -B LoopPhase/distance_plot.py
python3 -B LoopPhase/verify.py
~~~

[Versions and replay](README.md) · Seeds 2912191–2912194. Direct identity tolerance $10^{-9}$. Statistics from simulated trials, sampling uncertainty and solver errors have separate roles in the [technical note](distance-proof.md).
