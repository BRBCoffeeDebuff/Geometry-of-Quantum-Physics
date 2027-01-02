# How many questions fit in one photon?

[Proof](howmany-proof.md) · [Checks](howmany-check.md) · [Literature and protocol](howmany-protocol.md)

A sender has a list of axes around a circle. One axis is used, with either sign. A receiver must finish measuring before hearing which axis it was. Assume an ideal source of a definite number of photons, all carrying the same pattern relative to the reference.

With a signal spread over **two real modes**, one photon can cover any two of the listed axes. With a **single phase mode**, it can cover only one. For seven distinct axes that means four photons in the first case and seven in the second. These are exact limits for perfect answers with unrestricted measurements.

![Perfect thresholds and a finite error with one fixed passive mixer](howmany.png)

Why a limit? Look at the response of a single possible record as we turn the dial. To be completely trustworthy, the record must be impossible for the wrong end of each axis. Its wave amplitude needs enough zeros. The number of photons bounds how many zeros there can be.

There is a catch. A receiver can use separate arrivals to test different questions. Photons arriving together in one identical mode through a fixed passive mixer can all leave the same evidence. Extra photons reduce mistakes but cannot guarantee zero mistakes in that apparatus once even one photon would sometimes fail.
