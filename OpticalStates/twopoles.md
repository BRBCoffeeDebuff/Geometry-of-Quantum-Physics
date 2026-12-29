# 42E · Split the light before storing it

[Proof](twopoles-proof.md) · [Readout and controls](twopoles-check.md) · [Search and design](twopoles-protocol.md) · [Index](README.md)

Imagine two notes, one high and early, the other low and late. A single ringing chamber may need to listen to a new pitch while still remembering the first. Split the incoming light in two and give each arm an independently tuned chamber. Half of the photon pairs go the wrong way for this plan, with both in one arm. For the others we can choose two separate times to stop listening.

**There is a sharp advantage in the worst case.** Write $L$ for the product of the allowed duration and angular bandwidth, both measured as rms distances from fixed references. Double a large $L$. In the least favorable case, the best guaranteed chance of having one photon at each output scales down by a factor of four with two independent chambers, versus eight with [one chamber followed by a splitter](earlychirp.md). These are powers for large $L$, with different constants. Specific pairs can prefer the single chamber by a large factor.

![Bounds at both outputs and a pulse train with adjustable phases](twopoles.png)

There is also a simpler option. If all we need is a count, send the entire arrival window to two broadband counters. It wins decisively under the assumed flat response. The chambers are useful when we want to ask **which wave shape** was occupied.

## How much can knowing the wave help?

Build one wave from 128 little pulses. Use the same wave twice. At a narrow central tuning the chamber collects 74.6% of a single aligned wave. Reverse the sign of selected pulses. At the very same setting the chamber collects 0.61%. A scan of other settings found 3.06%. That last number is a sample, with no claim it is the best possible. The proof gives an upper bound for **every** tuning, even with advance information. It uses a known sequence that keeps any consecutive stretch of pulses from building a large, steady oscillation.

An ordinary wave calculation gives these fractions. To predict a pair of clicks we also used the usual quantum rule for routing photons and a calibrated detector model. Geometry describes how well the chamber fits the wave. The calculation still assumes the number of photons and what a registration means. Next we ask whether measuring the fraction inside two windows can replace assumptions about unobserved long tails.
