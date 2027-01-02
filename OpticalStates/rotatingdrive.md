# 59N · A faster control can cost less wave action

[Proof](rotatingdrive-proof.md) · [Checks](rotatingdrive-check.md) · [Literature and protocol](rotatingdrive-protocol.md)

Take three control lines. Let power in each line set the rate at which the corresponding path can be announced. Drive just one line at a time, cycling through them. Use one complete sine wave per active interval, so its signed integral returns to zero.

**The control waves can preserve the timing clue with fixed energy, bounded peak power and arbitrarily little modal action.** In the half-announcement example the energy stays at 2.07944 in calibrated units. Going from three ticks to 384 takes the action from 0.15409 down to 0.0011725 in energy times duration units. The precise tick still tells us the path.

![Energy stays fixed while the action falls and the frequency rises](rotatingdrive.png)

The reason is simple. Each frequency contributes energy divided by angular frequency. Running faster shifts energy to higher frequencies. The [surface over time](../ActionScale/boundary.md) prices the integrated field on its boundary. A rapidly reversing field barely moves that integral.

This is a negative result for a proposed explanation of detector timing by least action. The calculation assumes a response proportional to instantaneous power, even on very short pulses. It gives the source an increasingly fast clock and leaves the cost of generating and reading those waves unpriced. Finite bandwidth is a different restriction. No universal action spacing has been used or obtained.
