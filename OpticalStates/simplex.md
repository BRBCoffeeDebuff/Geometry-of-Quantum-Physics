# When three receivers admit a fourth answer

[Research plan](../RESEARCH_PLAN.md) · [Two rings](rings.md) · [Screen](simplex-protocol.md) · [Proof](simplex-proof.md) · [Tests](simplex-check.md)

**Here is a place where a shortest-distance construction works.** It tells us which deposits need the least extra energy from the apparatus. It does not tell us which of those deposits will occur.

Imagine three pointer rings sharing one excitation of light. Give each a signed step count. Three natural answers are “the first ring advanced”, “the second advanced” or “the third advanced”. There is another way to spend one excitation. Advance two rings and move the third back by one.

## Draw the possibilities that use one excitation

All four answers have the same total. Plot them on a plane. Use distances determined by the measured energy of the rings. Draw the circle through the three intended answers. A point on the same circle costs the same energy. A point outside costs more.

![Three intended marks and a fourth candidate in the actual energy metric. A change to the couplings moves the fourth point onto the circle while every pair still has a positive energy gap.](simplex.png)

The left drawing uses the [half-shared energy](rings.md). In the middle, we reduced one coupling and increased the other two by equal amounts. The fourth candidate reaches the circle. The four points now form a square. Every experiment restricted to two rings still leaves an extra energy cost for unintended deposits.

**The distinction is between testing every pair in isolation and using those measurements together.** Within a quadratic model, the numerical pair measurements fix all the coefficients. A row of pass marks on separate pair tests loses the information needed to check the array.

## Try the calculation

In the changed apparatus, individual steps cost one unit each. The three steps together start at a cost of three. The interaction of the two rings moving forward adds two thirds. Each pairing with the ring moving backward saves four thirds. The final cost is $3+2/3-4/3-4/3=1$. This fourth answer now costs exactly what the light supplies.

A simple design rule survives. When the energy of every isolated step is one, sharing half the cost as in the left picture gives the largest possible gap to all the unwanted answers. For three receivers, independent errors smaller than $1/6$ in the normalized cross coefficients preserve a positive gap. For five receivers the guaranteed tolerance shrinks to $1/10$. [The general bound](simplex-proof.md) is sharp under the stated independent error model.

## Why equal energy does not mean equal chance

The incident mode can advance any one ring in a single interaction. Reaching the fourth answer takes a sequence through an intermediate state that is more expensive. At the exact tie, the [computed probability](simplex-marks.csv) of that fourth answer falls from 0.503% to 0.0081% as the coupling is reduced eightfold and the pulse is made eight times longer. Turning off the third link makes the answer unreachable without moving it off the circle.

This distance lives in the space of receiver momenta. It follows from a calibrated energy law. The [distance between light histories](clock.md) came from a different calculation. Nothing here identifies those two distances, explains the common action unit or gives a new rule for individual outcomes. The next physical check is whether a simple network of passive components can even realize the counterexample.
