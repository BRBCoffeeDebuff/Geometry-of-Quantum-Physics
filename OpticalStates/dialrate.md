# How far can one turn move the odds?

[49I · Research plan](../RESEARCH_PLAN.md) · [Proof](dialrate-proof.md) · [Experiment](dialrate-check.md)

Suppose every receiver gets its own instructions and turns a dial. A calibrated two-path quantum measurement has a familiar limit. A quarter turn can take a certain plus to a fifty-fifty chance. Turning a certain plus into a certain minus takes twice that angle. We asked whether **that limit alone** could hold for three local readers even if their hidden response curves were completely unlike sinusoids.

Here is how to remove a complication. Sometimes turn the dial an extra half circle and exchange the names of plus and minus. Do that independently at each site. A reader that always reports plus will now average to zero. An ordinary quantum analyzer gives exactly its old results after correcting the names.

Draw a point for one instruction, using its corrected average signs at two perpendicular dials as coordinates. The angular limit puts the point inside a unit circle. That observation recovers the earlier three-reader test without assuming any hidden arrow. For the [particular output state](phaseprice.md), the quantum score is too high. **Any exact simulation by independent readers given shared instructions must sometimes respond more sharply.** In the ideal comparison this must happen on at least 10.4% of reader assignments.

![Allowed corrected pairs for increasing sensitivity and a comparison of the score bound with the quantum prediction](dialrate.png)

The orange dot is a switch that reports plus with certainty on both perpendicular axes and minus on their opposites. It violates the assumed speed. [Our previous construction](neardark.md) uses local switches to reproduce the optical statistics with very little noise.

The ordinary calculation rotates a two-component analyzer and uses joint probabilities of the three carriers. Trying to assign its angular rule separately to three independent hidden readers is the step that fails. A smooth average alone tells us little about how sharply each member of the ensemble responds.
