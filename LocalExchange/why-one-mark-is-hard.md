# What can one mark tell us about the route?

[End-to-end plan](../RESEARCH_PLAN.md) · [Previous step](what-the-first-mark-keeps.md) · [Proofs, data and replay](README.md#research-record)

**First try to make a single mark. Then take part of the light away.** This change of experiment separates two explanations that look exactly alike when all the light reaches the receiver.

## Three arms, one ruler

Think of three detectors getting 61%, 27% and 12% of the intensity. On a ruler of length one, give the first detector the left 61% and the second the right 27%. Choose a point uniformly. Each can tell whether the point falls inside its own segment without knowing the other one's share. The third detector simply waits. It makes a mark unless an earlier mark has stopped it.

The remaining space is exactly 12% of the ruler. Every detector gets the right chance, provided the stop arrives in time. Shuffle the jobs and use [two coordinated clocks](endpoints.md) to reproduce even the first arrival times of the rotating wave. The exact stop delay allowed by that particular clock is about 27% of the gate. The [older two-active-arm plan](unequalclock.md) failed when all three were lit.

This is a useful control. A convincing match to outcome probabilities and waiting times does not identify a unique geometry.

## Close one shutter

Choose a pair of the three stations at random. Give each half the incoming intensity. Sometimes block one of these paths after the split. Count the fraction of **all** launches with at least one report, including background activity anywhere.

| Ideal comparison | One path open | Both open | Increase |
|---|---:|---:|---:|
| Rotating reference | 75% | 100% | 25 points |
| Ruler | 66⅔% | 100% | 33⅓ points |
| Splitter sending one hidden marker | 50% | 100% | 50 points |
| Single photon | 50% | 100% | 50 points |

Why can the first two rows never reach the last two, even with faster clocks? Suppose that under the same hidden conditions, lighting only A produces no reports anywhere. Suppose the same is true for B alone. If each reader has the same local experience whenever given half intensity, neither can be first when A and B are lit together. The dark reader stays silent too. Counting the three possible pairs gives [the one-third ceiling](shutter.md). No timing resolution inside the gate is required.

![How the probability of a report changes when one shutter is opened.](shutter.png)

The quantum calculation needs just one fact about the chosen input. Blocking one path of a balanced one-photon state removes the excitation on half the launches. A fair hidden marker sent from the splitter survives the same test. It changes the premise because two locally identical intensities may now carry different instructions. This experiment cannot exclude every local model.

## Does the marker take the shortest path?

Keep both waves through recombination. Otherwise the phase in the unmarked path could not affect the final interference. The question is how much the marker must move while the waves evolve.

Four equal intensities on a ring can carry a phase advancing by a quarter turn from site to site. At every instant a stationary marker placed uniformly gives exactly the right site probabilities. Its distance traveled is zero. Open a link and the answer changes.

![Opposite quarter turns lead to opposite population changes after the ring is cut.](ringcurrent.png)

The right half initially gains probability for one phase direction and loses it for the other. On the open chain the only remaining connection between the two halves must supply that current. If motion on that connection cannot change instantaneously when a distant link is removed, the current was already there. [The proof](ringcurrent.md) gives exactly how long a cycle must be for this argument to work at a fixed range of influence.

Shortest travel inferred from a sequence of intensities can miss circulation. Measuring the cut wave confirms a prediction of ordinary wave dynamics. It says nothing by itself about how far an individual hidden marker traveled.

## What would a clock attached to the marker show?

For the entangled pair in [the next comparison](hiddenorbit.md), the local arm at every instant is as random as a fair coin. The history of the least-moving marker depends on the other laboratory's analyzer. One setting demands a change of side in half a turn, another allows the marker to stay still. A faithful local log of those movements would reveal the distant choice. Ordinary measurements of the two endpoints change the experiment and give the same local result for both settings.

A sharper question is whether an imperfect sensor could reveal just **early or late**. For a marker repeating the same switch phase on each half turn, any common local readout whose distribution is completely independent of the distant angle must erase that timing information. [The finite-precision limit](quietphase.md) explains why a null scan is less decisive. If the answer rate can vary from 49% to 51%, the best possible guessing accuracy is about 62.87%. Some finite scans miss variation entirely.

## End-to-end assessment

| Question | What the geometry adds | What is still supplied |
|---|---|---|
| Which port and when? | Two ends of a line suffice for three normalized intensities. | A shared random point, ordering, clock law, inhibition and access to intensities. A conventional arm measurement plus a calibrated delay is shorter. |
| What does minimum distance explain? | A cut distinguishes local current from the least transport compatible with snapshots. | The wave equation, its squared intensities, the physical links and a single marked location. |
| What could be recorded? | A bound connects guess accuracy to variation with a distant angle. | A particular hidden history and a common readout rule. A fixed quantum sensor already predicts the same local probabilities. |
| Why one fixed amount? | None of these rules sets it. | A source, a universal scale relating energy and frequency, a transfer law and a lasting record. |

The [time and holography program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) studies distances between full wave histories and their boundary descriptions. A minimum for extending a history and a minimum number of jumps are different mathematical operations. Neither establishes an extra physical time direction, a shortcut through space or a fundamental unit of action. A common rescaling of the classical field and reference leaves normalized decisions unchanged while rescaling the available action.

**Next discriminating question.** If the marker draws a fresh switch time on each pass, the record contains more than one random angle. Does the timing restriction survive? Require the same one-time correlations and retain the full local record, including missed events.

These are conditional proofs and simulations. No new laboratory measurement or departure from quantum mechanics has been established.
