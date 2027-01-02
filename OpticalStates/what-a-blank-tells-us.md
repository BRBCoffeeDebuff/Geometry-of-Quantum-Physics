# What a blank input tells us about phase

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-a-circle-selects.md) · [Evidence and replay](#evidence-and-replay)

**We can now connect the geometry of a phase turn to a measurement made with the source switched off. We still cannot start with a surface and derive a single detector event of fixed action.**

## An experiment in two drawings

Draw the two perpendicular components of a wave as a little arrow. Draw a second copy turned through a quarter-circle. Put each through the same optical network. If the first copy sends most of the light left, could the second send most of it right?

A passive network of ideal oscillators preserves both the lengths and the oriented areas of the arrows. The largest area that two unit arrows can enclose is one. To keep it, the second has to be the same quarter-turn of the first at the output. Every exit measuring the length of its whole arrow gets the same share. The short conventional calculation is $U(iz)=iU(z)$ for a unitary optical network.

A pump can change that answer. Turning 75/25 into 25/75 requires at least 15.47% mean signal gain if we collect everything. Ordinary quantum optics then predicts at least 0.1547 photons per use on a blank. We can [derive both numbers](blankphase.md) from the same pair of drawings once we specify how large vacuum fluctuations are.

Now hide one exit. The same visible swap could involve very little light. We need the **absolute** response at the remaining exits. In [a finite quantum test](seenblank.md), four phase settings give the response. With half the unit squared response collected for each orientation and the same swap, the visible floor is 0.0434 photons per blank. An exact vacuum output forces a quarter-turn between the two responses, even when the device is nonlinear. This second test requires the ability to prepare coherent combinations of the empty state and one photon.

The conditional prediction is experimentally meaningful. It comes from conventional physics. Counting a blank photon already presumes a definition of a photon.

## Can we get to this point starting with less?

| Step | What the mathematics gives | What we still supply |
|---|---|---|
| Light in time | [A harmonic surface](../ActionScale/boundary.md) evaluates a distance between specified wave histories. [Minimizing on control circles](realcircles.md) selects a real linear response under centering and normalization. | Which boundary is physical, which cost nature minimizes, which inputs exist and how the wave is normalized. No shorter spacetime path follows. |
| Probability | [One balanced mixture comparison](oneanglelaw.md) forces a quadratic response for real input dimension at least three. | Reproducible event rates, classical randomization, equivalent mixtures for every perpendicular pair and calibration of the event. |
| Common phase | A minimum dimension plus a partner for every input yields [two components per port](leastpairs.md) and [one common turn](onepartner.md). | Full access to real inputs, attainable exclusive ports, completeness and a restriction on what any reader can distinguish. The surface does not minimize dimension. |
| Evolution | [Two suitably close snapshots](twotimes.md) can pin the same phase convention throughout free motion. | A fixed length-preserving evolution law and a clock. A frequency does not set an energy unit on its own. |
| Blank | [Four finite probes](seenblank-proof.md) bound the visible mean light on an empty input. | A quantum channel, a phase reference, prepared vacuum and one-photon states and normalized quantum quadratures. |
| One record | The same boundary cost can still [permit different readings](what-one-lamp-means.md). | A physical scale of action, preparation of an elementary excitation and an account of which specific irreversible record occurs. |

The first four rows can help reconstruct part of the usual optical theory. The fifth uses additional quantum structure. Treating that structure as a conclusion would make the reasoning circular. A mathematical surface filling can be useful in a holographic description. The [boundary program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) still needs a physical account of what is stored there and how separate readers obtain their records.

## Where the simpler picture fails

* Even eight insensitive readings can miss a ninth that goes from dark to full power. [Choice of measurements](flatports.md) matters.
* [An invisible circle](invisibleturn.md) on a region of inputs is strong evidence under the quadratic assumptions. Several indistinguishable partners on almost every input can still [miss a decisive exception](onepartner.md).
* A regular sampling clock can miss a reversal. [Random times](turntimes.md) help test the net motion, with weaker conclusions about the instantaneous speed.
* A slow real reader can hide phase for two tones. For an octave it loses [at least 42.3% of the beat amplitude](beattime.md). A short positive averaging window cannot do the job exactly across a continuous band. A reader measuring both quadratures avoids that particular cost.

## Decision

**Proof.** Conditional statements and counterexamples. **Simplicity.** Preserving an area is a short explanation of why passive beams respond equally to a common turn. The full reconstruction currently needs more separate premises than the standard optical calculation. **Difference from quantum mechanics.** None demonstrated. No laboratory data were added.

**Next question.** Test whether a dark blank and the largest permitted four-probe response rule out a hidden record of which input arrived. Begin by comparing the equality case with channel certification and information-disturbance results. Seek a finite-precision counterexample with a small bright tail before using an ideal equality to design an experiment.

## Evidence and replay

Each reader note links its literature screen, proof, simulation, data and plot. [Run the ten-study replay](README.md#replay) from the repository root.

~~~sh
python3 -B OpticalStates/verify_phasecost.py
~~~

On 31 December 2026 UTC all ten tables and ten figures from 55U through 56D reproduced byte for byte. The starting local Git revision was e8550d5, the last result 1a61065. See the [research plan](../RESEARCH_PLAN.md) for the full sequence and earlier negative results.
