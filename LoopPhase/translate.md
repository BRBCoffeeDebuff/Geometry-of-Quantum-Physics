# 29X · Can a surface tell when a pulse arrived and give it back intact?

A time label can mean two different things. In a simulation it might be the number of an input socket. In the laboratory it could mean that the **same pulse** arrived a little later at the **same socket**. A device can copy a socket number. Copying a genuine delay is more demanding.

**A closed, energy-conserving surface that returns each of two delayed pulses perfectly cannot retain any information about which delay it saw.** This holds even for two pulses that can be distinguished perfectly if one is allowed to consume them. Include the reference beam, clock, drive and memory in the apparatus. They must start in the same independent state on both launches. Assume the pulse energy is bounded below. No cap on apparatus size or energy variance is needed for this exact conclusion.

Here is the clue. Shift the entire experiment by a very small amount and compare the resulting wave with the original one. Energy conservation preserves this comparison. Even when two arrivals have zero overlap at one particular delay, a tiny change can give them a nonzero overlap. If the waves return intact, the marks must carry exactly the original apparatus overlap for every such shift. As the shift goes to zero the two marks become identical.

The [earlier recorder](survival.md) used independently controlled time labels. This result rules out interpreting that ideal return channel as a closed interaction with genuine time translates. A reference supplied outside the calculation, a changed pulse, or a detector that absorbs it changes the experiment. A hologram that reconstructs a pulse with a separate reading beam must count that beam too.

## Two tones make a small clock

Use two frequencies whose difference is one beat per second. The two components add at the start and have opposite relative sign half a second later. Call those states early and late. They are orthogonal states of a periodic clock. They are not localized single pulses.

Run two checks on the device. Sometimes send early or late and count how often the opposite time state comes back. On other launches send just one frequency and count how often the other frequency comes back. A proposed recording law with remaining temporal coherence .2 predicts **zero wrong times and 40% frequency changes**. These two numbers can coexist in an externally driven calculation. They cannot both occur under the closed energy balance above.

![Equal frequency-change rates and different apparatus energy histograms give a floor on return error](translate.png)

Suppose the surface has three energy levels, spaced by the difference between the wave energies. For a low-frequency input the final apparatus probabilities in one example are 50%, 40%, 10%. For a high-frequency input they are 10%, 40%, 50%. The surface must pay when the wave gains energy and collect when it loses energy. Those two energy patterns retain some information about which frequency went in. This limits how faithfully the two frequencies can recombine.

Take the square root of each fraction. The two resulting unit vectors have a dot product of .8472. **Half the shortfall from one gives a minimum wrong-time rate of 7.64%.** A phase-aligned device reaches it. Randomizing the initial apparatus phases raises it to 27.64%. A deliberate phase change raises it to 47.64%. The energy bars stay the same throughout. The geometry gives a sharp limit for these histograms, not a prediction of which phase was prepared. A different amount of stored energy or a different distribution can change the limit.

## A test without opening the memory

Even knowing only that the final apparatus energies span two wave gaps gives a conservative lower bound of **4.17%** wrong times at 40% frequency changes. This version tests both rates on the same device without assuming one exact rate.

On each launch draw the time test with probability .8 and the frequency test otherwise, with a fair choice of the two inputs within each test. Score one for a correct time return or a changed frequency, according to the test chosen. Log every launch and score missing or invalid readouts zero. The conservative score ceiling is .847214. The ideal controlled calculation gives .88.

For 2,280 independent launches, **at least 1,976 points** challenges the closed, two-frequency, two-gap model with its calibration. With total adverse score uncertainty .002 on each side, the size is below 1% and design power above 95%. The main hazards are an uncounted drive, timing information carried by the preparation apparatus, or leakage outside the stated wave and energy ranges. Verify the energy spectrum, isolation, phase settings, detector efficiency, false reports, single-excitation preparation and absence of a test-choice side channel independently. The numerical rule requires hard support or a separate bound on any exceptions. No experiment has been performed.

## What survives

The useful geometry is a distance between **energy distributions** and a symmetry of **time shifts**. The proof depends on ordinary quantum evolution. The amplitudes in the example can also be propagated by a linear wave network in the enlarged space. The same power spectrum alone does not certify a record. This test constrains a closed implementation of a proposed detector law. It neither rules out ordinary photodetection nor yields an action unit. We assumed the energy spacing per frequency when defining the test.

[Proof and reproduction](translate-proof.md) · [Literature and plan](translate-protocol.md) · [Cumulative record](README.md#29x--can-a-surface-tell-when-a-pulse-arrived-and-give-it-back-intact) · [One pulse](../ONE_PULSE.md)
