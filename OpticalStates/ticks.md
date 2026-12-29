# 38J · Can a clock get independent readings by remembering the past?

[Prior work and plan](ticks-protocol.md) · [Proof](ticks-proof.md) · [Calculations and experiment](ticks-check.md) · [Why short gates fail](windows.md) · [Guide](chain.md)

**Yes at the level of ideal field observables.** Give a meter access to the entire past of one traveling field. At each tick use the same weighting of that history, shifted forward by one period. There is a choice for which all the readings can be measured together and their fluctuations are independent on a coherent input.

It costs memory. A fixed finite window cannot do this. Even memory that dies away exponentially in the relevant wave norm cannot do it at finite mean frequency. A very small tail can matter for an exact statement.

## One turn of the clock

Take one second between samples. A component at 2.3 cycles per second advances by two whole turns and another three tenths. At the next tick its phase has advanced by exactly the same amount modulo whole turns as a component at 0.3 cycles per second.

Give every possible fractional turn the same weight. The arrows cancel after one tick, two ticks or any nonzero whole number of ticks. This is the familiar sampling rule applied to **positive** frequencies. With both real and imaginary parts of the sum zero, the readings neither share Gaussian fluctuations nor obstruct each other's simultaneous measurement.

The cheapest distribution puts all the weight between zero and one cycle per second. Its average is half a cycle per second. But a strictly band-limited filter cannot end exactly at the tick. To approach this limit while using the past alone, spread a little weight upward in frequency while keeping the fractional turns uniform. Then choose the phases of the filter carefully. The worked example averages five sixths of a cycle per second.

![The zero-phase waveform uses future data. A phase choice with the same frequency strengths uses only the past. Truncating this memory spoils the exact orthogonality.](ticks.png)

The left panel shows why phase matters even when the sampling rule depends only on strengths. Both curves pass the frequency test. Only the blue one can be used at the indicated time. The right panel shows the effect of tapering that curve to a finite history. A longer history is not always better at the first few lengths.

## What changes physically?

In a diagnostic experiment, prepare a signed pulse ending at tick zero and ask only for the blank rate at tick one. The ideal shape gives the vacuum rate. A different, exponentially fading meter with the same average mode frequency, tested with its own corresponding pulse, gives a drop of about **2.42 percentage points**. This measures memory of a field component. Even a short meter that misses the pulse completely could give the vacuum rate. The test alone cannot prove statistical independence.

The time geometry has identified **when** independent coherent readings are mathematically possible. The construction uses the ordinary quantum vacuum and the same sampling idea used in communications. It gives no model of a physical device that maintains this history, releases each bit on time, or removes its own disturbance. A clocked sequence of Gaussian readings still needs a separate rule for converting each reading into a bit. Neither a fixed amount of action nor a unique detector outcome has been derived.
