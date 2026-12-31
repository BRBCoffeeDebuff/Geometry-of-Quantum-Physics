# 40W · Can the counters stop listening?

[The band calculation](visible.md) · [Comparison](timedpair-protocol.md) · [Proof](timedpair-proof.md) · [Checks and test](timedpair-check.md)

Imagine a receiver that has to ignore slow variations and can listen only for a few microseconds. Could both counters still register pieces of one incoming vibration? In the [octave junction](octaves.md) model, **yes, on at least 17.45% of all launches** under the stated conditions. A junction that sends the one vibration through whole gives zero ideal double counts. Both are predictions within conventional quantum theory. Neither has been observed here.

![Coincidence floor versus listening time. A separate graph compares late and early misses of whole pulses with smooth and abrupt spectral edges.](timedpair.png)

## What the clock changes

A frequency chart says how much of each tone arrived. Slide the entire pulse in time and that chart stays the same. In a numerical control, the window caught over 99.99% of a whole filtered pulse. After a shift of twice the window's half-width it caught less than one part in a million. A frequency chart alone cannot certify arrival.

The calculation fixes the clock first. Give the input a sine-shaped spectral amplitude falling to zero at both edges and align its peak with the reference time. Filter out slow signals gradually with two ordinary causal stages. A bound on how rapidly the outgoing amplitudes change with frequency then limits the amount the time window can miss. This works even though the frequency chart contains structure on arbitrarily small scales.

## A worked example

Take the reference frequency as 10 GHz. Prepare one excitation between 9.99 and 10.01 GHz. Set each filter corner to 40 MHz and listen for about 3.18 microseconds on each side of the predicted arrival. Feed the filtered signal to a balanced splitter with its spare port in vacuum. Count whether either, neither or both receivers fire, with independent 80% efficiency after filtering. Count every launch.

With unlimited listening time the conservative bound after filtering is about 18.26%. Restricting the window costs at most 0.81 percentage points. The actual loss could be much smaller. The [proposed comparison](timedpair-check.md) shows how much extra error a finite test could tolerate.

The simplest conventional calculation uses the same Fourier transform and photon counting rules. Geometry explains the cost of a finite window through the length of a changing amplitude vector. It has yet to explain the source of one excitation, a material counter or a unique record. A filter that respects time order does not automatically make an ideal time measurement a local physical interaction.
