# What do two copies of a record prove?

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Proofs, prior work, programs and simulations](README.md#research-record)

Imagine a gate with two exits. Two memories keep an answer to the question “Which exit?” You can test each memory by sending a signal down a known path. Both are right four times out of five.

Now send a wave down both paths. On half the launches reverse the sign of one part. Without touching either memory, how often can a third observer tell which sign you chose?

**Count the disagreements between the first two observers.** When they always give the same answer, the third observer can be right as often as nine times out of ten. When the two disagree on 35% of launches, the best possible score drops to eight in ten. A duplicate of the same mistake has less effect on interference than a second source of information.

The calculation takes place on a sphere of possible two-path wave states. Knowing the exit and knowing the relative sign correspond to perpendicular directions. When the two votes agree, the length available for a third direction is the other side of a right triangle. On a disagreement the vote vanishes and the sign can be read perfectly in a device that reaches the limit. In [the example](separatereaders.md) the hypotenuse is .65 and the first side is .60. The remaining side is .25. Adding the .35 from disagreements gives .60 more right answers than wrong ones, or **80% correct**.

This comparison assumes one fixed device and concealed preparations. If the device learns which question is coming and changes the interaction, the bound can fail. The conclusion is about jointly readable information. We still used quantum mechanics to assign a probability to each answer.

## Could we undo the record?

Now keep the memories as physical systems before anybody copies them elsewhere. Imagine turning a phase dial that acts only when both contain a one. Test every combination of the written answers and every subsequent path measurement on fresh preparations. None of those tests detects the dial.

There is another experiment. Give a controller the path and one memory, then try to bring back the interference. At zero phase the best possible contrast is .80. At half a turn it is .60. A fixed circuit chosen for zero phase makes the difference larger, giving .80 and .45. With both memories and no other record, an inverse can always give contrast one.

![Recovery of interference with different parts of a two-bit memory](hiddenphase.png)

[The same calculation](hiddenphase.md) fails as a test for absolute irreversibility. Suppose an unseen third system copied the answers. Even a controller who gets **both** visible memories now sees at most .60. The original direct readings still agree. Failure to reverse a record can mean that a copy escaped.

## Who paid for the marks?

Let a small supply drop by one energy level every time a memory is raised. We expected that recovering the supply would just undo the cost of writing. That prediction failed. The remaining supply can tell us something about the missing memory. For two equally populated input levels at the half turn the recovered contrast is .70 where the simpler prediction was .60. [The corrected calculation](paidcopies.md) tracks which energy changes correspond to the same missing bit.

Even when the spent supply is gone, a second system prepared alongside it can preserve a phase relation. Measuring each system's energy separately can miss this relation entirely. The clue is that “one level up here and one down there” leaves the total energy unchanged. The relative phase of those alternatives survives even when the laboratory forgets the starting time.

## A shorter experiment

To check for the relation, set aside both memories and the path. Make a fresh supply and reference on every launch.

* On some launches read their energies together. Keep a bin for **every** level outside the four of interest.
* On other launches allow one resonant exchange. Choose its sign by a fair random bit and check whether the reference ended up excited.

One example predicts an excitation probability difference of **49.22 percentage points** between the two signs. Among all mixtures of separately prepared systems matching the measured table, even those sharing a random clock setting, the difference is at most **46.32 points**. The [proof with the full energy ladder](oneexchange.md) only needs one pulse duration. Omitting just 0.45% of the table weight in a control gave a false indication of entanglement. Another example has a phase relation the pulse misses because the relevant amplitudes have rotated back.

![One duration reveals a separation, and an extra level can give a false apparent violation](oneexchange.png)

The [earlier interference version](supplytable.md) gives an exact maximum for a whole family of tables. The target is an example where checking whether a rearranged density matrix has a negative eigenvalue misses entanglement. The existence of such states in this model was [already known](supplytable-protocol.md). The useful question for an instrument is how few readings expose the difference.

## Is the geometry doing more work?

| Question | Inputs beyond an incident wave | Measured quantities | Shortest conventional calculation |
|---|---|---|---|
| What can three observers tell? | One qubit, two calibrated preparation axes and compatible reports | Two path statistics and one phase score | A Bloch vector has length at most one |
| Can one copy undo the writing? | Two initially blank bits, a calibrated writer, one remaining phase and a specified accessible set | Direct records and recovered contrast on separate launches | Trace norm of a two by two overlap |
| How much did a mark cost? | One energy spacing, a conserving write and a known supply and reference state | Joint energies and contrast | Resolve total energy, then sum block overlaps |
| Can the relation be tested directly? | Oscillator and reference, one calibrated rotation duration and quadrature, two signs | Four possible table weights and one binary response per pulse | Rotate each equal-energy pair |

The first picture simplifies a calculation. The last test simplifies the apparatus. Both retain the conventional state space and measurement rule. The proposed [distance between wave histories](what-sliding-loses.md) and [surface representation of timing](what-a-boundary-predicts.md) concern how waveforms compare. Holding the incoming wave fixed while changing the memory phase changes what can be recovered. A rule that depends only on the wave's shortest path or surface cost has no input that could predict this change. A holographic account would have to specify how those additional records are encoded and who can access them.

**Experiment status.** All results here are proofs or simulations. For the five primary decisions in order, the one-sided or combined sampling error bounds under the stated nulls are $4.0\times10^{-6}$, $2e^{-36.125}$, $e^{-42.05}$, $e^{-10}+3e^{-40}$ and $.000210$. Their sum is below .000260 **plus calibration risks**. These are prospective bounds under each design's assumptions. The four-level alternative design in 65S, angle scans and controls are outside these five decisions. Each needs its own error allocation if used to make a further claim.

We can now connect record agreement, interference and the supply in a controlled model. We still have to explain why one outcome occurred, why action would have a universal unit and how long a record survives. The next comparison holds record accuracy and energy fixed and reads the memories after a delay.
