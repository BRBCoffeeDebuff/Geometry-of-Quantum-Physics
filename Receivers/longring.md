# 32U · One wave above threshold can hide many below

The [electron that always makes one quantum](orbital.md) uses the lowest frequency of a ring. Double the circumference and that frequency halves. Keep stretching and the certain quantum carries less and less energy. What if the instrument can only see frequencies above a fixed floor?

For a large ring there is an optimal way to spend the incoming energy if the goal is exactly one visible quantum. Give the electron about **2.649 times the energy at the floor**, measured from the charged ground state. In the ideal limit **82.85%** of launches give exactly one visible quantum. Almost none of those launches have just one quantum in the whole wave.

![The detector floor and the large-ring limit](longring.png)

## Why a counting puzzle helps

For an electron with a fixed energy in steps, imagine numbering that many cards. Shuffle them, recording which card moves into which position. Follow the moves until you return to the starting card. This is one cycle. Repeat with unused cards. Each cycle of length $m$ stands for one quantum with energy $m$ steps. This picture reproduces the quantum count distribution for this preparation. It does not describe a physical shuffle inside the wire.

With three cards there are six shuffles. One leaves every card fixed, giving three small waves. Three exchange just two cards, giving one double and one small wave. Two cycle all three cards, giving one triple wave. An instrument that misses the smallest waves sees exactly one in **five of six** cases. Only two of six really have a single wave. With four cards the same instrument sees exactly one in 20 of 24 cases. Those two preparations tie for the maximum at this resolution.

## What a receiver could report

An ideal frequency separator routes every density oscillation at or above the 64th harmonic into matched vacuum modes. A number-resolving counter totals these modes over the entire preparation. The slower waves are unobserved. With an extra electron prepared at grade 168 the model predicts

| Report | Probability |
|---|---:|
| No resolved quantum | 9.780% |
| One resolved quantum | 82.851% |
| Two or more resolved | 7.369% |
| Any response on a binary counter | 90.220% |
| Just one quantum in the entire wave, with a fully resolving counter | 0.595% |

The final two rows are alternative questions. Calibrate the transfer and number response with individual and paired probe modes, especially around the edge. Verify source purity, thermal background, harmonics above the input, unused ports, counter recovery and dark reports. Lost members of a pair can mimic a single. If total upward error in one-resolved probability is independently bounded by .02, reject the no-vacancy source with this calibrated threshold above .8885115 singles in 2,048 independent resets. The one-sided Hoeffding false alarm bound is .00143. A directly prepared single above threshold with .97 correct reporting has miss bound below $1.9\times10^{-7}$ even with .02 adverse error. The [synthetic cycle sample](longring-test.csv) has 1,694 visible singles but only 16 true singles. Those are simulation records, not experimental observations.

## What changed

The exact one-quantum conversion does not survive at fixed nonzero energy when the spacing disappears. Counting only fast waves is a different test. The familiar permutation calculation is shorter here than evolving many coupled amplitudes. It relies on the known quantum expansion of one added electron and supplies neither exclusion nor the action unit. The conventional count law is identical. Real frequency-dependent coupling could change the optimum. Test that next.

[Proof of the finite optimum and limit](longring-proof.md) · [Prior results and comparison](longring-protocol.md) · [Data](longring-data.csv) · [Code](longring.py) · [Reproduction](README.md#replay)
