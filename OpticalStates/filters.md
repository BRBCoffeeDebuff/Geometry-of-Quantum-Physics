# 38D · How much of a quarter turn fits inside the clock window?

[Why the universal detector failed](blank.md) · [Plan and prior work](filters-protocol.md) · [Proof](filters-proof.md) · [Predictions and checks](filters-check.md) · [Index](README.md)

Put a template of a pulse on a recording of a light wave. Slide a second template into the same clock window. A receiver can be calibrated to respond to the sum of the two squared matches. For this note a unit increase in that sum multiplies the blank probability by $1/e$. How quiet can such a receiver be on the vacuum?

Turn the **whole** first template through a quarter cycle at every frequency. A part usually sticks out of the window. Call the absolute overlap of the turned shape with the second template $r$. Both templates are normalized and mutually perpendicular in the real wave coordinate.

**The smallest probability of a nonblank response on vacuum is half the missing overlap, $(1-r)/2$.** This is the best value among fixed quantum measurements with the specified response on every coherent wave. At sensitivity $\lambda$ between zero and one, multiply by $\lambda$. This translates established Gaussian measurement theory into a rule about two templates. It does not predict dark counts for arbitrary detectors.

| Two templates | Quarter-turn overlap | Minimum response to vacuum at unit sensitivity |
|---|---:|---:|
| Two commuting quadratures | 0 | 50% |
| A flat template with its best companion inside the same window | 0.5774 | 21.13% |
| First and second sine shapes, with an appropriate sign | 0.6920 | 15.40% |
| A full shape and its unrestricted quarter turn | 1 | 0 |

## Turn a pulse while keeping its total action fixed

Prepare a coherent pulse matching the first sine template, with mean occupation one. The predicted blank rate at the optimum is 31.12%. Turn the pulse through a quarter cycle. The receiver sees less of the turned shape and the blank rate rises to 52.41%. A complete-mode counter with the same direct calibration gives 31.12% at both phases. Both are ordinary quantum predictions for different devices.

![Two sine templates give different blank rates under phase rotation. In a separate family faster oscillations in the same time window permit ever smaller responses to vacuum.](filters.png)

**Why can adding a second template make a detector quieter?** A meter measuring just one component must live with the spread of that component even on vacuum. A full pair allows a different measurement. A photon counter can check whether the oscillator is in its ground state without reading out both components separately. A partial pair sees a noisy oscillator. The mismatch sets the amount of noise.

**Why duration alone fails.** We can fit faster wiggles under the same smooth envelope. The turned version can then fit almost entirely inside the same interval. No strictly positive minimum holds uniformly over all choices of templates. Faster wiggles cost energy at fixed action. Moreover the interval here belongs to the causal half integral of the field. Building that coordinate can require memory of the earlier field.

The geometric account saves a calculation once the templates are specified. The conventional one-oscillator derivation supplies its explanation of vacuum noise. We still supply the templates, their sensitivity, the action unit and the existence of a binary record.
