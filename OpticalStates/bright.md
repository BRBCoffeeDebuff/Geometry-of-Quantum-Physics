# 39E · What if a few launches are very bright?

[Short guide](one-signal.md) · [Frozen comparison and sources](bright-protocol.md) · [Proof](bright-proof.md) · [Instrument and replay](bright-check.md)

The [previous comparison](smooth.md) gave a classical wave exactly one unit of energy each time. That is hard to guarantee. Suppose instead the source is dark most of the time and occasionally sends a much brighter wave. Even its phase can be picked to help the receiver. Could that imitate the one-photon result?

**Some bright launches do get through.** In one calculated example, give two launches out of nine 4.5 units each. Leave the other seven dark. The average is still one. At a suitable phase both bright launches move the receiver more than half a step. That is a 22.22% hit rate. The fixed-energy result of zero has failed.

![A tangent and a chord on the receiver energy curve. For the specified pulse all classical hits require a large starting energy, with some computed trajectories above the necessary cutoff succeeding.](bright.png)

## The part that survives

The receiver starts at rest. For the chosen weak sweep a continuous trajectory must first gain a quarter step before it can reach half. Accounting for the work the controller can do before that point gives a necessary starting wave energy of **at least 4.1259765625** in our units. Some brighter waves still fail.

A budget of 100 energy units for 100 launches could pay for at most 24 such launches. For a source with a known mean of one the rigorous probability ceiling is **24.24%** rounded. The conventional quantum prediction from [the same receiver program](chirp.md) with one photon is **49.10%**. These are model comparisons. There have been no experimental runs.

## A test without an estimate of the mean

Send each launch at random either to the receiver or to an independent energy meter. Give the meter an easier job. It just needs to flag incoming energy above 2.5 units reliably. The classical receiver cannot register half a step more often than that meter flags bright pulses, provided both arms see the same preparation distribution and the calibration holds.

In the ideal quantum comparison one photon never triggers the high-energy flag. It can still move the receiver one step. [A proposed test](bright-check.md) uses 132 launches per arm. It fails if the meter silently misses very bright pulses or the source knows which arm will be selected.

The geometry explains why the classical amplitude has to be large to connect the two ends of a chord continuously. The quantum exchange already supplies those ends. The result challenges a specific continuous model. It does not deduce a photon or the unit of action from the curve.
