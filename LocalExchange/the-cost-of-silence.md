# What can three counters tell us?

[Previous guide](one-coin-eight-paths.md) · [Research plan](../RESEARCH_PLAN.md) · [Evidence and checks](README.md#research-record)

**We tried to simplify an experiment by trusting silence. It failed.** We then found a way to make a different test out of the pattern of silences and coincidences.

## First try to fool the instrument

Give one receiver one unit of light. Spread another .478 unit equally over seven other receivers. If each fires only upon receiving a whole unit, the record has one mark. All the other energy goes unnoticed.

In our earlier eight-path experiment, a [particular choice of amplitudes](priceofquiet.md) does this trick **before** we decide whether to recombine the light. The same receivers give the same recorded statistics as a single photon on every one of the sixteen interference settings. Even measuring the exact energy in the requested output misses the difference. To catch this extra light, we would need to measure more than the marks in that experiment.

## Change the actual direction being tested

Use three paths and a random optical mixer. It combines the amplitudes without changing their total power. Choose the mixer independently after the incoming wave is fixed. The three counters have the same threshold. Keep every trial.

![Single marks in blue, double marks in orange, blanks in gray. The colored areas limit the number of single reports.](threeports.png)

For a wave with one common shape, each point in the triangle represents a way to divide the action. Every point is equally likely per unit area. Brighten the wave to shrink the central region where all three counters stay quiet. The orange regions grow as two counters start going off together.

[At most six trials in seven](threeports.md) can have exactly one mark in probability. The best wave has just enough action for **three sevenths** of the total to trigger a counter. At that brightness, imagine 49 trials on average.

| Outcome | Expected number |
|---|---:|
| No mark | 4 |
| One mark | 42 |
| Two marks | 3 |
| Three marks | 0 |

The [proof](threeports.md#proof) allows arbitrary mixtures of wave shapes. Their distributions can be built from versions of this triangle with corners cut off. Those cuts never improve the optimum.

## A simpler rule hiding in the drawing

If you want no double or triple marks at all, how often must all three counters stay quiet? **At least one time in four.** More generally the side lengths of the little blank and double regions obey a [short inequality](quietpair.md). It works even when the brightness changes from trial to trial.

![The allowed region of blank and multiple probabilities, and what happens when we score only some blanks](quietpair.png)

An ideal single photon stays one photon as it passes through the mixer. At 82% detection efficiency the ordinary prediction is 82% single marks, 18% blanks and no doubles. That lies outside the shaded region. Counting only single marks would have missed the difference. [The proposed 40,000-launch decision](quietpair.md#a-decision-that-retains-zeros) includes small error allowances. No physical trials have been run.

## The remaining danger

A device with one slightly lower threshold could take all the marks from three exactly equal incoming powers. Electronics that hide a second firing could also give a false violation. The exact response and mixer assumptions matter.

The triangle is a geometry of **measured action shares**. It explains what a wave and three threshold detectors could do. Standard quantum mechanics predicts the one-photon outcome more briefly, once given a photon and an absorption rule. The geometric analysis has yet to derive those inputs.

[Counterexample with eight paths](priceofquiet.md) · [Three paths and arbitrary wave shapes](threeports.md) · [The complete tradeoff](quietpair.md) · [The larger question](../ONE_PULSE.md)
