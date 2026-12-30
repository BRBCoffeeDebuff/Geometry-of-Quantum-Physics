# Why the third arrow matters

[Proof](bitcut-proof.md) · [Prior work](bitcut-protocol.md) · [Tests](bitcut-check.md)

[Three symbols](trinecut.md) work when the input is measured early. Could we save just a bit on those launches? A single binary measurement picks out one axis in the phase plane. Put two late dials along it and the other at right angles. The bit can cover at most 15 out of 256 launches on average. The optimal scheme needs it to cover 16.

![The maximum contribution of one bit falls below the target for aligned settings](bitcut.png)

The shortfall proves that the three-symbol alphabet is minimal for this task at optimal qubit use. This counts everything a later decoder knows from the earlier measurement, including any shared random choice of axis. It counts the flag distinguishing a quantum and a classical launch separately.

A bit can appear to suffice if the two sides also know a random axis for free. That axis carries additional information across the time boundary. The distinction is about what an implementation needs to keep, not an observed property of an individual photon.
