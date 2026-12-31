# 58C · Can a pulse in time rule out a sharp onset?

[Proof](delaycusp-proof.md) · [Checks](delaycusp-check.md) · [Literature and protocol](delaycusp-protocol.md)

**A smooth-looking surface can hide a sharp point on its edge.** That distinction matters when we use the geometry of a wave history to explain a detector.

In the [four-meter test](fouronly.md), suppose the original six pairs occur equally often and every run gives two whole readings. If the occupied modes still have hidden fluctuations, a small turn of two meters must sometimes send both units to the same meter. The chance of that event must grow at least in proportion to the angle, averaging over which pair we turn.

Draw the square roots of the probabilities on a circle of settings. Fill the disk as smoothly as possible, using total squared slope to measure the cost. A square-root point on the rim has finite cost. This version of the geometric argument fails. The left panel shows an explicit example.

![A single probability curve has finite harmonic cost. Finite energy under actual pulse translation makes the available squared distance too small at short delays.](delaycusp.png)

## Make time do something physical

Now imagine that the only way the apparatus learns a small change of angle is through a time shift of a fixed pulse. Keep a clock reference and the reader fixed. Use the [minimum surface for the difference of two light histories](../ActionScale/boundary.md) to measure their squared distance.

For every pulse of finite energy, this squared distance grows **more slowly than the delay** close to zero. Even waveforms too rough for a quadratic estimate obey this limit. If the chance of an initially impossible event is bounded by a fixed multiple of that squared distance, the required sharp onset cannot happen. Under the other four-meter assumptions the entire filled-pair count law follows.

## What remains assumed

The extra condition is a bound on the detector's sensitivity. A reader comparing the wave to a reference and then applying a random threshold can violate it. Quantum coherent control with a fixed measurement supplies such a bound in the conventional theory, with the action scale already included. We have not derived this bound from the geometry alone.

The delay here belongs to the control pulse. It is neither an inferred travel time of the detected signal nor the duration of the original routing sweep. The theorem does not show that an actual analyzer implements its rotations by delay alone. It gives an explicit way to test that hypothesis, and a reason to look next at the physical sensitivity of the reader.
