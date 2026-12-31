# A clock test with an exact threshold

[Proof](clocktest-proof.md) · [Checks](clocktest-check.md) · [Literature and protocol](clocktest-protocol.md)

Imagine taking a single reading, locking away the clock and only then getting two possible times half a turn apart. A reader with access to the right instrument after the question could be perfect. A saved classical reading has a limit.

With half a level spacing of mean energy available, that limit is **between 10.44% and 10.45% errors** for a periodic clock. An [independent arithmetic check](clockcertificate.py) uses fractions throughout. Even letting the levels lie anywhere above the floor, the theory makes a finite prediction if we hide the revolution count and sample enough cycles.

![Finite grid and observation costs, with the probability of rejecting at a given true error](clocktest.png)

The proposed test uses 300 independent launches. With the timing grid, energy bound and leakage allowance below, **14 or fewer mistakes** would be unexpectedly good. First look for a leaked timestamp, an excited level missed by calibration, or a receiver that kept part of the wave until the list arrived.

This is a proposed check of the mechanism. Ordinary quantum theory under the same constraints predicts the same limit. No data were collected.
