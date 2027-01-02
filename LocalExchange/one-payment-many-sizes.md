# Why one payment can have many sizes

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-first-half-knows.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**What could make a detector pay once, and what could make it pay the same amount every time?** We can now separate these questions in a simple model. The difference matters because seeing one mark might tempt us to infer a fixed packet of action.

## Picture a meter connected to a battery

A sender chooses a plus or a minus with equal probability. The meter is meant to deliver one unit for plus and zero for minus. It can pay something before it knows the answer. It can add more later. It cannot withdraw anything. At each of several times we check how far its cumulative payment is from the target and square the error.

The signal contains a single excitation spread across time slots. A completely empty launch has to leave the load untouched. We give the receiver enough time at each reading to process everything it has stored.

**As soon as the meter starts paying, there is no further signal to wait for.** If the one excitation had all been in the future, the meter would have seen an empty beginning and stayed silent. In quantum language the two possibilities can be superposed. The first positive record removes the part with an empty beginning.

Whatever the meter planned to do next, it can now rehearse with local empty slots. Replace its planned sequence of levels by their weighted average and post it immediately. For example, paying .2 and later raising to .8 costs .68 over two equally weighted dates if the target is one. Paying .5 once costs .50. The saving is also .18 if the target is zero. [The same arithmetic works for any number of dates](payonce.md). Every optimum pays at most once.

That conclusion needs all the assumptions above. A second excitation carrying a later message makes a second payment useful. Limiting the power of the battery can force several payments. If a blank can start the meter, an early record need no longer rule out a later signal.

## Now hide the only difference in the last slot

Imagine eight equal early wave pieces, followed by one larger piece. The beginning has half the probability and the ending has half. Only the last sign changes. Both choices have identical intensity in every slot. If we keep the whole beginning and compare it coherently with the ending, we can identify the sign perfectly.

We care about speed too. Give the eight early readings a combined weight of one, and the last a weight of $9/32$. Before reading on, try choosing between using all the early pieces, saving them all, or using just some of them.

| What the receiver does | Average weighted error |
|---|---:|
| Save everything for the last comparison | .50000 |
| Read out every early piece | .50000 |
| Choose the best timing and one common jump size, allowing silence | .48734 |
| Use the first four pieces, keep the rest coherent and allow different amounts | **.47266** |
| Follow the last strategy but lose the stored phase | .51953 |

With the best variable load, a quarter of the launches pay .5 early. The other three quarters reach the final comparison. Mixing the saved part and the last piece gives a high or low estimate, .9714 or .0286. Each estimate occurs on three eighths of all launches. Each launch posts exactly once. **The same source and the same detector have three possible positive amounts.**

![Letting a common payment size vary between designs cannot eliminate the gap to a variable output within a design.](commonjump.png)

[One retained optical mode](onememory.md) between dates suffices even for two complicated pure waveforms. In this example a single number, how much probability we use early, determines the best rearrangement in time. [Fitting one jump size](commonjump.md) changes the best schedule. Reading the first five pieces and choosing .59861 comes within a ten-billionth of the best fixed-size score. When only the final answer matters enough, a common jump of one works perfectly for the final reading. At the opposite extreme, when the last sign matters very little, a jump of half can be optimal.

## What the controller was allowed to do

The [four-slot comparison](firstamount.md) uses a different pair, one already partly distinguishable halfway through. It isolates three questions. With equal priors the minimum early squared error is .15625 for an ordinary estimate, .18750 if the signal still has to be identified without error later, and .31250 if the final amount must be exact and nothing may be taken back.

If we relax the final requirement and charge three times the final error, [protecting the label](lastlabel.md) costs .27027 in total. [Allowing some confusion](amountonly.md) lowers the optimum to between .26488860 and .26489246. That reader sometimes starts before it has any evidence of a launch. [Requiring silence on blank inputs](darkload.md) raises the optimum to .30361. The most informative control is simply to send an empty input with the same clock and power.

For the nine-slot test [a measured blank rate](blanklimit.md) can replace the impossible demand to verify exact silence in finitely many trials. With an upper limit of 1% on false starts, every common-size reader still scores at least .48567 under the model. This statement concerns a cumulative meter reading. A counter that only says yes or no cannot measure that score. All numbers here are calculations or simulations.

## Does the geometry simplify the physics?

| Part | What the geometry saves | What we still put in |
|---|---|---|
| Waves in time | Two norms and one complex overlap at each cut replace a history of amplitudes in the optimization. One coherent mode carries the required information between dates. | Two known input waveforms, their prior, ordered access to the slots, one excitation and the squared-amplitude rule. |
| Shortest distance | Minimizing squared distance to a desired load gives the posterior mean. The time tradeoff for the shared beginning needs one scalar. | Two target levels, a clock and an externally chosen set of weights. The objective is an engineering choice. |
| Boundary and holography | A boundary record preserving the relevant phase and overlaps is sufficient for the calculation. An intensity-only record loses the sign. | A physical means of storing and recovering a phase. This is a limited compression result. It supplies no spacetime duality, shortcut for light or influence from the future. |
| Cost and action | The count of payments and the set of their sizes can be checked separately. | A calibrated load scale, power supply and record rule. Scaling both targets and readings by the same factor scales squared errors by its square. |

The shortest conventional calculation keeps the two unnormalized state vectors, mixes them on a balanced optical element in this example, squares the output amplitudes and posts the conditional probability of plus. The geometric account uses precisely those data and probabilities. It makes the memory requirement easier to see. It has no extra predictive advantage here.

**End-to-end decision.** Retire minimization of this particular error as a general origin of a common action quantum. It explains when a powered meter benefits from committing once. It assumes a single excitation and a rule for recording outcomes. It does not derive either. The [next assignment](../RESEARCH_PLAN.md) asks how much of that preparation can be checked with local measurements while keeping every launch.
