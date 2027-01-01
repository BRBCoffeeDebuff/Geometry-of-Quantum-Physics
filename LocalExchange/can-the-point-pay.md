# Can the same point choose and pay?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-waiting-costs.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Yes, in one plane, if we supply a spare pulse, a rule for restoring it and a fixed payment size.** Changing the measurement plane exposes a conflict. The point can still supply all the signs. The detector it chooses may have too little energy to make the payment.

## Try the picture

Look straight down the direction in which the state was prepared. A hidden arrow projects onto a disk, with equal probabilities for equal areas. Choose a measurement axis. Draw the parallel lines across the disk in its projected direction. A 70/30 detector cuts every line 70/30. To make the next reading, stretch the piece containing the point back over the whole line.

![The horizontal lines all split in the same proportions. The right plot shows a finite-precision implementation running out of random bits.](stretchdisk.png)

This [chord rule](stretchdisk.md) works for arbitrarily chosen sequences of ideal two-level projective measurements, with exact initial coordinates and the current state direction available. It is a familiar sampling method in a physical picture. Each fair answer doubles the area covered by a surviving part of the original disk. The conventional recipe is shorter. Compute the squared overlap, record an outcome and use the corresponding new state.

Now use the point's fractional distance along the line as the amount of a spare unit already at detector A. If the fraction is .58 and the incoming wave brings .70 to A, it has 1.28 units. After paying one unit, A keeps .28. In the picture the stretched coordinate is .28 divided by .70, or .40. Transfer .12 from the other store and the numbers agree again. The [same transfer minimizes the mean amount moved](balanceaxis.md). This works for readings in a fixed plane, where a line keeps its meaning from one gate to the next.

## What fails when we turn the apparatus?

One spare unit has to be divided before the next setting is chosen. A different plane calls for a different coordinate of the same point. Try these two possible demands.

| Setting | If the chosen detector is… | It already needs at least… |
|---|---|---|
| 25% to A, 75% to B | A | .75 at A |
| Half to each, measured across the other direction | B | .50 at B |

![One eighth of the disk requires the two conflicting commitments. The shortfall is largest when the two transverse directions are perpendicular.](unequalpads.png)

On the orange part of the disk the two commitments add to 1.25. The hardware cannot know which one it will be asked to meet. **With a fair choice, at least one launch in sixteen needs appreciable extra supply or a failed payment.** Only one setting is used on each launch. The [proof and design](unequalpads.md) do not need to know how the spare pulse is divided. The limit has to hold on each launch. A controller that sometimes stocks more can do better while spending less on average.

A [simpler balance rule](resetprice.md) can give the same marginal frequencies without assigning those answers to the same hidden points. The shortage is a test of the proposed identification. It cannot by itself distinguish ordinary quantum mechanics from classical waves.

## What if the loader sometimes has extra?

Give the apparatus a choice of any direction. Both pads must be ready to receive only half a pulse and still pay a full one. For a hidden point halfway to the disk rim, one possible direction sends as little as a quarter of a pulse toward the pad selected by the point. That pad needs three quarters in reserve. The two pads together need 1.25. Near the rim the requirement rises to 1.5.

Averaging over the disk gives **exactly 1⅓ spare pulses** for this model. One way to achieve it is to wire the rarer outcome to the better stocked pad. [Twelve directions already require more than one spare pulse on average](allpreloads.md). A bounded meter design counts failed payments and extra work as well as initial stock. These are amounts held ready for a single reading. They are not estimates of the heat released by measurement.

## Can timing decide?

[A programmed waiting rule](earlytilts.md) puts all disagreements after a particular deadline even when its total rates are exactly right. [Two rotations](diskclock.md) remove that effect by using a different motion law and a fresh angle. A deterministic update using one regular arrow can also pass any prescribed finite number of timing bins by expanding the disk more. A truly continuous independent timestamp needs something extra in that model.

## End-to-end assessment

| Criterion | Assessment |
|---|---|
| Proof | Conditional constructions and counterexamples for one two-level system. Every physical conclusion depends on the stated instrument. |
| Simplicity | The planar identity explains two uses of one number. For general directions we still carry the usual state plus an arrow, a rule for the clock or update, and a separate energy ledger. |
| Prediction | The supply test could disprove a specific implementation. No actual experiment has been performed. |
| What is missing | Why a pulse has a universal unit of action, how a durable event forms, and how the source and instrument realize the assumed dynamics. The disk lives in state space. No shorter path for light or extra time dimension follows. |

The next calculation should find the smallest menu of settings that forces a mean requirement above one. No real instrument has yet been shown to implement the assumptions.
