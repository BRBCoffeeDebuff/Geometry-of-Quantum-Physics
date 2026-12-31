# 67A · Switch the phase before the paths meet

[Index](README.md) · [Prior work and test design](beforetail-protocol.md) · [Program](beforetail.py) · [Data](beforetail-data.csv) · [Predictions](beforetail-law.csv) · [Trials](beforetail-trials.csv) · [Replay](README.md#replay)

The [leading-edge reader](earlypiece.md) worked because it could remember how the first arm started. Change the phase of that arm **only when the delayed light arrives**. Two passages through the apparatus can now look identical to a lamp up to a chosen deadline. Light arriving later would reveal the change, but it cannot change an already latched answer.

For eight equal slots the one-photon prediction is **93.75%** disagreement among the chosen pairs before the deadline. The prediction drops to **77.14%** in our noisy example. The local wave model is bounded by **66.67%** if each repeated history is identical and the decision uses no later information.

![The imaginary parts at A match until the deadline. With sufficient slots the predicted rate rises above the triangle bound.](beforetail.png)

**Physical scope, updated after [67C](erasepath.md).** This argument uses envelopes with exact time boundaries. Distinct square-integrable complex waves with frequencies bounded below cannot agree exactly on an open interval. The analytic amplitude need not itself be a causal detector input. Applying this result to a real receiver requires a separate account of what that receiver can read.

## Switch in the gap

Use the [66W geometry](watchedtap.md), with a quarter of the power in the prompt arm, a balanced final mixer, and three possible settings. A *single* incoming temporal mode consists of $n$ identical pulselets, each with amplitude $1/\sqrt n$. Their separation equals the time delay in the surviving part of the tapped arm. Allow a gap between pulselets. Align the three local clocks by known transit times. There is no need to send the measurements from one station to another.

For the first slot give the prompt field phase zero in all settings. For slots 2 through $n$ use the following fixed phase pairs. The second phase includes compensation for the propagation phase of the delayed arm. The tap is upstream of these changes.

| Pair | Fraction at C | Prompt phase after first slot | Delayed phase |
|---|---:|---:|---:|
| AB | 0 | 0 | $\pi/2$ |
| AC | 1/2 | $\pi/3$ | $\pi/3$ |
| BC | 1/2 | $-\pi/3$ | $2\pi/3$ |

In slot one A and B both have amplitude $1/\sqrt{8n}$. In every overlap slot the [66W table](watchedtap.md) holds divided by $\sqrt n$. A sees exactly the same complex field in AB and AC for the first $n$ slots. B does likewise in AB and BC. C sees an identical whole pulse in AC and BC. The statement includes the dark gaps in this ideal mode model. The extra delayed pulse at $n+1$ differs.

A causal answer at the end of slot $n$ is a function of the local history so far and prior instructions, assumed independent of the choice. Freeze those instructions. Three repeated answers have at most two pair disagreements. This requires no continuity bound, no approximation of a derivative and no bound on memory. All launches count. A quiet latch stays in the denominator even if a mark later appears in slot $n+1$.

## Predict the instrument

Either repeated late lamp gets action fraction

$$
 w=\frac{1}{8n}+\frac{n-1}{2n}=\frac12-\frac{3}{8n}
$$

before the deadline. The repeated tap gets $1/2$. A single photon in this same mode, lossless evolution and ideal latches thus give mean disagreement

$$
 \frac{2w+(w+1/2)+(w+1/2)}{3}=1-\frac1{2n}.
$$

This follows directly by adding single-photon weights for the observed bins. At $n=1$ it gives only .5. Simply having a delay is insufficient. At eight slots the late action fractions are .09375, .03125 and .03125 in the three rows. A common rule that discards these arrivals would change the comparison.

Use the [66W noisy source and counters](watchedtap.md), measuring silence on a subset by its **pre-deadline** weight. The [independent enumeration](beforetail-law.csv) propagates up to two photons through all arrival slots and includes loss, the OR of the flags and the early dark probability. It agrees with the subset formula within $10^{-10}$. The simulated late flag is a separate monitor of any detected tail photon with efficiency .85 and no false events, after the deadline. It requires recovery or separate hardware. It has no effect on the score. Sum both late strata of the [trial table](beforetail-trials.csv).

| Eight-slot control | Predicted mean | Maximum mismatch of repeated early slot amplitudes |
|---|---:|---:|
| Switch before first overlap | .77138 | below $10^{-10}$ |
| Static phases from the start | .77138 | .125 |
| Switch one slot too late | .76292 | .125 |
| Independent loss of arm coherence for each photon | .65277 | No single coherent field in this control |

The static case has identical counts to the switched case. Its early complex field gives away the setting as in 66Z. Thus equal rates alone do not justify applying the bound. For the dephasing control each photon routes independently according to intensities without cross terms. A common random phase per launch would give different multiphoton correlations.

## What could go wrong?

Use a source trigger and a hardware latch whose deadline precedes the distinguishable tail by a measured margin. One possible schedule uses pulselets of duration 1 ns separated by 10 ns, switching in a gap and latching 5 ns after the start of the last prompt slot if the response time permits. Characterize rise time, sidebands, transient fields, path dispersion, reference phase, dark counts, efficiency, source statistics and the timing of actual decisions. Retain failed and late records and count unconfirmed marks as absent. If the readout waits for the tail and then assigns earlier timestamps, the proof fails. Locality here is a restriction on wave histories and available information, with no Bell claim.

A simulated 15,412 of 20,000 trials scored one. With independent choices and launches, adverse bias at most .018 and threshold .726, false rejection is bounded by $\exp[-40000(.726-.018-2/3)^2]$ and miss risk by $\exp[-40000(.77138-.018-.726)^2]$. Conditioning away blanks would invalidate both. A tiny uncontrolled tag can cause a large bias for an unrestricted reader. The [private timing model](timedpair.md) quantifies one very specific relaxation.

The phase program removes the ideal leading-edge decoder's first clue. It does not derive the incident number distribution or the energy cost of one mark. The remaining efficiency cost is partly in the last delayed pulse. Can we reduce it by shaping the train?
