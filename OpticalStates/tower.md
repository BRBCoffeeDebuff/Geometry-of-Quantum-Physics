# 40I · Does the light itself have equally spaced levels?

[The cost of a push](accuracy.md) · [Screen and tests](tower-protocol.md) · [Proof](tower-proof.md) · [Experiment](tower-check.md)

**Hearing the same interval twice does not tell us whether the second interval starts where the first ends.** We can ask a wave device this stronger question without first labeling all its levels.

Give the device two possible inputs with a known difference in their rates of rotation. Let it pass on some of that relative phase. In a device with no independent clock, a passed phase must rotate at the same rate. Two steps that join therefore require three equally spaced levels. To find out whether they join, take four copies, interfere two ways of feeding them and move each output around the ring by one place on just one alternative. A small imbalance between two readings reveals that some steps join.

![Joined and separate transitions with the same gap, and an extra phase source producing a misleading signal](tower.png)

## What a reader would see

The [random push](anglecost.md) with mean gain half a photon gives a **50.538%** chance of the plus reading. Disjoint pairs can copy the strength of every individual step but give **50%**. Removing all phase information also gives 50%, even if every count histogram agrees with the original.

Now put a clock inside the apparatus. Let the output have energies 0, 1 and 3 in units of the input gap. The apparatus can make up the missing difference from its own phase. Our example conserves energy and gives **50.781%**, beating the first signal with unequal intervals. Turning down that clock can match the first signal exactly.

## What changed

We removed an assumption about the output labels. We still need the input interval, a strong symmetry of the device, independent copies, a faithful interference measurement and the usual rule for probabilities. A finite success confirms only a finite piece under these conditions. The complete mathematical response forces a whole ladder on its active part. The further rungs become enormously harder to see.

A clock in seconds measures frequencies. Naming an energy requires an independent physical calibration. Even exact equal spacing on one device supplies neither the universal conversion between those quantities nor a rule for a single irreversible event. A natural next test lets the outputs evolve **after** the device has been disconnected.
