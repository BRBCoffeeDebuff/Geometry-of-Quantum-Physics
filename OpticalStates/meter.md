# 38K · Can the first meter finish while the next is listening?

[Prior work and test plan](meter-protocol.md) · [Proof](meter-proof.md) · [Costs](meter-cost.md) · [Measurements and checks](meter-check.md) · [Guide](chain.md)

**Yes for a finite list of the ideal clock readings, as a limit of controlled wave experiments.** Give each reading its own small probe. Couple the probes to the same end of a line. As soon as a probe finishes listening, check whether it has returned to its original ground state. Call a return a blank. A probe can be read before later probes finish.

There are two qualifications. The exact clock of [38J](ticks.md) uses an unlimited past. And the ground-state check already presupposes a quantum measurement. The model explains how to transfer information to a probe. It still needs a rule for getting a definite answer out.

## Two questions about the same shapes

Draw each meter's time weighting on the boundary of a half-plane.

* **Do the readings share fluctuations?** Fill the half-plane as smoothly as possible. Compare the slopes of the two fillings. Their normalized overlap is the vacuum correlation.
* **Does one meter move the other?** Stay on the boundary. Multiply one weight by the rate of change of the other and add up over time. Equivalently, plot the two weights as coordinates of a moving point. Its signed enclosed area is the response of one probe to the other.

The independent clock makes both numbers zero at distinct ticks. A pair of identical weights gives zero area but perfectly correlated field readings. Disjoint gates have zero area too, yet their smooth fillings can overlap. A single distance loses one of these distinctions.

![One curve records shared fluctuations and the other the response to a second probe. The earlier return rate changes only when both probes were coupled before the first report.](meter.png)

## An experiment that separates the two effects

Use the same rounded voltage window twice, shifting it by half its length. Start on vacuum. With the first probe alone it returns to its ground state in about **70.71%** of trials. Switch on the second probe during the overlap and the predicted first return falls to **67.20%**. Delay the second interaction until the first is over and the first return goes back to **70.71%**. These numbers are calculations for the endpoint limit. A contact of finite size changes them.

The second probe pushes on the wave while the first is still listening. The time at which someone reads the second probe is irrelevant to the first rate. No future choice is required.

## What the meter spends

A probe can return a bit without resolving the field to infinitely many digits. It also sends a disturbance down the line. In this design a calibrated probe adds on average **half a unit of mean occupation** to the outgoing wave, even on vacuum. This is an average over all attempts, including blanks. The controls pay for the added energy. It is neither a measurement of a half-sized photon nor an explanation of a fixed payment per detection.

Ordinary linear wave dynamics predicts the disturbance. Standard quantum optics supplies the probe preparation, probability rule and ground-state test. The geometric picture makes the two different kinds of overlap easy to see. It has yet to explain those quantum inputs or reduce the number of physical assumptions.
