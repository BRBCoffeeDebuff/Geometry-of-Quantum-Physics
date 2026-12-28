# 31C · How a little extra light changes the answer

[Research record](README.md) · [Prior work and comparison](tails-protocol.md) · [Proof and tests](tails-proof.md)

The [previous calculation](gate.md) assumed the pulse had a definite beginning and end. Suppose a little light arrives before or after the expected time. Can it hide what happened in the middle?

**Take five equal flashes.** Call the middle three the signal. In the difference port each flash cancels the previous one. During the four comparisons that involve the signal, the meter sees nothing. The pulse train has an exposed beginning and end, but both are outside the meter's gate. No energy has disappeared. Most of it went through the other port.

![A pulse with equal outer and inner amplitudes. Curves show how longer observation raises the cost of hiding.](tails.png)

Of the five equal flashes, two are outside the window. The two together carry **two-thirds as much energy as the central three**. It turns out that this is the least extra energy that can hide the full signal. Compare four more flashes on each side, extending both the input and observation windows accordingly, and maintaining complete cancellation costs much more.

## Check the outer times too

Suppose the useful window remains three beats long. Measure the input energy during the beat before and the beat after. Keep the same four comparisons at the difference port. The following [sharp limits](tails-data.csv) use the two extra readings together.

| Energy in the two outer beats, relative to the middle | Least energy the watched exit can show, relative to the middle |
|---|---:|
| Zero | 14.64% |
| 1% | 11.32% |
| 10% | 5.55% |
| 25% | 2.24% |
| Two-thirds or more | Zero |

Anything further away in time is irrelevant in this exact two-path model. One missing outer reading or a late start can invalidate the guarantee. We saved [a failed attempt and a successful example](tails-controls.csv) of the timing problem.

**An instrument can use a simpler rule.** Take the energy at the watched exit and add half the energy in the two outer beats. This sum must be at least 10.23% of the central energy. If it averages .030 per unit launch, the central energy averages at most .294, before measurement uncertainty. We can make the two readings on separate, randomly chosen launches. We do not need the phase of each unknown pulse.

If we can directly measure the middle, do that. If we can watch both exits, add their energies. The bound helps when those options are unavailable. It is ordinary wave interference and works with a single photon under the usual measurement rule, too. It says nothing about the energy reaching a different cable or staying in a lamp until we specify how the pulse and the lamp are connected.
