# Did the detector keep its answer?

[One pulse](../ONE_PULSE.md) · [End-to-end plan](../RESEARCH_PLAN.md) · [Research record and reproducible checks](README.md#research-record)

A detector displays a zero. You look away for a second, then look again. Still zero. Did anything happen?

Imagine repeating this comparison on a resting detector, including trials starting with a one. The answers a second apart agree **75%** of the time. Here are two possible explanations, each a simulated equilibrium detector. They agree even if we keep every possible sequence of three answers taken a second apart.

| Over one second | First detector | Faster detector |
|---|---:|---:|
| Kept its answer throughout | 62.13% | 33.86% |
| Switched and returned | 12.87% | 41.14% |
| Ended with the other answer | 25% | 25% |
| Average number of switches | 0.59 | 4.86 |

![The visible agreement stays fixed while more switches are missed](insidebit.png)

That distinction matters for a theory of measurement. Even when two observers agree on what they saw, we still need to explain how the mark formed and what held it in place.

## First separate the wave from the memory

Start with the [same wave and writer](what-two-records-prove.md). The memory reports the correct path on 80% of calibration trials. Give it a second bit at a fixed temperature and let them exchange energy. On the next tick either bring in a fresh partner or use the same one again.

Every measurement on the memory after one tick agrees between the two versions. By the second tick the success rates are **66.875% and 57.5%**. By six ticks the reused partner has brought the record all the way back to 80%. [One line of conventional dynamics](keptbit.md) explains the difference. Fresh partners multiply the remaining signal each time. Reusing the partner adds rotation angles before squaring the amplitude.

A detector in the middle of writing can also leave an internal gate shut. That gate may take time to open. We found an ordinary thermal example that violates a proposed relaxation test for exactly this reason. A freshly written detector and a naturally resting one require separate calibrations.

## A small triangle with a practical use

For the resting experiment, write down the answer on three successive ticks. Take a different example in which the display spends equal time on zero and one, and changes on 40% of adjacent readings. Mark one point with the frequency of **101** along the horizontal axis and **010** along the vertical axis.

![A small triangle contains all compatible thermal models for these two calibration values. On the right, matching all early counts leaves room for different later records.](threebits.png)

Suppose the detector has an unknown number of internal states, changes at constant rates and obeys detailed balance. This means every transition has the same equilibrium traffic in each direction. Assume the measuring device can read the displayed bit without changing it.

Under those assumptions the two frequencies must each reach 8% and together stay below 20%. Here is why the first number arises. For a zero in the middle, the chance of a different neighbor averages 40%. The chance of different neighbors on both sides is the average of the **square** of that hidden chance. It must be at least the square of the average. Half the middle readings are zeros, so the minimum for 101 is half of 40% squared. The upper edge comes from the decay of correlations in this model.

The [construction behind the triangle](threebits.md) runs in both directions. Every point allowed by the inequalities has a thermal explanation with at most four internal states. One switching pair and up to two additional states suffice. A thermal explanation can be possible even if the actual apparatus works differently.

## What to measure next

Return to the first example. Adjacent answers differ 25% of the time and answers two seconds apart differ 28.125% of the time. Keep the same detector, time scale and independent equilibrium preparation.

* **Read early.** By one quarter of a second at least 11.58% of endpoint pairs should differ. [A clocked gate](insidebit.md) can break this prediction and still reproduce every whole-second reading. It waits for the first quarter and then runs faster.
* **Read late.** At twelve seconds the allowed range is about 28.57% to 44.25%. [The limits](laterbit.md) stay sharp even after fixing every three-reading frequency. A single exponential fitted to the first second would predict almost 50%.
* **Compare writing with rest.** In a separate test, choose zeros that change 25% of the time at rest but 56.25% after writing. Count both neighboring changes as well. [One reversible step](restingbit.md) can reproduce the specified data with hidden free energy .357 in thermal units. Requiring [continuous thermal relaxation](continuousbit.md) raises the limiting cost to .423. The difference is a constraint on a distribution of hidden states. It does not assign a fixed energy to each mark. A reader that disturbs the memory can supply the apparent cost itself.

A thermal unit here is $k_BT$ at the measured temperature. An experiment testing an energy budget would have to measure or limit the work supplied by the controls and all hidden resources independently. These experiments remain proposals.

## What changed in the larger investigation?

| Question | Shortest account that survived | Inputs it still needs |
|---|---|---|
| How does the wave compare with another wave? | [Distance between time histories](what-sliding-loses.md) and the [harmonic surface](what-a-boundary-predicts.md) explain selected timing constraints. | A source, clock and which phase relations the receiver preserves |
| How long can a bit be read? | One triangle and two endpoint frequencies constrain infinitely many later delays. | A stationary preparation, passive binary readout, homogeneous rates and detailed balance |
| How much does writing disturb the interior? | Four measured probabilities price the hidden distribution in the worked example. | Temperature, thermal reference state, same storage law after writing, independently verified preparation |
| Which exit gets one indivisible amount? | Still open. A later measurement cannot supply a mechanism for the earlier choice. | A physical coupling that fixes both the probability and the amount without assuming them |

The triangle simplifies an inverse problem in classical statistical mechanics. The same rates are available in standard quantum physics for populations. The geometric construction does not replace the quantum probability rule or derive an action spacing. A holographic proposal that keeps only three boundary readings would lose the very histories that distinguish the first two detectors. A more complete encoding has to say what additional data it stores and how a laboratory can read them.

**Record and uncertainty.** Notes 65U–65Z include the proofs, prior-work searches, simulated tables, failed controls and individual rejection rules. The six primary one-sided sampling risks sum to below .000078 by a union bound, before adding calibration risks. This comparison counts one registered decision per study. It excludes the diagnostic scans and requires independent launches within each design. A continuous recording of one apparatus can have correlated samples. No observed significance or fundamental discrepancy is claimed.

The next question returns to the instant a mark forms. Can a thermal transition driven by the incoming wave explain both port probabilities and the amount transferred while accounting for spontaneous marks and reverse transitions?
