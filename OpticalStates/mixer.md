# 37V · How much phase can fading memories carry?

[Plain overview](chain.md) · [Literature](mixer-protocol.md) · [Proof](mixer-proof.md) · [Checks](mixer-check.md)

The [previous construction](cut.md) gives the right distance between two pulses using meters with different memory times. But quantum optics also cares **which way a phase turns**. If the meters can exchange their current signals without adding gain or waiting any longer, how much of this second quantity can they supply?

Imagine driving all of them with one pure tone. Some respond nearly at once. Others lag behind by nearly a quarter cycle. To see why the range of lags matters, plot the collection of readings as one moving point with a coordinate for each meter. In one period it traces an ellipse. At fixed mean squared size a circle would enclose the most area. A tilted, narrow ellipse encloses less. A rotation can put the ellipse in the right plane but cannot make up the missing area.

| Allowed design | Tone known when building the mixer | Same mixer guaranteed at every tone |
|---|---:|---:|
| One fading memory at each rate | 77.12% | 63.66% |
| Two identical stages in series at each rate | 90.55% | 79.10% |
| Full reference phase using the waveform in time | 100% | 100% |

The percentages are fractions of the **oriented bilinear term**, before any conversion to a fringe or a count. Each system has the same total squared distance. The full reference rotation in time can use the future of an arbitrary waveform.

![A mixer optimized for one tone fails away from that tone. Testing more widely separated tones reduces the best mean score.](mixer.png)

**The successful construction.** Put equal ratios of decay rates equal distances apart on a ruler. Weight the readings to preserve their squared size. Apply the usual quarter-cycle operation along that ruler. This uses only simultaneous readings. With one stage it achieves exactly the $2/\pi$ fraction that appeared when combining the two sides of the temporal cut. Even an apparatus deliberately favoring some part of the ruler cannot guarantee more across all frequencies.

**The failed generalization.** That ceiling belongs to those memories. The two-stage control beats it while retaining causality and exactly the same distance. A detector would need a choice of dynamics. The minimum alone does not pick the dynamics. Ordinary complex wave analysis remains shorter for computing the phase. The geometry tells us what a specified instantaneous implementation can and cannot do.
