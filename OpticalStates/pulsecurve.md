# 43J · The curvature of a pulse measures how hard it is to repeat

[Proof](pulsecurve-proof.md) · [Checks and readout](pulsecurve-check.md) · [Prior art](pulsecurve-protocol.md)

Take one pulse shape. Give it two knobs, the amplitudes of two internal components. Each knob setting prepares a state. The distinguishability of neighboring states lets us measure distances on this two-dimensional surface. At the center both knobs are off.

**How curved is the surface there?** Try applying the same circular combination of the two components twice. Compare its squared length with the value for independent waves. In the local quantum field model of [43H](lowbands.md), the curvature equals three times the fraction of that length squared that is missing.

| Pulse on a ring with a single spin pair | Fraction missing | Curvature at the blank |
|---|---:|---:|
| One cosine cycle | 1 | 3 |
| Two cycles | 1/2 | 1.5 |
| The same cosine on independent channels | 0 | 0 |

All amplitudes here are calibrated by the blank fluctuations. In the first case there is one way to move across the filled edge. It has already been used after the first excitation. In the second case there are two possibilities. Repetition can work. This is the ordinary fermion explanation. The geometric derivation also applies without positing which intermediate particles are present.

![Prepared-state curvature at the origin and finite rotation overlap for normalized pulses](pulsecurve.png)

The result divides cleanly into two factors. One comes from how the internal transformations depend on order. The other depends only on the pulse shape. It can be calculated from the fourth powers of the differences between pairs of times, divided by the square of the earlier [minimum filling cost](../ActionScale/boundary-proof.md). The proof establishes the relation between these two measurements in a specified class of quantum fields. It does not turn an excitation amplitude into a detector event.

There is a warning in the numerical data. Two equal spin copies using a one-cycle pulse and a single spin copy using a two-cycle pulse gave the same overlap at the selected finite angle. We should check whether that agreement persists for all records accessible to these controls.
