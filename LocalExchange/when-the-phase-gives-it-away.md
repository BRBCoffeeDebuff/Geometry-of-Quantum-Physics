# When the phase gives it away

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-receiver-had.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**If half a light signal has arrived, can a detector already be certain which signal it is on half the trials?** Try this with a single photon spread over sixteen equal time slots. There are two possible patterns. In one, all the phases line up. In the other, the phase turns a sixteenth of a circle at each step.

There is no difference in the brightness of any slot. In the first slot the signals are identical. By the end they are perfectly distinguishable. At the halfway point the earliest error-free receiver can give a final answer on just **17.96%** of launches. A detector that bets on an answer can call more of them correctly, at the price of some wrong answers.

![A phase polygon and how quickly the correct label can be reported](earliestcolor.png)

## Draw the answer

For each slot that has arrived, draw an arrow pointing in the direction of the phase difference, one sixteenth of a unit long. Put the arrows head to tail.

1. Measure how far the pencil traveled.
2. Measure the straight distance back to the start.
3. Subtract the second length from the first.

After eight arrows the first length is .5 and the second is about .32036. The difference .17964 is the largest probability of a correct label without errors. After all sixteen, the polygon closes. The pencil has traveled one unit and is back at the start. The answer is certain.

[One optical mode kept between slots](earliestcolor.md) suffices to achieve the entire curve. Imagine holding back just the part of the wave still needed for a later interference test. Ordinary quantum theory gives the same calculation. The two partial waves have a common overlap. An error-free readout has to leave that overlap in its unanswered part. The largest identifiable portion is the incident probability minus the magnitude of the overlap. The drawing makes that calculation easy to remember. It uses the quantum rule for distinguishing two states.

## What if we choose the signal itself?

For steady light and a bound on how fast relative phase can change, a circular arc puts the end of the walk as close to the start as possible up to one turn. The straight-line distance in this picture measures what is still ambiguous. It has no units of physical length.

Allow a dark gap while the phase clock keeps turning. [Two equal flashes](fastphase.md) half a cycle apart can now finish earlier. If delivering the light takes at least .60 of a cycle at maximum brightness, two .30-cycle flashes starting at zero and .50 finish by .80. Every arrow in the first has an opposite partner in the second. For [three patterns of one harmonic clock](manyflashes.md), use three .20-cycle flashes one third of a turn apart. That takes .8667 cycles of the basic clock. The third pattern can turn twice as fast as the second.

A clock that can reset its angle during a gap changes this answer. Distinct paths, polarization, within-slot frequencies and even a wire identifying which preparation was selected can change it too. A good test must audit what the receiver actually gets.

## A correction to the simple picture

The regular arrangement looks especially attractive until we charge the fastest pair of signals for its actual speed. Give **every pair** at most one relative cycle per second. Keep the same peak brightness, requiring .60 seconds to deliver the light. For four signals we get the following results.

| Choice of phase controls | Duration | What is established |
|---|---:|---|
| [One clock at four equally spaced harmonics](manyflashes.md) | 2.40 s | Shortest in that restricted family |
| [Four patterns of plus and minus signs](phasebudget.md) | 2.10 s | Explicit faster construction |
| [Turn one phase during each pair of flashes](pairedflashes.md) | 1.80 s | Still faster, verified by all six pair overlaps |
| Any allowed program | More than 1.65 s | Strict lower bound. Exact minimum open. |

The last result was easy to miss numerically. At 1.65 the calculation of a single averaged return nearly allowed perfect separation. Forcing it to work exactly restricts when the source can shine. It would also force the four phase components to keep moving in the same two groups. Four independent signals cannot fit into that two-dimensional space. This is an example where keeping the actual geometry tells us something an averaged number misses.

## Why the amount is a different problem

Suppose the detector reports an energy of either one unit or half a unit depending on which color arrived. If those readings identify the preparation perfectly, the detector must have had enough information to distinguish the possibilities at the time the amount became final. Two well-separated colors can carry that information inside a single slot. The two phase patterns at the top of this page were deliberately chosen to have no such clue. A temporal mode name alone does not specify a sharp energy.

A [receiver with a spare energy store](sparecolor.md) can reproduce both chosen amounts by spending less at the lower color. In the ideal uniform timing example it then has to retain or divert at least a quarter unit on average at the lower color. Testing that prediction needs a full account of work and leftover energy. The model takes both target amounts as inputs. It explains neither their ratio nor the universal value of action.

## End-to-end assessment

* **Geometry.** The polygon turns two phase histories into an exact rule for the earliest reliable answer. The four-signal proof puts a limit on all programs with the specified rate and brightness. A physical experiment could use [one recombined output](phasebudget.md) to test a bound without identifying every waveform.
* **Simplicity.** For two patterns we need the common slot weights and relative angles. The ordinary overlap calculation uses exactly the same inputs. The picture simplifies the explanation. It neither eliminates the quantum measurement assumption nor explains which individual trial ends at which port.
* **Time and holography.** The walk lives in a plane of phase comparisons. The time axis is an ordinary launch clock. A [boundary account of the field](fronttrace.md) must preserve enough of the phases to recover the tested overlaps, and still needs a rule connecting the field to a load. This work gives no evidence for a shortcut through another time dimension or for a required holographic mechanism.
* **Evidence.** These are mathematical results, simulations and proposed experiments. There is no demonstrated deviation from standard quantum physics. The next useful question is how much imperfect overlap the four-signal impossibility result can tolerate. Real instruments cannot certify that an overlap is exactly zero.
