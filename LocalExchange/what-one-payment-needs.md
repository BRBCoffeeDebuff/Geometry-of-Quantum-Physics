# What would make a meter pay the same amount each time?

[One pulse](../ONE_PULSE.md) · [Earlier guide about hidden states](what-one-mark-hides.md) · [Research record and replay](README.md) · [Plan](../RESEARCH_PLAN.md)

**The geometry can force the amount to repeat under special conditions. It still leaves the value free.** Here is the difference in an example you can work out with four energy units.

Send a pulse into a receiver. Give the pulse any shape made from four independent modes. A lamp lights once in eight launches on average, whatever shape you send. Whenever it lights, the average energy delivered to the meter is two units. A second system keeps the balance of the four.

Which receiver do we have?

| On successful launches | Meter | Balance | Mean meter gain |
|---|---|---|---|
| A | Always 2 | Always 2 | 2 |
| B | 1 or 3, equally often | 3 or 1, respectively | 2 |

Both conserve energy. They can even have the same distances between evolving wave states throughout the experiment. Looking at the mean more and more accurately will never settle the question. Looking at separate receipts will. [Build both receivers](smallest.md).

## Give the receiver as little room as possible

Count how many mutually distinguishable physical states could lie behind the lit lamp. Include anything that could carry away information or store the balance. This is a much stronger restriction than counting the wires, lights or visible readings.

Two such states are the minimum here. **Both receivers fit.** A mixed starting preparation lets the apparatus conceal which amount it delivers. But increase the guaranteed success probability above one in eight, keep the two-state limit and the common mean across all shapes, and only a single payment is possible. [The proof](range.md) handles small variations in the mean too.

There is a wider rule. With five incident modes and room for three accepted states, the threshold becomes one in five. Right at the threshold a receiver with payments of one, two and three is still possible. [How the limit depends on size](capacity.md).

## Now minimize the crossing

Picture the boundary between the incident wave and the receiver. Charge for the total strength and duration of the couplings that move a wave across it. The charge is an angle, measured in radians. Internal rearrangements on either side are free in this calculation. A weak link used for a long time can cost as much as a strong link used briefly.

Return to the four-mode example with two accepting states. Let us choose the starting preparation too. The smallest crossing angle is $\pi/2$. At that limit the input shapes let us select **every possible meter energy** on successful launches. If two different amounts were available, we could choose one pulse that gives only the lower amount and another that gives only the higher. Their means would differ. A shared mean therefore forces a single amount. [Derivation and examples](two-minima.md).

There are two revealing ways to break the argument.

* Fix the initial mixture at four equally frequent apparatus states. The cheapest crossing now costs $\pi$. Both A and B achieve it. The choice of what can be optimized changes the conclusion.
* Leave the number of accepted states unrestricted. Even one fixed link can transmit four independent shapes over time at the least cost. Extra states on the receiving side can still hide two amounts. [The eight-site example](one-link.md) is also a caution for holographic explanations. A narrow boundary and a small space of complete records are different assumptions.

Here distance means rotation between physical configurations in a wave model. It has no implication that light found a shorter route through spacetime. A measured travel time requires a separate bound on coupling strength. Even an approximate test of the rotation minimum needs a way to rule out [missed connections](near-minimum.md).

## A test that avoids counting the hidden states

Imagine reversing the experiment. If the light comes back perfectly, was the payment always the same? [No](unread.md). A hidden starting label can decide the amount without disturbing the optical return.

Instead give a reference wave two paths. On one path, make its phase depend on the meter gain alone. Arrange for zero through four units to span half a turn. Recombine the paths and measure the contrast using two phase readings.

* A constant gain points the reference hand in the same direction every time. Contrast is one.
* Equal chances of one and three point it 45 degrees to either side of the middle. The average hand has length about 0.707.
* Any distribution in this energy band giving that same length has standard deviation between one and about 1.414 units.

![The range left open by a single measured contrast at two phase settings](half-turn.png)

[See the full bounds, calibration and trial counts](half-turn.md). The comparison is a mathematical result with simulated controls. It needs a reference coupled selectively to the meter. If the reference sees the meter **and** the balance, it sees the same total every time and can miss the spread entirely.

## Where the explanation still owes us an answer

Ordinary quantum mechanics obtains the mean by weighting the possible energies by their probabilities. The geometric calculation says when the range of these means must reveal the range of the individual energies. It uses quantum state spaces, energy measurements and probabilities throughout. The reference picture is also ordinary interference.

For this example we supplied four input coordinates, two accepted directions, an independent ready preparation, a success floor, a common conditional mean and a measure of crossing cost. The calculation identifies an optimal preparation and rules out hidden fluctuations at its optimum. It gives no reason yet that a real contact should prepare itself this way. Even if it does, replacing the two-unit gain by another common allowed gain and adjusting the balance leaves the rotation argument intact.

The [next question](../RESEARCH_PLAN.md) is whether a local contact with a specified thermal preparation selects the optimum on its own. A derivation of one universal unit of action would also have to explain the relation of the transferred energy to frequency, including its scale. Neither step follows from a minimum angle.
