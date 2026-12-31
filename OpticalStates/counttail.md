# 56U · The second count changes the answer

[Proof](counttail-proof.md) · [Checks](counttail-check.md) · [Literature and protocol](counttail-protocol.md)

Send either a blank or a weak pulse of known phase. Allow the detector to examine the whole proposed recording surface and use its own random numbers. Suppose the pulse moves the mean pattern by two noise standard deviations while leaving the noise itself unchanged. Can the detector imitate a photon counter?

A counter that lights up for **any count** can be imitated in the example below. One that can also say **two or more** cannot. An unusually large count is very strong evidence that the pulse was present. The noisy recording seldom gives evidence that strong.

| Gate record | Blank probability | Pulse probability required | Best pulse probability at that blank rate |
|---|---:|---:|---:|
| At least one | 3.9211% | 56.8289% | about 59.5% |
| At least two | 0.07790% | 20.5653% | 12.2280% |

The counter has a mean background of 0.04 counts per gate and detects 80% of a coherent pulse with mean photon number one. The conventional calculation just adds 0.8 to the background and takes Poisson tails. A classical wave meter with direct access to the incident intensity and an assumed Poisson emission rule gives those same probabilities.

![At two noise units the any-count test has spare capacity while the two-count test falls short. The separation required for the full record grows with the count limit.](counttail.png)

**Where the picture breaks.** For *any* two unequal positive Poisson means, the entire unlimited count record exceeds what any finite change of mean can give with the same Gaussian noise. Real instruments saturate. The left panel gives a finite comparison and the right shows the least separation required for a given display limit. These results assume a fixed reader with no separate access to the source. They leave open a recording whose fluctuations themselves carry a signal. Neither the amount of action per mark nor a rule for making a permanent mark follows from this calculation.
