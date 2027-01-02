# 53N · A meter that listens hardest in the middle

[Proof](switchgate-proof.md) · [Checks](switchgate-check.md) · [Literature and protocol](switchgate-protocol.md)

A steady pulse meets a changing switch. Half the light turns sideways. Give the sideways detector a smooth sensitivity that starts at zero, peaks at mid-cycle and falls back to zero. How much of the original light will it report?

**Between 30.217% and 32.800%**, if the switch minimizes the disk cost under the [half-speed constraint](onehump.md). Now deliberately use a slower switch that still turns half the pulse. The meter reports exactly one third. A different switch at the full allowed speed reaches three eighths.

![The gate multiplies the intensity. Precision degrades as the permitted cost rises.](switchgate.png)

The calculation uses a feature of the smoothest surface. Two different wave shapes cannot both be very cheap in the same path. Comparing the two paths together gives a bound on what any fixed time filter can see. That converts a cost range into a range for the reading. The vertical bars show guaranteed ranges as the permitted extra cost grows.

These percentages are fractions of **all** the incident light. Counting only pulses that already reached the meter would change the question. A programmed optical switch is a useful check on this geometry. A stronger experiment needs a controller independently expected to minimize this particular cost.
