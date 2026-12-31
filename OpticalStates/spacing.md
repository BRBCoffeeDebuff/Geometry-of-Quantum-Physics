# 38Q · Can a clock force a common spacing?

[Research plan](../RESEARCH_PLAN.md) · [What was already known](spacing-protocol.md) · [Proof](spacing-proof.md) · [Finite test](spacing-test.md) · [Numerical audit](spacing-check.md)

**Yes, if one bounded phase comparison must identify zero perfectly for every possible combination of inputs.** This is a restriction on what such a clock could measure. It leaves open whether nature supplies that clock.

Imagine a receiver that asks just one question. Is the total zero? Different parts of the receiver experience different fractions of a phase turn. At zero input they all agree. At any nonzero allowed input the arrows must cancel exactly so the clock never reports an empty pulse by mistake.

Let the same clock work for one pulse, two pulses, three pulses, and so on. No separate settings for the different sources. Their contributions to the phase generator add. We do **not** prescribe an integer spectrum or a period.

## Try three pairs of inputs

* **1 and 2.** All positive sums are whole numbers. Spread the phase settings uniformly over one turn. The arrows cancel at every positive sum.
* **1 and 1.5.** All sums are multiples of a half. Two turns work. Even though a half by itself never occurs, one turn cannot do the job.
* **1 and $\sqrt2$.** Every different pair of counts gives a different sum. With more pulses the number of required cancellations grows quadratically. A fixed phase range only allows linear growth. No finite range works.

![Thirteen equally spaced settings repeat the empty answer at 13. A continuous turn avoids this but misses some noninteger inputs. The necessary span grows without limit for 1 and the square root of two.](spacing.png)

The [theorem](spacing-proof.md) covers any set of nonnegative contributions. If any bounded range works, all contributions are integer multiples of a common step. The shortest possible phase range is one full turn divided by the largest such step. Some multiples may never occur. This result fixes no numerical value in joule seconds.

## What is doing the work?

The usual quantum calculation averages the phase factors and takes the squared magnitude. The geometric picture of cancelling arrows gives exactly that formula. The additional idea is to run it backward. Instead of assuming a periodic clock to get discrete frequencies, ask how many cancellations one receiver can produce. **Requiring it to work unchanged when systems are combined** makes the difference.

A bounded range is stronger than a finite average or a finite variance. A [known counterexample](spacing-proof.md#what-breaks-the-conclusion) uses a distribution extending arbitrarily far on both sides, with finite second moment. It cancels *every* input above a gap, including a continuum. Two separate clocks can also test two incommensurate contributions individually. A finite set of trials cannot establish an exact arithmetic law.

## What has been measured?

A phase coupling can leave all the light in the input while changing its phase relations. A complete swap puts the light into a second oscillator. Resonant atoms can take out one excitation and stop. These are three different physical operations. They can agree on the probability of a blank for a suitable input set. [Compare their costs](spacing-proof.md#one-bit-different-physics).

In particular, a shared clock does not select one receiver or deposit one fixed unit of action there. Its common step is a property of the allowed phase shifts. Turning that step into action requires an independent relation between generator, frequency and energy. The final test of the pointer is still an assumed measurement.

[Thirteen-input experiment](spacing-test.md) · [Data](spacing-data.csv) · [Code](spacing.py) · [The earlier integer clock](../Fields/probe.md)
