# 29V · Can a label come for free?

Send four pulses onto a surface. Recombine them and read four light levels. In a second run someone has added a small screen to the surface. It starts blank. Sometimes it displays which of the four arrival times was present. Can the light levels tell you whether the screen is right?

**The same four levels allow very different answers.** At the least possible amount of joint motion needed to change the wave, the screen can stay blank. Or it can give a useful but fallible answer. It cannot give even one kind of perfectly reliable answer at positive rate. For that, some of the wave returning to the originally bright output must also move the screen out of its blank state.

![Four equal-height pairs of bars and the additional rotation needed as accuracy rises](pointer.png)

Read the picture as two interleaved experiments. Send a wave spanning all four times to measure the bars. On separate launches use a single, randomly selected time, known by the experimenter, to check the screen. Keep the same device and settings in both experiments. No individual pulse in the superposition is assigned a hidden true time.

## A worked comparison

Wait four inverse dephasing rates. Keep the entire returning wave curve fixed and require a report on 60% of launches. The other 40% remain undecided. Rotation counts the integrated half spectral width of the **whole** apparatus in the interaction frame.

| Device | Rotation in radians | Right per 100 launches | Wrong per 100 | Matched output with a report per 100 uniform waves |
|---|---:|---:|---:|---:|
| Least possible motion | 1.01473 | 44.98 | 15.02 | 0 |
| Intermediate | 1.09313 | 58.43 | 1.57 | 7.5 |
| Perfect when it reports | 1.18099 | 60 | 0 | 15 |

The last device turns an extra 0.16626 radians. If only its final wave mattered, 1.14282 radians would suffice in total. That distinction is easy to miss when reasoning from a single finished image, including a holographic reconstruction.

Why do errors help? At the start all amplitude returns to the matched output and the pointer is blank. The initially dark outputs acquire amplitude later. Their amplitude can already point toward a report without needing an extra turn. For four possible times those three outputs carry only three independent components. They allow up to three correct reports out of four on average among reports, falling a little short at the requested report rate. To write the fourth component one has to turn some of the original bright amplitude as well.

## A way to challenge the model

Use a programmable four-mode device, a separate blank memory and one heralded excitation at a time. Send the uniform wave. Count **a report and a matched return on the same launch**. This is one returned excitation plus a memory indication. Log every launch, also recording missing, multiple and inconclusive readouts. Before data taking verify preparation, blankness, Fourier alignment, timing, all active generators and the channel along the path on separate calibration runs. Bound efficiency, leakage and false coincidences independently.

If total motion is within .01 radians above the least unread motion, a conservative upper bound on the joint event is 2.04%. With total probability bias at most .002 per hypothesis, **six or more events in 69 independent trials** challenges this budget and calibration at size 0.454%. Power against 60% perfect reports exceeds 95%. Real apparatus cannot have the exact initial singularity required by this exponential model. One can use a smooth physical ramp of the exposure coordinate from zero. The same length applies. In practice the test requires independent bounds on the actual length and on calibration errors. A count excess by itself does not establish that a single report was correct.

## Which claim failed?

A useful report need not cost extra motion, and reading a label once does not make it permanent. In a binary example the pointer is guaranteed accurate whenever read once. Read it earlier too, and a previously visible answer can go blank with probability 6.70%. One measurement changes the later statistics. A lasting detector record needs another argument.

Ordinary joint quantum evolution constructs all these examples. A coherent wave network has the same intensity geometry. A random phase screen can leave no report. The model still uses the readout probabilities, an externally specified scale and a separate memory. It explains a relation among them, without explaining the occurrence of one event.

[Proof and numerical checks](pointer-proof.md) · [Comparison registered first](pointer-protocol.md) · [Research record](README.md#29v--can-a-label-come-for-free) · [Cost of the returning wave](speed.md)
