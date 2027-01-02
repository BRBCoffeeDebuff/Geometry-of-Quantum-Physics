# What the whole run keeps

[One pulse](../ONE_PULSE.md) · [Previous guide](two-photons-one-start.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a source with seven output fibers. In each fiber it sends one photon with three possible frequencies. We label them 0, 1 and 2. The source promises seven copies of the same pulse, all sharing a single unknown start time. How could we check that promise?

Suppose we can inspect any six of the photons. We can interfere them, detect their frequencies or give them to someone with a better instrument. Every imaginable test on those six agrees exactly with the promise. We can even change which photon we leave out.

**The seventh photon can still change the verdict.**

## A difference that needs all seven

A second source prepares the same amplitudes except that it keeps only combinations whose sum is divisible by three. Within each retained total it preserves the relative phases. We average the common start time over one beat period in both preparations.

For any six frequency labels, just one choice of the seventh makes the sum divisible by three. That makes every set of six labels equally likely. There is a stronger fact. Two different combinations of the six that have the same sum need the very same seventh label. So their interference also survives exactly as in the promised preparation. Combinations with different sums have already lost their mutual phase in the average over start times.

![Compare the sum with and without the last photon](randompair.png)

Measure all seven frequencies once. If their sum is divisible by three, guess the second source. Otherwise guess the first. With equal prior chances, we are right half the time from the second source alone and another third of the time from the first. That makes **five chances in six**.

With every smaller sample exactly correct, [the proof](randompair.md) pins down all the remaining freedom. We may bias the three possible remainders in any proportions. That is all, within the time-averaged model. The calculation works for any consecutive band of equally spaced frequencies.

## Why save every count?

It might now seem enough to check the remainder. In an experiment we only know that the smaller samples look *close* to the ideal. A very small error there can hide a large one.

With two frequencies, the remainder just tells us whether the number of upper-frequency photons is even or odd. We can keep both equally likely, yet favor alternating counts below the middle of the distribution and reverse that pattern above it. When one photon goes unrecorded, neighboring possibilities mix and most of the change cancels.

For [a 256-photon example](oneomitted.md), the biggest difference in any event probability on 255 photons is about **2.5 percentage points**. An event depending on all 256 differs by **47.5 points**. It uses the count the apparatus already had before it reduced that count to even or odd.

## A simpler check on the whole run

Keep the whole frequency total. Repeat on fresh runs, sometimes using an instrument that chooses a random pair of photons. That instrument checks whether different ways of sharing the pair's total add with the expected relative phase and amplitude. It needs a coherent joint measurement. With seven photons on three lines, independent phase randomization leaves all frequency counts unchanged and fails this pair check four times in nine.

Why should pairs work? We can get between any two lists of frequencies with the same total by moving one unit at a time from one photon to another. If every pair always passes, the amplitudes agree along every step. The full total then tells us how often we use each such group of lists. [A quantitative version](overlapclock.md) bounds the error when the checks sometimes fail. A missing line in the frequency band can block those steps and break the inference.

The bound applies to any measurement made without a correlated launch clock. We assume the photon number in each arm, the frequency band and the instrument response. We allow arbitrary correlations among the photons. Testing a pair costs less in the number of arms involved, but needs tighter error control than a larger joint test.

## What the geometry explains

Conventional quantum mechanics gives a short calculation. A time shift multiplies each list by a phase depending only on its total. Averaging the shift cancels terms joining different totals. Projection probabilities then give the test results. Geometry supplies a useful picture of what survives that calculation. Equal-total alternatives span a space in which the relative directions remain observable.

This distinguishes timing information from a literal shorter route for light. It also gives the [boundary reconstruction question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) a concrete warning. Even perfect access to all smaller parts of a preparation can omit a global measurement. We have identified what additional data suffice in one optical model. We have no derivation of gravitational holography, an individual detector outcome or the amount of action transferred.

**Next question.** With many photons, how precise would the pair check need to be? The current proof charges one error allowance for every possible pair. A sharper estimate would tell us whether checking a few randomly chosen arms is practical.
