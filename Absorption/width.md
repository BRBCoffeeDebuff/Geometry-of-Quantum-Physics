# 30K · What can hide in a nearly fixed payment?

[Research record](README.md) · [Prior work and frozen comparison](width-protocol.md) · [Derivation and checks](width-proof.md)

Suppose one lamp seems to take exactly five energy units. A closer inspection shows that it can take any amount between 5 and 5.02. The rest of the machine gets the balance. Could that tiny range replace the [many internal states](room.md) that helped the receiver tell two possible arrival times apart?

**Yes, if we ignore relative timing.** The wave describing how energy is divided can have one arch across that little interval, eight alternating arches, or more. All those shapes fit in exactly the same range of meter readings. They can be orthogonal, so a reversible machine can keep distinct alternatives in them.

There is a cost. As more turns are squeezed into the same interval, some of the waves spread out in the time difference between the two receiving systems.

![Two orthogonal energy-sharing amplitudes between 5 and 5.02. The eight half-wave mode gives most of its relative time readings outside the central window.](width.png)

## An example with three different times

* The **input** is one of two possible pulses separated by $\tau$. This is the question the lamps are answering.
* The **output comparison** uses the difference between a time reading on the meter and one on the remaining system. The green band in the picture accepts differences within $50\tau$ of zero. Energy is in units $B=2\pi\hbar/\tau$.
* The **duration of the physical interaction** remains unspecified. These calculations do not supply a stopwatch for the moment of choice.

At total energy 6.375, a meter gain of 5.01 leaves 1.365. Every split in the allowed range has the same sum. Measure only whether the gain is in the band, keeping the alternatives coherent. Then compare the outgoing times. For the one-arch shape **97.01%** of these readings fall inside the gate. For eight half-waves only **1.31%** do. Narrow the band tenfold and widen the time window tenfold and the fractions stay the same. Keep the original time window and the first fraction falls to 16.11%.

A [failed shortcut](width-erase.csv) tries to turn eight independent alternatives into the same outgoing shape with nothing else left behind. Equal success amplitudes then allow at most one eighth success for each alternative. The rest needs somewhere to go.

## What a surface can retain

In the model with one physical state per energy split per lamp, the useful quantity is

$$
M=\frac{\text{allowed energy width}\times\text{full relative time window}}{2\pi\hbar}.
$$

The numbers above give M = 2. To keep a fixed useful timing advantage as the range of unknown quadratic dispersion grows, M must grow at least proportionally. The [construction](width-proof.md#sufficiency-and-an-alternative-moment-bound) also suffices at that growth rate. The bound concerns ordinary phase comparisons in a receiver. It presupposes the conversion between time phase and energy, including $\hbar$. It cannot derive a universal quantum of action.

## A proposed instrument check

Send the [rounded pulse](roll.md) early or late with equal probability. Apply a hidden quadratic phase coefficient given by the sum of two independent uniforms between −8,192 and 8,192. Check for signal vacuum, one gain in the stated band and the other unchanged. Coherently filter the full band and measure the relative time as above. An exact energy reading before the time comparison would generally destroy the interference. Keep every launch. Score +1 for correct and −1 for wrong inside the accepted gate, zero for all other cases.

With only a single channel per split per label, even an arbitrary initial clock within the .75 budget scores at most .06647. A hypothetical receiver retaining the pair index separately can put each accepted alternative into the same green envelope and guarantee at least .10337. A signed sum **at least 5,500 over 65,536 independent trials** challenges the single-channel model. For .003 adverse mean bias the [size is below .00106 and power above .99986](width-cost.csv).

Check the band response and phase convention on separate calibration runs, including states with known relative delay. Test signal preparation, clock isolation, jitter, loss, recovery, hidden output modes and leakage of the random coefficient. A [phase ramp](width-control.csv) alone can move almost the entire green distribution outside the window while leaving its energy histogram unchanged. Strong bounds on calibration and on unseen modes would be needed to run the test. An electronics resolution setting cannot establish the underlying spectral support.

**Assessment.** The spread in payment can carry information that a lamp display conceals. Standard Fourier analysis explains the difference in timing. Ordinary quantum mechanics supplies the full probabilistic calculation. This result shows why even a very narrow payment band does not, by itself, establish a sharp energy transition or a unique recipient.
