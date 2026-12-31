# Can the wave choose a detector and pay for the mark?

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Proofs and replay](README.md) · [What happens after the mark appears?](what-a-record-keeps.md)

Suppose a light pulse opens a little gate. While the gate is open, heat can lift a switch into a position we can see. This gives us a simple way to make a mark of fixed energy. It also gives us a way to fool ourselves about where that energy came from.

Try sending 70% of the pulse to A and the rest to B. Guess how often A will be first. In [one model with two switches](firstheat.md), it depends on which part arrives earlier.

| With exactly the same total exposure at each detector | A earlier | A later |
|---|---:|---:|
| A was first | 67.96% | 41.67% |
| Both rose at some time | 27.84% | 27.84% |
| Both were still up at the end | 5.42% | 5.42% |

Doubling the energy of a mark leaves the first row unchanged if we keep the upward rates fixed. The higher mark falls faster. The wave controlled the gate, the bath paid, and **we chose the height**. This is a counterexample to inferring the amount from the first detector and time alone.

## Does one shared switch solve it?

Give A and B one blank display between them. Let the display hold at most one mark. Protect it once the other button takes over. We now have exclusivity by design. In the [shared display](sharedblank.md) the probability of seeing A at the end still falls from 24.74% to 19.39% when we move A to second place.

We can turn that order effect into a measurement. With a specified reversal of the first operation, the lost fraction tells us how often both buttons could have worked on the same internal starting conditions. The ordinary calculation takes a list of success chances for A, multiplies by the corresponding list for B and averages. This is a geometric inner product with a physical meaning.

## A triangle of choices

Give the display three buttons. Press two. Score one point for seeing the second symbol, and zero for anything else, including blank. For a balanced choice of the three cyclic orders, [ordinary protected random transitions](secondport.md) score at most one third if the blank is in thermal equilibrium within its group and we use the equilibrium reverse first.

Three yes-or-no entries on a circle can change from no to yes at most once going around. That is the whole reason for the limit. With a coherent blank we instead get three directions forming an equilateral triangle on the sphere used to picture a two-state quantum system. Each pair has squared overlap one quarter. With activation .90, the first button succeeds on 45% of trials. The second gets 45% less the shared part, or $0.45(1-0.90/4)=0.34875$.

![The blue bars show an ordinary stochastic imitation that passes all six orders.](tiltedblank.png)

We tried to disprove this explanation. A blank display can hide a slight preference for one microscopic state over another. [Two classical constructions](tiltedblank.md) show precisely how much this matters. With a hidden preparation cost of only $0.000954\, k_BT$ above the equilibrium blank, one of them matches the probabilities of **every final symbol in all six orders**. More repetitions of just that test can never separate the two. A single forward button distinguishes those particular constructions. The broader inference needs an independent preparation check.

## A smaller experiment

Prepare new blanks each time. Compare one press with two identical presses, looking only at the end. Keep the chamber, temperature and button fixed. The energy exchange can behave in two quite different ways.

![A controlled exchange brings most marks back down on the second press. Steady symmetric relaxation approaches a limit.](samecontact.png)

* **A programmed exchange** sends most of the coupled population up and then most of it back down. In 600 simulated trials for each schedule, 276 displays lit after one press and 54 after two.
* **A constant symmetric thermal contact** can only increase the marked fraction or leave it unchanged when starting from an equilibrated blank. [The test](samecontact.md) allows a three percentage point bias in the difference and requires a decrease of more than 18 points to reject that model. The exchange predicts 36.

Both use familiar physics. Neither requires an incoming photon. The [number of internal states](pricedport.md) matters too. At the same cost per mark, a steady contact can require many more of them to pass the triangle test.

## What geometry has earned

The geometry of [histories on a boundary](what-a-boundary-predicts.md) helps price a delay. The triangle makes a statement about receiver states easy to see. Its conventional derivation uses the same two complex amplitudes, three chosen directions and activation as the geometric picture. The picture reduces the calculation to a pairwise angle. It removes no calibration. The number of accessible states, energy spacing, preparation, available heat, contact law and readout all enter separately. There is no evidence here that light shortens a path in spacetime or that a holographic boundary selects one outcome.

**Next step.** Make the incoming field supply energy to a resonant receiver. Send two pulses with the same action and different time profiles. Account for what leaves, what stays and when it leaks back out. The [earlier absorption](../Absorption/README.md) and [retention](../Retention/README.md) studies identify the assumptions to avoid putting in by hand.

### Scope and error budget

These are conditional proofs, counterexamples and simulations. There are no laboratory data. The eight planned decisions in [66A](firstheat-protocol.md), [66B](sharedblank-protocol.md), [66C](secondport-protocol.md), [66D](pricedport-protocol.md) (two), [66E](tiltedblank-protocol.md) and [66F](samecontact-protocol.md) (two) use separate bias limits specified there. The sum of all eight sampling bounds for false rejection is below .03934, plus calibration risks, assuming the stated independent launches within each comparison. The controls and numerical scans have no additional rejection decisions. This accounting applies to these six studies alone. It cannot protect against faulty physical premises. All results fit ordinary quantum mechanics.
