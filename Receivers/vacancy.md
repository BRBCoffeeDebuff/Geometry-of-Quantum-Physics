# 32T · Checking the source can change what arrives

Imagine two ways to check a source. Use separate copies to find out how often a seat below the original edge is empty. Or ask that question on **every** launch, then measure the wave. Keep both answers. Does it matter?

For a particular single wave with two energy steps on average, the ideal results in a gate covering 1/32 of a period are

| Procedure | Vacancy probability on a check | Single quantum anywhere | Single quantum inside |
|---|---:|---:|---:|
| Check separate copies | 5.48% | 100% | 12.47% |
| Check each copy before timing | 5.48% | 99.06% | 7.51% |

![Effect of checking vacancies on the arrival profile](vacancy.png)

The check creates a record of which part of the wave was present. Those two parts can no longer interfere in the unconditioned timing signal if their records are distinguishable. The check leaves the distribution of energy unchanged. In the model the intact wave aligns the weak high-frequency crests with the fundamental. Reversing the weak tail changes the timing without changing the energy or vacancy probability. A mixture already lacking coherence between the two parts gives no change on checking.

## How clean is clean enough?

[The earlier ceiling](energygate.md) counts at most three times the gate fraction at this mean energy **if the original sea is full**. A small vacancy probability does not justify applying that limit unchanged. At the same mean budget let $a$ be the gate fraction and $\epsilon$ a calibrated upper bound on the probability of any vacancy. A safe upper bound for the intact rate is

$$
(\sqrt{3a}+\sqrt{\epsilon})^2.
$$

After a binary vacancy check the corresponding bound is $3a+\epsilon$. These are addition of amplitudes versus addition of probabilities. Both use all trials. The simple bounds can be loose and are capped at one.

For increasingly narrow gates the important comparison is with the **width of the gate**. An error probability much smaller than the gate fraction becomes negligible on this scale. An error that tends to zero more slowly can still support an ever higher ratio of probability to gate fraction. The [proof](vacancy-proof.md) gives the leading growth at fixed mean energy and constructs a failure case even for an incoherent mixture. A rare trial can spend an unusually large amount of energy on fast oscillations. A fixed maximum energy stops the growth.

## What could be measured?

Compare independent, randomly assigned preparations in two arms. In one perform only a joint number and time measurement. In the other first correlate an auxiliary bit with whether **any** vacancy exists below the original edge. Read it without resolving which level is empty, then apply the same analyzer and count both answers in the denominator. Measuring every level would cause additional disturbance. Separately calibrate the bit on known states, verify energy and transmission in each arm, check phase drift and timing offsets with a matched delay, and measure background, missed and misclassified singles. Use an already dephased mixture as a null control. An uncontrolled check could heat the device or erase more information than the model assumes.

With .9 joint efficiency the predicted intact minus checked contrast is .04458. At 32,768 independent preparations per arm, reject equal rates above .02 contrast with combined absolute bias at most .005. The two-sample Hoeffding bounds are .000629 for false rejection and .00000350 for missing the ideal effect. The [synthetic counts](vacancy-test.csv) give .04660. Such a contrast would challenge a noninvasive classical mixture model with the calibrated readout. Conventional quantum mechanics predicts the contrast. A classical wave with a disturbing probe could also lose interference.

## Record and decision

The [prior work and comparison](vacancy-protocol.md) distinguish a general bound on leakage coherence from the more informative bound for a rare event. [Code](vacancy.py) checks [occupancy projections](vacancy-hops.csv) by fermion hops and [gate integrals](vacancy-step.csv) by two representations including the held-out 37th fraction. The tolerance is $10^{-8}$. [Width scan](vacancy-data.csv) and [rare mixture](vacancy-rare.csv) test different preparations. The latter approaches its leading logarithm slowly. The proof establishes the limit. [Replay](README.md#replay).

**Decision.** Keep population and coherence as separate calibrations. Measuring an error can be an intervention even without discarding a record. The geometry of adding vectors is enough for the finite bound. The physical cost remains a known energy ladder, correct number selection, a time reference and a controlled measurement. Now ask how the one-quantum result changes as the harmonic spacing goes to zero and real detectors miss slow modes.
