# 37Y · What the slow square reveals

[Guide](chain.md) · [Search and frozen comparison](poles-protocol.md) · [Proof](poles-proof.md) · [Experiment and reproduction](poles-check.md)

Draw a unit square on a screen. A horizontal signal moves the pen left or right. A vertical one moves it up or down. A meter tracks the signed area by adding the small triangles swept out by the pen. Drawing more slowly should leave the area equal to one.

Now let both position readings drift back toward zero. Each remembers some of the entire past. For a move lasting one decay time with an equally long pause between moves, this meter reports **0.219**. At much higher frequencies it looks almost perfect.

![Signed area drops as a square is drawn more slowly. A leaky meter can still have less than one percent loss over a decade of higher frequencies.](poles.png)

**Could a better arrangement of a few memories fix this?** Suppose they follow linear differential equations with fixed coefficients, start from rest, and the meter adds products of their readings. We ask for the exact area for complete pulses and stable readings in every smooth time window. Here stability means a small change in the wave's minimum surface cost has a small effect, with the other signal fixed.

For this class the answer is **no**. A memory that holds a constant offset forever will pick up the [almost costless change of origin](gated.md). A growing or permanently oscillating response can reveal an arbitrarily distant test pulse in a short reading. A stable meter must hide those effects. Once we remove the combinations that cancel from every reading, the remaining responses decay and lose the area of a slow enough square.

This limit concerns the **number of internal linear variables**. A meter with very few visible outputs could still store a long waveform or have a distributed internal field. An ordinary pen with a permanent origin computes the full area most simply if we give up the stability of intermediate readings. For a restricted range of pulse lengths, very slow leakage may be adequate. No laboratory observation or difference from standard quantum mechanics is claimed.
