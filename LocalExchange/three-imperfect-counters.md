# Can imperfect counters pass the test?

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Research record](README.md#research-record) · [Where the original bound came from](the-cost-of-silence.md)

**Yes, a tiny detector difference can fool the original test completely.** Give three receivers equal light. If one is just a little easier to trigger, it can make the only mark on every trial. The light can even stay the same as we rotate the mixer. Three equally strong, mutually incoherent input shapes do that. If the three receivers take turns being easiest, their individual counts can look right too.

Two repairs survive under different assumptions.

| What can the lab guarantee? | What to keep | What can go wrong? |
|---|---|---|
| One receiver is always among the hardest to trigger | [78C](lastlamp.md) keeps each receiver's name and counts simultaneous marks | If the hardest changes, a field can imitate even the labels of a uniformly mixed single photon |
| Thresholds are within 0.1% of one another, even if the order changes | [78D](dimonce.md) adds a secret coin that sometimes turns down the light by about 4.76% | A source that learns the coin can just brighten its pulse |
| The mixer has only finitely many settings | [78E](sixdials.md) gives an explicit way to draw and calibrate them | Sharing random numbers between dials can spoil the test even when each dial's own histogram is perfect |

## Try the coin in your head

Suppose the inputs are almost equally bright in every direction. Turn the light down slightly. If even one counter still lights, what must happen at full power? All three light, provided the dimming exceeds the combined variation in directional brightness and thresholds. If none lights when dimmed, that also spoils a plan to make exactly one mark every time.

There is another possibility. The field may be bright along some directions and weak along others. Now the random mixer spreads out what each counter receives. A small change of threshold matters less often. A triangle gives the quantitative bound in [78D](dimonce.md).

![Simulated mark rates and the analytic comparison with a photon.](dimonce.png)

## A decision one could actually make

For the coin test schedule 8,192 launches. Keep **all** gates, with the three flags, settings and attenuation. Under the specified optical and detector assumptions, 7,488 or more gates with exactly one report reject this particular wave model at a sampling risk below one in a thousand. The assumed calibration has its own risk. A 95% efficient single-photon reference, before the extra attenuation, would very likely cross that line. No such experiment has been run here.

Why do we trust a calculation based on a continuous choice of mixer? For the ideal optical mesh we can replace each of six dials by 16,384 calibrated positions, independently selected with the prescribed probabilities. As any one dial turns there are only a few places where a counter changes its answer. [Counting these places](sixdials.md) gives a bound on the error, even at a tangency.

## Does this explain a quantum?

The elementary photon calculation still wins on simplicity. One photon has one excitation to distribute. A lossless optical rotation preserves the sum of its three path probabilities. Our geometry instead asks how well a continuous field and explicitly specified counters could copy that observation. It rules out some explanations *if the calibrated data cross the bound*. It does not explain a physical counter, an action spacing or a shortest path through time. No measured discrepancy with quantum mechanics is claimed.

The next question is whether a receiver that fires **probabilistically** can escape. If the result needs identical sharp thresholds, that assumption is doing important physical work.
