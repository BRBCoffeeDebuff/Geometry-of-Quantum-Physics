# What a clock hides inside one tick

[Research plan](../RESEARCH_PLAN.md) · [Ten travel times](ten-travel-times.md) · [Programs and replay](README.md#replay)

Suppose a delay line has 100 settings in steps of 10 picoseconds. You send a pulse through a randomly chosen delay and ask whether a detector can tell if you added another 4 ps along the way. A precise clock gives the answer immediately. Subtract the known starting time and divide by 10. The remainder is either 0 or 4.

Making the list longer will not remove that clue. Changing the time written in the log after the detector fires will not help either. What happens if the light **actually travels** for a little more or less time before reaching the detector?

## When the clue fades

![As the physical jitter scale grows from two to eight picoseconds, the peaks on the arrival time ruler practically disappear.](delaymenu.png)

Look at the two orange traces. One is shifted by four picoseconds. The visible peaks make it fairly easy to separate them. With more random variation the blue traces overlap almost completely. The ends of the full time range still give some information away.

For a bell-shaped adjustment of a specified size the largest possible change in a reader's probability of answering yes is about **0.4 percentage points**. We can bound it by looking at the remainder on a single tick and allowing for the two ends of the ruler. The [calculation](delaymenu.md) works for a specified class of shapes. A different pattern with exactly the same variance can give away the route with certainty.

## A harder check

Suppose we measure the fraction of adjustments in each of eight bins. In each bin we also measure the mean time and its mean square. We even imagine getting all 24 numbers exactly right. Is that enough?

![The first panel shows matching bin probabilities. The second shows the separation between two arrivals when the timing distribution contains narrow peaks.](finitemeter.png)

**No.** Put four very narrow peaks in each bin. Adjust how often the clock uses each peak until all 24 numbers agree. We found a positive set of weights. A shift can now put every peak into a gap. For the ten travel differences in [our example](finitemeter-gap.csv), timing error below 25 femtoseconds suffices for a reader to tell the two appearances apart. A clock with larger errors can make mistakes.

We could add a ninth bin to expose this particular example. The [general proof](finitemeter.md#the-calibration-obstruction) says that for any fixed finite list of bounded averages on one launch, there can be a different smooth pattern that passes them all. It needs increasingly fine resolution, and it does not work for exactly coincident paths. A physical bound on what the detector resolves could change the answer.

## Why this changes the experiment

The [seven-setting experiment](twotimes.md) relies on the same light reaching a reader in two ways. If each reader can tell those ways apart, it can identify the setting locally. Give every reader the same random number before the experiment begins. For each setting write a table that assigns some numbers to each receiver and the rest to silence. Once the reader recognizes the setting, it checks the table and answers only if its own number comes up.

That simple imitation copied the seven predicted spatial count distributions, including missed launches. It used the desired probabilities to build the tables. It doesn't explain where the probabilities come from, copy all timestamps, or transfer a specified amount of energy. The example uses idealized classical readers and a chosen input. The calculations are simulations and proofs.

The proposed separation between about five errors and at least 13.77 errors per hundred launches therefore **requires additional physical evidence**. A finite list of clock averages alone cannot establish it against such readers. The calculation for a known physical distribution remains useful. The claim that those calibration measurements suffice has been retired.

The next question returns to the underlying geometry. Two slightly translated pulses can be extremely close as waves. What physical law would force a detector to give them nearly the same answer?
