# 41U · A clock can fix the cost

Imagine a pulse arriving at a station. The clock has a mark set by the source and a calibrated path delay. Record the fraction that reaches the station **before the mark**. How much can this one number tell us?

For the two [waves with identical frequency spectra](twinpower.md), the early fractions are 21/58 and 1/2. That distinguishes their least preparation costs. More generally, the early fraction and a frequency histogram on separate copies suffice for any pure pulse in our first three shapes. The clock mark must be set independently. Moving it to the observed median makes the fraction one half by construction.

![Different early fractions at the origin on the left. The two clock traces on the right coincide despite different phases.](twogates.png)

The reason is that changing one hidden phase factor shifts energy to one side of **every** deadline, with at most one exception. At the source mark that exception only occurs when the costs already agree. With any other single deadline a carefully chosen pair defeats the test.

## Can both instruments together see the whole wave?

No. The two pulses on the right have opposite spectral phases at every frequency. Even with perfect instruments their entire time and frequency histograms match. Their interaction costs also match. Combining modes with a controlled relative phase could tell them apart.

The time here labels Fourier components reaching an ideal receiver. It is separate from the duration of the preparation and from any hypothesized search for a nearest detector. The measurement says nothing about why one launch gives one count.

[Proof and exact exceptions](twogates-proof.md) · [Receiver and controls](twogates-check.md) · [Prior work](twogates-protocol.md) · [Index](README.md)
