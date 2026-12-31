# 38E · A quiet detector needs room for the turn

[Start here](chain.md) · [What is being measured](filters.md) · [Prior results](budget-protocol.md) · [Derivation](budget-proof.md) · [Checks](budget-check.md)

A pulse can stop at the end of a time window while its quarter-turned version spills outside. A detector comparing just two shapes in the window then pays a price. If calibrated to multiply the blank probability by $1/e$ per unit of squared match, it sometimes gives a nonblank response even on vacuum.

Can that response become arbitrarily rare? Yes if we can squeeze arbitrarily many oscillations into the window. **Limiting the incident pulse energy as well as the window length closes that escape.**

## A pulse with numbers

Use a simple arch, zero at the ends, in the action coordinate. Its height is proportional to $t(1-t)$ on a unit interval. Normalize the action to one $\hbar$. The mean angular frequency times duration is $7.5/\pi$, about 2.39. The more we know, the stronger the lower bound on the vacuum response at unit sensitivity.

| Available information | Minimum implied by it |
|---|---:|
| Only the window duration | No positive floor |
| Duration and this energy budget | At least 1.98% approximately |
| Also the energy of a second calibration formed by multiplying the arch by time from the midpoint | At least 5.64% approximately |
| The entire first shape and freedom to choose its best companion | 11.70% at the optimum |

The last number is exact up to rounding, under the ideal response law. It follows by keeping the part of the turned arch in the window, normalizing it, and using that as the second template. A real device could be noisier. The first template has finite field energy. The ideal second template can have sharp edges. Smooth approximations approach the same optimum.

![Left, higher energy lowers the bound on vacuum response. Right, concentrating the oscillations near the window center approaches the limiting rate.](budget.png)

## What is the cheapest way to get very quiet?

Stretch the clock so that the endpoints go infinitely far away. The quarter turn now has a simple frequency rule. A fast ripple on this clock stays almost entirely in the window after the turn. Near the ends the same ripple costs more energy on the laboratory clock. Concentrate the oscillations near the middle.

The least required product of duration and mean angular frequency grows to leading order as $2/\pi$ times the natural logarithm of the reciprocal of the desired response probability. In the limit, reducing that probability by many factors of ten costs about 1.47 units of the product per decade on average. This is an asymptotic rate. Use the [finite inequality](budget-proof.md) for any proposed measurement.

## Two kinds of clock window

[Note 26G](../Fields/quiet.md) found a related price for isolating a local field oscillator. Its energy belongs to an excitation **created by that oscillator**. Here the budget belongs to a known incoming calibration pulse. Its time window is imposed on the causal half integral of the physical field, which can remember the earlier field. The same clock geometry explains the leading cost in both cases. The stronger second term from 26G has not been assumed here.

These are bounds within ordinary wave and quantum theory under a specific response law. They give no lower bound on the work of a readout circuit. A counter that waits for the entire mode can be quiet on vacuum. An insensitive device can always stay blank.
