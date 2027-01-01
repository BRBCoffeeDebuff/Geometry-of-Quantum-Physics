# Can two shortest paths tell different stories?

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md) · [Previous guide](why-one-mark-is-hard.md)

Imagine two dials turning from noon to six. Each takes the shorter half-circle along a chosen side. One can move steadily while the other pauses and catches up. Their travel distances tell you nothing about those pauses.

In our optical model a dial sets the mixture of two wave components. A half-turn carries a calibration signal from one arm to the other. We prepare a pair of signals with an entangled state, so each lab sees a random sign. When their dials agree, the two signs agree. At other angles the chance of different signs is the squared sine of **half the angle between the dials**.

## Could a series of perfect tests miss a delay?

Yes. Have Alice move first in each quarter of the journey. Bob catches up before the next check.

![Two monotone shortest arcs with agreement at all scheduled checks and a curve bounding the number of unobserved changes](turnschedule.png)

Check at a randomly chosen angle of Alice's dial instead. About 5% of the joint readings now disagree. The [full calculation](turnschedule.md) explains why sampling uniformly by elapsed time can miss this effect during long rests.

Here is the distinction that matters for the original proposal about light. The two individual calibration arcs are shortest paths in a **space of wave states**. The state of the entangled pair changes as the angle between the dials changes. A shortest path for each calibration pulse leaves the history of the pair open. We have no evidence that light takes a shorter route in space or an extra time direction.

## A test using just two settings

Repeat the experiment twice at one randomly chosen angle. Both launches get the same analyzer settings. A coin chooses between keeping both analyzers in their original orientation and rotating Alice's measurement axis by a quarter-turn on the state sphere. Multiply the two signs on each launch, then compare those two products.

| What actually happened | Chance the products disagree |
|---|---:|
| The same pulse timing on both launches, even if the leader changes | 25% |
| On each launch independently Bob has a 20% chance of waiting for Alice to finish, otherwise he keeps pace | 33% |
| Both launches always share the same timing choice, even if it changes between pairs | 25% |

Why a quarter? The two analyzer choices measure the cosine and sine of the lag. At fixed lag, averaging the squared means gives one half because the squares add to one. Two independent signs with that average product differ a quarter of the time. Changing the lag between launches shortens the average alignment and increases disagreements.

The [paired test](pairclock.md) removes an assumption from a [simpler comparison](turnjitter.md) that gave a false alarm when the leader changed. A simulated 8,192 pairs with the specified errors separated independent intermittent delays from repeatable timing. This is a design for a joint experiment. A common delay shared by both launches is genuinely invisible to this diagnostic. An imperfect source could imitate timing noise.

## What happened to the proposed hidden route?

We tried assigning a physical arm to the signal throughout its motion. Under one candidate law it can switch between arms, taking the least extra traffic consistent with the wave current.

* A [random switch on each turn](newturn.md) defeats an earlier argument that relied on exact repetition. A [finite register](fairmemory.md) can track these switches surprisingly well and still sound like fair coin tosses in steady operation. Only an emulator with a separate private log can score those guesses.
* Changing the remote drive from pulse to pulse breaks that guarantee. If only one arm label can change at a time, [a distant choice can force or forbid an unobserved change](followturn.md). A faithful passive local log would reveal the choice. A real parity meter acts on the pair, and its answer is the same for both choices.
* Giving each lab a [finite supply of excitations](turnbattery.md) can weaken this effect. The supply with the best interference need not give the fewest hidden changes. A [single joint reading bounds the number](turnbound.md) under a specified motion law and synchronized drives. Timing errors break that inference.

## Where the explanation stands

| Question | Shortest account supported by this work |
|---|---|
| What can a detector pair measure? | Two joint correlations follow from the prepared pair, two local rotations, calibrated axes and the usual probability rule. The planar picture makes the timing comparison transparent. |
| Which arm really carried a particular signal? | We added a preferred configuration, a rule for allowed jumps and a rate law. They supplied no extra confirmed observable. A passive counter of those jumps fails the remote-choice check. |
| Where did the fixed amount of action come from? | The finite supply was built with levels separated by $\hbar\omega$. The model balances an assumed unit and does not derive it. |
| Does a holographic description close the gap? | The [boundary program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) asks which bulk information can be recovered at a boundary. Encoding an entire wave or history still leaves the origin of a discrete payment and one durable record open. |

**Next test.** Distinguish changes in the source from changes in the relative timing of the drives. Compare reference measurements made before the pulse against stopped-pulse observations, including source correlations shared across launches. All results here are proofs within stated models or simulations. None is a laboratory result or a difference from quantum mechanics.
