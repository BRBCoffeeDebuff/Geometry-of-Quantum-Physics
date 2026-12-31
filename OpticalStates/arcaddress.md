# Two delays give every receiver a place on a circle

[Plan](../RESEARCH_PLAN.md) · [Precedents](arcaddress-protocol.md) · [Proof](arcaddress-proof.md) · [Checks and data](arcaddress-check.md)

Imagine four possible destinations for the energy of a light pulse. We get to delay each of the four memories by a chosen amount while it holds the pulse. We can only test the returning light. Could it look right while all the energy intended for B went half to A and half to C?

Give each memory a point on the round edge of a quarter disk. Its horizontal position sets its delay on the first run. Its height sets the delay on the second. Use a fresh pulse each time. Any energy stored elsewhere gets zero delay. A split between A and C puts the effective delay pair **on the line between them**, inside the disk. It can never land on B.

![A split falls inside the circle. As the number of paths grows even a full error becomes hard to see.](arcaddress.png)

## How can the light tell us the two coordinates?

Include a baseline with no delay. Compare all three returns to their expected optical waves, preserving a separate reference for which path went in. The ideal response is a quarter turn of phase for a full delay, proportionally less for shorter ones. Each test includes one path with zero delay and another with full delay. Those two paths pin down an otherwise invisible freedom of the apparatus. [The argument](arcaddress-proof.md) works even if we have no instructions for reversing the storage process.

This uses precise probabilities. At four paths, replacing everything meant for B by the split shown above makes the more sensitive test fail about **6 times per thousand**. With seventeen paths the same mistake on the second path gives **3 failures per million**. Rounding each delay to the nearest quarter of its range can lose the distinction completely.

## What the picture assumes

We need separately controlled bodies, a known total energy, a calibrated relation between stored energy and phase, and the quantum rules for preparation and measurement. The picture gives a short way to **check** a proposed assignment under those conditions. It prescribes neither how a pulse chooses a receiver nor why the input comes in units. Ordinary classical fields can give the same optical phase patterns with continuously variable energies. The circle is a drawing of two laboratory settings.
