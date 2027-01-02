# What changes when we keep the time of arrival?

[Plan and evidence](../RESEARCH_PLAN.md) · [Earlier minimum](from-a-push-to-a-count.md) · [One signal](one-signal.md) · [Replay 48S–48Z](README.md#replay)

Imagine a transparent sheet across both outgoing beams of an interferometer. It can report how many photons crossed, which beam each used and when they arrived. What could a simpler drawing on this sheet explain about the light?

**If we forget arrival times, a list of angles can reproduce every beam total in this experiment. If we keep the times, even two photons can defeat the same kind of drawing.** The missing assumption turns out to be how the photons make their choices together.

## Start with one pulse

Divide a wave in two, delay one copy by a tick and recombine them. At one exit we see sums of neighboring wave amplitudes. At the other we see differences. The [smoothest pulse](from-a-push-to-a-count.md) minimizes the sum of squared changes, including the steps from and to zero. Alternating the signs of its successive amplitudes switches which exit gets most of the light. With $M$ possible input times, the smallest fraction that reaches one exit is

$$\ell=\sin^2\!\frac{\pi}{2(M+1)}.$$

This is a distance calculation on the wave's history. It applies to a classical pulse just as well as to a single photon. A photon needs a separate probability rule.

## Cover one exit

Suppose we want to infer how often there was exactly one photon at the source.

* If we can still manipulate the light, we can [sort its wave shapes](darkmode.md) and attenuate each to the same transmission $\ell$. Ordinary counting now sees uniform loss. No measurement confined to that exit and fixed optical setting can improve the worst-case risk for the full class of sources in the theorem. The faintest wave can carry the entire signal.
* For two specified sources the [best single shape](shortmix.md) is exactly the outgoing image of the smoothest input. Then [two other sources](missingterm.md) defeat both this projection and a perfect arrival clock. One never sends a single photon. The other does so in nearly six launches per hundred. A different combination cancels the outer input times and recovers the missing information under a three-time, four-photon limit.
* If we can vary a [path marker](visibility.md), even keeping just odd and even times helps. At a cap of eight photons, three distinct positive marker overlaps can suffice where totals require five. [The error amplification](viscost.md) also improves. With no cap a [bounded score](nocap.md) can estimate the single probability within .0201 in expectation under the specified calibration. Treating overflow as twelve counts destroys the guarantee.

Holography asks what information on the surface suffices to reconstruct the interior. Here the answer depends on which measurement was made before the record became a list of numbers. These examples separate the outgoing wave, the arrival table and the incident number law.

## Uncover the other exit

Now keep the two beam totals. Every frequency component of the wave experiences the delay as a rotation. Draw a list of frequencies from their joint distribution, which can contain arbitrary correlations. For each frequency angle $\theta$ toss a coin whose chance of the upper beam is

$$\tfrac12[1+\rho\cos(\phi+d\theta)].$$

The phase dial is $\phi$, delay is $d$ ticks and path markers have overlap $\rho$ in amplitude. Every total agrees with conventional quantum optics for one occupied input. The [proof](phasecards-proof.md) uses the same frequency list distribution for every dial and delay. The apparent simplicity hides a cost. Obtaining this distribution already uses the quantum preparation and the rule for probabilities.

Keep times as well. Allow the drawing to give each mark a scheduled arrival and any arrow of length at most one. It can correlate these instructions in arbitrary ways. Each exit choice still has to be made independently given the instructions, using the projection on the dial. Now prepare a pair that is coherently **both early or both late**. The alternatives can meet in the middle. The probability of leaving together oscillates twice as fast as the dial.

![The diagonal arrow construction and the extra cost of respecting mixtures](twoangles.png)

At marker overlap .90 the difference between leaving together and apart at the middle has oscillation amplitude .81. The two independent projections can reach only .50. The [four-phase test](phasecards-check.md) counts all launches and tests this gap, including detector loss. The [four-arrow construction](twoangles.md) explains every pair through overlap $1/\sqrt2$. An ordinary joint random decision can also explain the hard example above that limit.

## Audit the explanation

| What we want to explain | Short conventional calculation | Geometry and its cost |
|---|---|---|
| Fraction in one exit | Add delayed fields and square | Same $M$ complex amplitudes, zero edges and calibrated optics. A minimum gives the optimum pulse. |
| Both totals | Count in a joint frequency basis | One angle per photon plus a joint law, the number distribution and one independent response rule. One formula works for all delays. |
| Two timed records | Two path alternatives at each arrival and the Born rule | Two times and two planar arrows per draw, up to four choices for each of at most four real components at a time pair. Requires the state and gives a restricted range of overlap. |
| A universal action unit | Quantized field modes and detector coupling supply the reference scale | No scale follows from the homogeneous wave minimum or from the arrow construction. |

The useful simplification is knowing exactly which records require the extra correlations. There is no observed departure from quantum mechanics. No physical extra direction follows from representing a wave history on a sheet. The next issue is whether the arrow rule can handle different ways of preparing the very same mixed state without quietly changing the instructions.
