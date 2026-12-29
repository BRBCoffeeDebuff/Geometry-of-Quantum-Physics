# 39W · Can a second pointer help remove a photon?

[One pointer](remains.md) · [Comparison fixed before calculation](twoaxis-protocol.md) · [Proof](twoaxis-proof.md) · [Checks and proposed test](twoaxis-check.md)

**Yes, on selected trials.** The earlier meter sampled one component of a wave. Even when it signalled, the mode we sent in still contained at least one photon on average. Give a second meter access to a component partway around the phase circle. Read the two meters together. Now we can select trials on which the entire line is very likely empty.

Imagine two ways to make the same indicator light up. One meter can get there first in phase, or the other can. When the two alternatives are kept coherent, their contributions to creating another photon can nearly cancel while those for removing a photon add. Reverse the relative phase in the readout and the story reverses. Reading two independent classical numbers and sorting them later loses this interference.

![Probability of a signal and remaining mean photon number for the two phase choices](twoaxis.png)

## A numerical example

Take the [same one-photon pulse](recognize.md) and a gate exactly as long as the prescribed waveform. At coupling 0.2 the two possible signals give these [model predictions](twoaxis-data.csv).

|What is measured|Plus|Minus|
|---|---:|---:|
|Signal per 100 one-photon launches|6.372|10.811|
|Signal per 100 empty launches|0.412|6.431|
|Entire output empty per 100 signals on one-photon launches|94.773|0.230|
|Mean outgoing photon number on those signals|0.105|1.997|
|Mean outgoing photon number on all one-photon launches|1.080|1.080|

The plus result at coupling 0.5 gives an even higher 98.77% empty on 18.31% of launches. No optimization is claimed. The two readings can be orthogonal outcomes of the very same measurement. Which results we count as a signal cannot change the unsorted wave. The prescribed interaction on average **adds** energy. Nothing here identifies where a fixed payment would be stored.

## Why perfect cancellation is harder

A complete optical mode has two complementary phase components. For this pulse one of the exact weights fits in the window. Turning it the full quarter cycle spreads the other weight beyond both ends. If the apparatus has access to the complete pair, the plus choice can leave exact vacuum on every success. With access confined to the interval, the same claim fails **even if we tolerate false alarms and redesign the meter**.

One way to see the difficulty is to draw a bell curve for the vacuum wave function. Drawing the photon wave function in the same coordinate multiplies it by the horizontal coordinate. To reverse that change everywhere one would have to undo a zero at the origin. Correlations with inaccessible light force a successful local operation to undo it on a whole family of test waves, including waves concentrated as close to zero as we want. No physical measurement outcome has unlimited gain. The [proof](twoaxis-proof.md) says precisely which photons and which locality assumption make this argument work.

The geometry predicts the mismatch from two shapes and their oriented area. Ordinary quantum optics then supplies the photon, the coherent joint projection and the probability rule. The calculation explains a difference between two instruments within the same theory. It supplies no derivation of a universal quantum of action. The next issue is how often an almost perfect result can occur.
