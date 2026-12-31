# 42C · How much of a pair must the chamber see?

A clock can miss a late pulse. A narrow receiver can miss the pitch. Suppose we put measured limits on **both** kinds of error. Can two photons still hide from every setting?

For the ideal [ringing chamber](polescan.md) we now have an explicit guarantee. Sweep a range around the source pitch and vary the physical stop time independently. If each photon has root mean square time at most one clock unit and root mean square angular-frequency offset at most one inverse clock unit, at least **312 pairs per million incident pairs**, rounded to the nearest integer, reach the stored mode together on average. The precise floor is .0003117927 for the settings below. We allow arbitrary entanglement and mixtures within those bounds.

![A wider pulse can lower the guarantee below the proposed bias limit. Shifting a fixed pulse away from the receiver can make detection negligible.](spread.png)

## Why both limits matter

A pair's amplitude in the chamber changes when a new part of the wave reaches it. How fast it changes tells us about the two arrival times. Comparing that change with the incident wave gives a positive amount of overlap, even when some contributions cancel. A measured bandwidth limits how rapidly the stored amplitude could fluctuate while remaining tiny. The [proof](spread-proof.md) turns those two observations into a number.

The two bounds use distances from a **known clock mark and carrier**. A very narrow pulse shifted to next week would still be narrow. On the right, the spread about the pulse's own center never changes.

## Is it useful?

Compare a lamp that always emits one photon with another that emits a pair on half of launches and vacuum on the rest. Under the stated detector and calibration assumptions the chamber test has a positive margin. A conservative guarantee uses about 233 million launches. A splitter accepting the whole pulse over the same time window gives a guarantee in 282. These are sufficient counts for the specified binary comparison. The two calculations use the same statistical method.

We would choose the broadband test. Measuring a bound on the pulse tails could itself be harder than that experiment. The calculation assumes a two-photon wave and the usual counting law. It cannot explain their physical origin.

[Derivation](spread-proof.md) · [Detector, errors and simulation](spread-check.md) · [Prior work](spread-protocol.md) · [Index](README.md)
