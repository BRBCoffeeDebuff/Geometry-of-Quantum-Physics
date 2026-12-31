# 37B · Why a spare input can tell us which waves belong together

[The optical argument](chain.md) · [Proof](pairing-proof.md) · [Checks and apparatus](pairing-check.md) · [Comparison with earlier work](pairing-protocol.md)

A tone has two knobs, cosine and sine. Draw a box using both knobs of each of three tones. A machine might double the area of one face and halve the area of another. The box would keep its volume. A measurement of that volume could miss a change in the relation between two wave components.

The relation we need is called the **symplectic form**. Pick two small changes in the wave settings. They draw a parallelogram in each tone's cosine and sine plane. Add the signed areas of all these parallelograms. For any pair of changes the answer should stay the same when the machine acts, even if the machine mixes the tones.

## Try to beat certainty

Start with all inputs empty. Run a circuit backward, mix in a tiny amount of a spare empty mode, then run forward. Look at one output mixed with the spare and ask how often the detector stays quiet.

At zero mixing angle a perfect inverse restores the empty input. The answer is 100%. Change the angle slightly, in either direction. If the curve had a slope there, one direction would give more than 100%. **The slope must vanish.**

Changing which tones we mix and their relative phases probes different entries of a matrix. With the measured shift and reversal rules in the [proof](pairing-proof.md), applying this simple test to circuits of one, two and three passes forces preservation of every signed area sum. It also makes the active directions share a common effective transmission. No group of infinitely long control sequences is needed.

## A deceptive machine

Let the first mode stretch cosine by two and halve sine. Multiply both settings of a second mode by 1.5 and both settings of a third by two thirds. The volume is unchanged. Assign this imaginary machine the same empty-input response as the first stretch alone.

![The three-pass prediction crosses 100% silence on one side of zero. A second calculation with a smaller blank response still fails.](pairing.png)

One and two passes pass the slope test. Swapping the first two tones between three passes gives **100.72% silence** at a small negative angle. A different test already detects a problem on the second pass. Reducing the blank response removes that earlier failure on the checked inputs, yet three passes still predict 100.33%. Both are impossible probabilities calculated from broken rules.

## What we have gained

We can replace a geometric assumption about a whole optical device by conditions on measured probabilities. The machine must have a physical reverse, act locally beside a reference, change the empty response and carry added displacements in the specified way on the available preparations. It must treat preparations with identical measured distributions interchangeably. A machine that just rewrites ordinary wave labels can preserve the empty response and evade the result.

Conventional quantum optics gets the same geometry quickly by preserving the commutation relations of the wave components. Here the detector argument explains another route to that restriction. It fixes the kind of geometry, leaving its absolute scale free. It still presumes that each detector produces a record.
