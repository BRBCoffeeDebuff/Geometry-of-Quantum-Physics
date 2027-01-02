# What does a clock spend when it reads light?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-clock-can-keep.md) · [Research plan](../RESEARCH_PLAN.md) · [Proofs and replay](README.md#research-record)

A flash of light contains two colors. The high color can start on a crest or a trough relative to the low one. Give the receiver a small clock with two energy levels. It must answer before the next flash arrives. Try two questions.

1. **Was that a crest or a trough relative to the starting clock?**
2. **Did the choice change since the last flash?**

Assume that the source chooses independently by fair coin and keeps its choices secret until the receiver finishes. The pulses share the same timing reference. The second question needs only the relationship between neighboring pulses. The first depends on preserving a reference to the start. That difference matters even if the clock's energy distribution never changes.

## A clock that looks fresh

For sixteen pulses the best schedule in our model starts gently and reads the last pulse strongly. You get **61.15%** of the first kind of answer right on average. Reading as strongly as possible every time gives **55.31%**. With a fresh clock on every pulse you could get **75%**.

![A gentle start preserves more clock coherence for later. The probability of measuring the upper level remains one half.](clockreuse.png)

Stop the planned sequence at any pulse and check the clock energy on separate runs. The two levels still occur equally often. What has been lost is the ability of the two levels to interfere. Checking the clock energy during the sequence would itself disturb that ability.

The [proof](clockreuse.md) gives a quick estimate for a long sequence. Subtract the number of wrong answers from the number of right ones and average over many sequences. The largest possible advantage grows like the square root of the number of flashes. So the fraction right approaches a coin toss.

## What the next flash can supply

The second question changes the result. Each pulse can leave some of its own phase in the clock for the next comparison. Start the clock on its lower level with no initial phase. For three flashes there are two comparisons. The [best immediate answers](nextsign.md) average **72.00%** correct. Store all three waves and report later, and **75%** is possible. The timing of a mark is part of the physics.

For an indefinitely long sequence, one simple setting gives **69.25%**. Let the clock keep an extra internal direction at each energy and it can reach **69.32%**. That small difference disproved our guess that one fixed mixing angle was best. The [upper bound](relaylimit.md) is **70.20%** in the long run, even allowing a large memory at each of the two energies and choices based on earlier answers. The precise optimum remains open. Our proposed experiment cannot resolve the small improvement.

## Follow the energy

Where might a phase answer tell us something about energy? First arrange **full capture**. Measure what the detector stores. Send each color separately, then prepare both together. The clock can supply some of the energy or take some away. Suppose each single color yields the other color's energy band on one run in ten.

* With three equally populated coherent clock levels, the [best contrast](tworeceipts.md) is .4761, or 73.80% correct. Contrast means the fraction right minus the fraction wrong. Simply multiplying two separate limits gives .4000 and fails even for an explicit conserving receiver.
* With four levels populated in the ratio 1 to 99 to 99 to 1, plot the [two energy histograms](depositpolygon.md) together. A single polygon gives the sharp contrast .4894. Looking at either histogram by itself would permit more than .59.

Now let an outgoing wave leave the detector. Take two otherwise identical receivers. After the phase comparison, let one put one unit of energy in a storage element. Let the other put only a quarter unit there, sending the additional three quarters out with the wave. Both can print exactly the same labels. Even the final state of the clock agrees for every history.

![Two phase comparisons cannot see where the energy went. A calorimeter measuring the storage element can.](missingheat.png)

This [counterexample](missingheat.md) works even for zero retained energy. The limits on the **phase questions** still hold under the stated restrictions. An independent measurement of retained energy is the simplest way to distinguish the two devices. If actual stored energy was what we measured all along, the two devices were distinguishable all along too.

## What geometry explains

Draw the two alternatives that leave the same energy outside the clock. They can interfere. When the outside energies differ, their outgoing states are orthogonal and the cross term disappears on ignoring the outside. In the two-level example the lengths of the components that stay and exchange are the cosine and sine of one angle per input direction. Those two angles bound how much phase we can read today and leave for tomorrow.

The conventional calculation multiplies the amplitudes for each common output and sums them, taking squared magnitudes for probabilities. A two by two density matrix describes the simplest continuing clock with three real parameters. In the symmetric planned example the populations are fixed, leaving one real coherence and one mixing angle per slot. The geometry makes this calculation smaller. Both descriptions need the two matched spectral envelopes, the gap, the sign preparation, the clock state, the energy-conserving contacts, the deadline, and the probability rule. The single-color tests add two independently measured exchange rates. The independent calorimeter needs an energy scale, a read time and a noise calibration. No clock score fixes those numbers.

The gap unit here is $\hbar\Omega$. The action scale $\hbar$ entered with the source and clock. A [distance between wave histories](what-sliding-loses.md) describes how a time shift changes a wave. A [surface with fixed boundary data](what-one-delay-fixes.md) represents continuous action. Neither calculation forces a particular energy to stay in a receiver. Any holographic explanation using only these phase reports faces the same two-receiver example. A richer boundary measurement might track the escaping energy. There is no evidence here that light takes a shortcut through spacetime.

The [original router](../PhaseRouting/FollowUp/README.md) has a related limitation. Which output is favored and how much was transferred are separate questions. Even a convincing model of interference still owes us an account of one irreversible mark, the source of its energy and the scale of its action.

## What a test would cost

These are six proposed tests with simulated data. The linked notes give separate controls, error budgets and rules for missing results. Each row counts independent launches or independent blocks. Within a block the pulses can be correlated.

| Test | Independent sample | What would warrant rejection under its assumptions | Upper sampling risk |
|---|---:|---|---:|
| [65E](tworeceipts.md) | 100,000 per preparation | Excess over the calibrated three-level inequality above .06 | $2.1\times10^{-30}$ |
| [65F](depositpolygon.md) | 100,000 per preparation | Excess over the four-level inequality above .06 | $2.2\times10^{-34}$ |
| [65G](clockreuse.md) | 20,000 blocks of 16 | Original sign contrast above .298014231 | $e^{-36}$ |
| [65H](nextsign.md) | 100,000 triples | Mean adjacent contrast above .470043149 | $e^{-28.8}$ |
| [65I](relaylimit.md) | 30,000 blocks of 32 | Mean adjacent contrast above $.404+.383/31+.03$ | $e^{-8.64}$ |
| [65J](missingheat.md) | 1,000 triples | Fewer than 700 first readings above .75 for the one-unit model | $e^{-149}$ |

Adding the six bounds gives less than .000177 for any false rejection **if** all six assumptions and bias allowances hold. Add the risks of the calibration guarantees failing. Exploratory searches and broken controls do not count as independent discoveries. All predictions use standard coherent evolution. No apparatus has been tested.

**Next experiment to design.** Can we read a conserved total and the final clock on the same event, bound the escaping energy and infer a range for the retained amount? Check what the measurement itself does to the interference before calling it a detector test.
