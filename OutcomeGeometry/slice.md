# 35F · How much of the other beam does the reader need?

[Comparison and prior work](slice-protocol.md) · [Derivation and simulations](slice-proof.md) · [What was in the tap](weak.md)

In [the last experiment](weak.md) the small tap carried light but could not distinguish two phase settings. The missing information was in its relation to the much larger beam left behind. Give a reader the tap and a fraction of the other beam. We can use this extra light two different ways.

* **Put a wave back together.** Start with a balanced superposition of two paths. One leaves all the light in the original beam, the other sends some into the tap. Read the accessible light with a balanced mixer and use the counts to adjust a path phase. Measure the plus output of a final path interferometer.
* **Identify a setting.** On new trials choose between two paths which divert the same amount of light, one third of a turn apart. Let the reader try to guess the path. This is a different measurement on a different pair.

Send exactly 64 photons in and set the nonempty tap to receive one on average. Here are theoretical best scores.

| Fraction of retained beam available | Put back together, plus rate | Identify a setting correctly |
|---|---:|---:|
| None | 80.21% | 50.00% |
| 1/64 | 95.90% | 90.99% |
| Half | 99.90% | 98.71% |
| All | 100% | 98.77% |

![The two tests improve as the reference grows. A vanishing fraction of a growing beam can still provide a growing reference.](slice.png)

The important quantity in the weak-transfer limit is **how many photons the reader gets as a reference**. Take the square root of the incident number on average. The fraction then goes to zero while the reference grows. Both tests approach their full-access limits. Keep the reference at just one photon on average and the gap persists.

## Exact recovery asks much more

Return to all four paths. A message must either identify one path without error or permit exact phase correction on any unknown input. [With full access](silence.md) this is possible at the settings above. With **any** missing fraction the promise fails for every finite incident number.

There is a simple reason. Sometimes all the light is in the inaccessible beam. The reader then has vacuum on both inputs. Every path could have produced this event, so it cannot identify a particular one. But the event is more likely on the path without a tap. It changes the proportions of a superposition. Phase changes cannot repair that. The [proof](slice-proof.md) shows why even a measurement mixing vacuum with other photon numbers cannot evade this case.

With half of the retained beam supplied, that single failure case forces only about $2.1\times10^{-21}$ probability of a wrong interference result on a balanced check, counted over all launches. This is a lower bound attributable to one event. Other cases can cause more loss. Mathematical impossibility of perfection says little about the practical size of the effect.

## A comparison worth measuring

Use the first pair and randomly switch access between none and 1/64, after the path-controlled rotation. Hold the source and tap fixed. Combine the available modes with a quarter-turn relative phase on a balanced mixer. Measure both occupations, send the difference to a path phase shifter, then read the plus port. Do this on every launch, including events with zero detected photons. Keep the original paths coherent through the feedback delay. Separate controls should verify the first rotation, loss, mode indistinguishability, number resolution, phase correction, control leaks and storage time. With no feedback, a change of access must leave the unconditional path statistics unchanged.

Compare the two unconditional plus frequencies. The stated model gives a .15695 difference. A loss that could never be corrected by recovering some of this light would give zero. Use [983 independent trials per setting](slice-test.csv) at .01 absolute total systematic uncertainty and .01 directional risk. Reject zero if the smallest possible difference exceeds the .078477 midpoint, and the specified model if the largest lies below it. Use the unrounded table value. Keep unresolved inputs, incorrect number flags, missed and late results as an interval of possible binary scores. Source preparation and feedback at fixed photon number are demanding. No experimental data are assumed.

The result is ordinary quantum optics. The geometry simplifies the optimal feedback to the angle between two directions recording how likely each photon is to be available. The number state, controlled rotation, photon counters, loss mechanism and causal communication of the result all remain physical inputs.
