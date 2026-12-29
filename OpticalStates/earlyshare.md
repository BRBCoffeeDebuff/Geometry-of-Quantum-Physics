# 40S · What counts as arriving too early?

[Two chirps](chirplimit.md) · [Prior results](earlyshare-protocol.md) · [Proof](earlyshare-proof.md) · [Simulation and proposed test](earlyshare-check.md)

Imagine a box that starts empty. Measure the energy that has entered by noon and the energy that has left. If it has no other supply and cannot run a deficit, the second reading cannot exceed the first. That sounds like an easy way to enforce sensible timing.

**It has a surprising consequence for our proposed converter.** Suppose the rule holds for every possible incoming pulse, all the way down to arbitrarily low positive frequency. Use the specified travelling-wave energy meters and an energy-conserving map from one input to two separate outputs. Then the box cannot sometimes turn that input into a pair with positive energy in both arms. An analogous result holds for a strong order on the arrival probabilities.

## Why the low notes matter

Pick the part of an outgoing pair where the second arm takes at least some chosen energy. An input below that threshold cannot produce this part. But low notes alone can imitate the **past portion** of any waveform arbitrarily well in squared error. They may need an enormous future waveform to do it. Add low notes that almost cancel the incident past. They cannot cancel the selected outgoing part because they cannot produce it at all.

If the early output must always be limited by the early input, this selected part must vanish. Lower the threshold as far as desired. The conclusion leaves the two possibilities of a whole transfer, including their coherent superposition. The argument uses time, frequency and linearity. It removes the [finite-rank assumption](chirplimit.md) at the cost of a rule for every pulse, even extreme ones.

![A conversion preserving total energy produces larger early values of both first-port arrival probability and combined energy than the original pulse. A delay of one time unit reverses the comparison at one cutoff.](earlyshare.png)

## Try to break the rule

Take the simple conversion that gives a flat spread of energy splits in [40R](chirplimit-check.md). By a half time unit before the pulse center, the chance of an arrival in the first port is **25%** against **14.64%** for the input. The energy comparison is different. Both arms together have delivered **14.64%** of the mean total against **9.08%** incident. Only **7.32%** has come out in the first arm. The first arm alone would miss the energy deficit at this cutoff.

The full pulse balances exactly. The converter passes that global check but fails the empty-box test. An extra unit of delay makes it pass at this cutoff and fail at a still earlier one.

## Is the stronger rule a law of nature?

The clock reading is a probability on a specified wave. No one has switched on a new signal at the pulse center. The incoming pulse already has tails in the past. Relativity restricts how a controllable change can affect a distant reading. It does not by itself supply either cumulative inequality.

The energy version would follow from a particular positive storage law and complete flux accounting. We have yet to derive that law for a microscopic converter. A powered device, an initial reserve, interaction energy or a detector with another response can change the accounting. Even the idealized energy formula here assumes free, distinguishable output modes and a restricted set of states. Ordinary quantum theory gives exactly the same comparisons for the proposed wave map. This is a consistency check on candidate mechanisms. There is no evidence of superluminal communication or a universal action step.
