# What the receiver had when it rang

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-little-loss-reveals.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**One detector rings after 30% of the light has arrived. How much did it receive?**

Suppose a spare pulse has been divided between this detector and its partner before the measurement. The detector can transfer the light already here, plus whatever it had in reserve, to a load we can read later. Call one pulse's energy one unit.

| What the detector had in reserve | What it pays at the ring |
|---|---|
| Always .70 | Always 1 |
| A full unit on 70% of these trials, empty on the rest | 1.30 on 70%, .30 on the rest |

Both rows average one. The second row can be arranged for **every** possible ring time, by giving the receiver a full reserve with probability equal to the fraction of the pulse still to come. Give the other receiver the rest. Pick the ring point uniformly. Even if we stop the light at any preselected fraction, both the fraction of trials with a ring and the average heat per launch match an ideal photon experiment.

The [first calculation](readybalance.md) worked in one direction. If a full payment is required and the two pads share just enough in reserve, their starting balances can tell us which pad can afford it. [The two rows above](firstbill.md) show why inferring the amount from the identity of that pad is much harder. The same selection statistics can conceal a continuum of payments.

## What makes the first row special?

Under immediate payment, the paired budget and the ideal mean curves force each pad to spend everything available when it rings. If the reserve itself also has a uniform distribution, the first row is forced. The reason is short. The average reserve given a ring at fraction $t$ must be $1-t$. Those averages already have the entire variance of a uniform reserve. Any further variation around them would make the actual reserve fluctuate more. This is one conditional way the same variable can choose a recipient and complete a fixed payment.

It assumes the reserve and the transfer rule. Let a receiver keep collecting after the ring and that argument fails, even if heat never leaves the load. With a minimum initial payment of half a unit, final values from half to nearly two units can [fit the same mean at every stop](afterthemark.md). An instrument recording only a one-bit mark would miss this variation.

## A triangle you could measure

![The waiting time needed to fund a large final payment, with the errors of two calculations](initialstock.png)

In the left panel the receiver starts with .45. It rings when .25 has arrived. At that moment at most .70 can have reached the load. If the final reading is 1.12, how long must we wait? At least another .42 of the pulse. The orange triangle measures the smallest possible unpaid amount summed over that wait. Its area is half of .42 squared.

Pick a point at random in each pulse, using the amount of light sent so far as the clock.

1. On some launches, let the pulse finish. Add up the final energy from detectors that had already rung at the chosen point.
2. On other launches, cut the light at that point. Add up the energy irrevocably transferred to the load by then.
3. Divide each total by **all** launches in its group, including silent attempts. Subtract the second average from the first.

That difference measures how much payment was still to come for detectors that had already rung, averaged over inspection points. It bounds the average area of the triangles. The answer can be larger if energy sits in a store for a while. A slow thermometer poses a problem if we mistake its delay for delayed absorption.

Add an independent measurement of the starting balances and retain the flag counts, inspection positions and total final heat. [The combined test](initialstock.md) bounds the average squared error from a unit payment. There is no need to open a particular detector, read its starting balance and then somehow restore it for the same pulse. The proof works even when the store can empty very fast. It fails if the receiver gets outside help or if shutting off the light changes what it had already committed.

## Which readings are worth the trouble?

| What is independently possible | Shortest useful check |
|---|---|
| Resolve every final deposit | Measure the distribution directly, including zero. |
| The amount is fixed at the first response | [Three ensemble averages](threeaverages.md) suffice for an error bound. |
| Read energy at the mark and again later, with a known maximum continued rate | [A simple bound](latebudget.md) is nearly as good as the optimum when little arrives late. |
| Only read final heat, with a known rate limit | [Random inspection](lagarea.md) limits late uptake. Sudden release from a store breaks that inference. |
| Only eight time bins, a unit available at the mark and a half-unit minimum | With no payment crossing any boundary, [the worst variance](binclock.md) is 1/16 even with storage and unknown mark timing. |
| No calibrated amount at the mark, but the initial reserve can be measured separately | [Use the triangle](initialstock.md). It bounds what needed new light. Energy already in storage can still arrive late. |

These are different tests with different premises. Their numerical certificates are conditional bounds on populations. None observes a fundamental unit simply by measuring a small spread.

## Where this leaves a geometric explanation

**Ordinary optics is shorter for predicting one ideal photon.** Given a narrowband one-photon preparation, a transmitted fraction $x$ of its squared mode amplitude and an ideal absorber, the predicted record is one payment of $\hbar\omega$ with probability $x$, otherwise zero. The wave-and-reserve picture adds a hidden ring coordinate, an initial balance, a physical prefix budget and a commitment law. The geometry helps expose what those extra assumptions cost. It has yet to explain the source or reduce the number of physical inputs.

**Time is doing two jobs in the project.** The [distance between histories](../TemporalPaths/minimum.md) asks how phases combine. Here a waiting interval counts energy arriving at the receiver. A pulse of changing brightness has a different relation between elapsed seconds and energy fraction. Neither calculation establishes a shortcut through another time direction. A [boundary description of the light](fronttrace.md) would still need to specify what the detector held before the pulse and what it kept afterward.

**Changing the scale is the outstanding problem.** Double the pulse energy, balances and payments together. The entire normalized argument is unchanged. No numerical value of action follows. The next question is whether a single set of physical reserves, prepared before we choose the color of the light, can reproduce prompt payments at different energies without unrecorded help. A common action would require the energy divided by angular frequency to stay fixed.

There are no new experimental records here. The [research record](README.md#research-record) distinguishes conditional proofs, negative controls, simulation forecasts and unresolved physical questions.
