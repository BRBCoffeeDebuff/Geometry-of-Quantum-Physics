# 34N · What does a pulse receiver need to know about phase?

[Research record](README.md) · [Prior work and controls](reference-protocol.md) · [Proof](reference-proof.md)

Take the light pulse in [the sheet picture](budget.md). The receiver has to say yes every time it sees the original pulse. How rarely can it say yes to the same pulse shifted by one unit of time?

The ideal answer was **35.35%**. That assumed a projection onto the original quantum state. Building that projection requires a phase reference. Imagine sending a second pulse alongside the first as a reference, with its phase fixed relative to the source. Allow measurements that preserve total excitation number. An external clock can still define the temporal modes.

| Receiver | Chance of accepting the shifted pulse |
|---|---:|
| No phase reference, best mode test | 69.77% |
| Reference averaging four excitations, watch only the difference port | 43.52% |
| Same reference, check all modes that should be empty | 40.49% |
| Ideal projection | 35.35% |

An ordinary splitter combines the signal and reference so one output is empty for a true match. A better receiver also checks the **shape** of what enters. A pulse can put light into a mode orthogonal to the original shape even when the difference detector stays quiet.

![The best coherent reference test approaches the ideal limit slowly. A deliberately shaped superposition of number states eventually approaches it faster.](reference.png)

## What the proof changes

No finite independent reference with bounded mean number reaches the ideal limit exactly for this pair if true matches must always pass. For an ordinary coherent reference the excess falls inversely with its mean number. General quantum references can reduce that excess in proportion to the **inverse square** of the mean number. The proof includes a lower bound, even if very large reference pulses can occur rarely.

The prepared reference matters as much as its size. One example puts different **amplitudes** on the number levels following half a sine wave. It actually performs worse than the ordinary reference at mean four. At mean 20 it is already within .005 of the ideal. The best coherent test requires a mean of at least 47.41, or 48 if restricted to whole-number budgets. The difference port alone needs 74 at whole-number budgets. These examples use the [same signal energy](reference-data.csv). The more general receiver can require joint measurements within entire number sectors. The simple shapes in the plot do not give that hardware for free.

## Try the comparison

Use a pulse with the calibrated temporal shape, unit mean number and a coherent reference with mean four. Randomize whether the signal is original or shifted, preserving the relative phase to the reference, and record all results. First calibrate acceptance on the original with the same hardware. Then compare the shifted-input fraction predicted by the simple and optimized mode networks. Confirm the mode sorter independently on the original shape, on an orthogonal input, and on known superpositions. Check delay, leakage of outside phase information, phase drift, detection efficiency, dark events, detector recovery and availability. Count a yes only when the designated modes are all found empty. A dead detector cannot certify vacuum.

Use [22,503 independent shifted launches](reference-test.csv) per receiver under total absolute probability bias at most .005 per law. Use midpoint 0.42006234. Reject the simple prediction below this value and the optimized prediction above it, allowing one-sided error under .01 for each specified law. A range from unresolved outcomes must be entirely on the rejecting side. This is a check on the two designs, without an optimality claim about a real device from those counts alone. At 95% efficiency with .001 dark probability, the optimized network gives about .42325, enough to mislead this test. See [response controls](reference-network.csv).

**Check the word “always.”** Even a small probability of rejecting a true match can improve the apparent performance on the shifted pulse. At mean four the ideal probability would require at least 0.001750 false rejection under the coherent-reference restriction. With zero failures in [2,630 independent true matches](reference-slack.csv), the exact one-sided 99% upper limit falls below this figure. That is a separate calibration calculation, before any joint confidence claim. No finite calibration proves exactly zero.

## Assessment

The sheet tells us the ideal distance. Number conservation tells us why reading that distance costs a phase reference. Conventional quantum optics gives both answers. The only step available without quantum probability assumptions here is the classical calculation of the output wave amplitudes. No physical data have been taken.

The distinction between number and energy is essential. Moving an excitation between two colors can preserve number and still require work. This calculation has paid for the phase reference in mean number, leaving mode selection, timing, external driving and readout resources unspecified. A closed receiver conserving actual energy is a different problem.
