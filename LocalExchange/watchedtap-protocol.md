# 66W · Does a fixed classical wave pass the shutter comparison after the paths rejoin?

31 December 2026 UTC · [Source 661efe02](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/661efe02589d5c086faac497be68677e84a505c7) · [Plan](../RESEARCH_PLAN.md)

## Screen

Keep one unit of incident classical action and a passive interferometer. Route some of one arm into a monitored copy of the shutter loss before the last balanced mixer. Test fixed local binary functions of the **complex** received pulse and prior randomness, including correlated instructions independent of the controls. Compare two final counters with all three readouts. Require repeat appearances of each input to match in amplitude and phase. A rate-only match does not suffice.

* [30N](../Absorption/locality-proof.md) already solves arbitrary divisions among local counters, and [45K](../OpticalStates/quietshare.md) and [45L](../OpticalStates/onecut.md) already handle two counters with losses. Use these results directly. The three-pair obstruction is the known [Liang, Spekkens and Wiseman Theorem 6](https://arxiv.org/abs/1010.1273), [Physics Reports](https://doi.org/10.1016/j.physrep.2011.05.001), under a common binary assignment. The remaining issue is the actual set of simultaneous **fields** reachable with a single arm tap and a fixed final mixer.
* [Jacques et al., Fig. 1](https://arxiv.org/pdf/0801.0979#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.100.220402), vary the final splitter. [Johansen, §III](https://arxiv.org/pdf/quant-ph/9606002#page=2), [Physics Letters A](https://doi.org/10.1016/0375-9601%2896%2900437-9), uses a different correlation test. [Catani et al.](https://doi.org/10.22331/q-2023-09-25-1119) already give a toy field account of interferometry. [Hance, Krnic and Larsson, §II and Eq. (21)](https://arxiv.org/pdf/2601.13109#page=6), preprint, examine a bomb tester and a five-cycle inequality. These are distinct from requiring fixed answers on the repeated scalar pulses here.
* Screening included partially absorbing objects, triggered anticorrelation, later contextuality work, classical thresholds and delayed choice. No priority claim. This is a comparison of a restricted local field model with standard optics. It does not test every possible hidden mechanism.

## Comparison set before computation

One input mode, other inputs empty, initial power in the untouched arm $a=1/4$, the other $1-a$. Use a switchable tap and two adjustable phases after the tap. Keep a balanced final mixer. Match two half-power fields in a no-tap configuration to fields at two settings with the tap on. Optimize the extracted power compatible with matching both complex fields. Hold out $a=1/2$. Count every launch. With the tap ignored compare the complementary thresholds of 30N against single-photon evolution for 1000 random settings with loss. Include a phase-tagged failure of the scalar matching premise and an ordinary coherent input.

For the three primary settings choose them uniformly and score +1 if the designated pair disagrees, zero otherwise. Record all eight patterns including the unused port. Use the [30N noise model](../Absorption/locality-proof.md), number weights .03, .96, .01 for zero, one and two incident quanta, receiver efficiency .85, independent false event probability .0001 per gate. Challenge a local bound of 2/3 at sample mean above .735 with adverse allowance .02. Use 10,000 independent launches, seed 66023. Compare direct one-body matrix propagation with field formulas, all ideal threshold areas with the single-photon table, and independent enumeration of count histories with generating functions to $10^{-10}$. Check blank shutter, dark port, phase shifts, hold-out, and a no-coherence control.

## Search log

~~~text
site:arxiv.org single photon Mach Zehnder monitored loss partially absorbing shutter interference anticorrelation threshold detector classical field coincidence delayed choice violations
site:arxiv.org interaction free measurement interferometer path absorber counterfactual classical wave noncontextuality contextuality three events exclusivity inequalities bomb detector
site:arxiv.org "Mach-Zehnder" contextuality noncontextual model loss partial absorber real single photon classical fields hidden detector interference exclusivity three box
site:arxiv.org "single photon" detector threshold classical correlated thresholds interferometer detection efficiency Mach Zehnder power detector classical delayed choice
site:arxiv.org single photon delayed choice detector local wave model classical anticorrelation three pairs simultaneous firing Specker triangle anti-correlation one pulse shutter loss
site:arxiv.org "single photon" path blocking Mach Zehnder noncontextuality no disturbance shutter loss model operational equivalent three ports inequality 2026
site:arxiv.org semi transparent object interaction-free optical detection with single photons generalized efficiency phases quantum interrogation absorption balanced interferometer
site:arxiv.org "single photon" W state nonlocality triangle exclusivity local contextuality loophole detector efficiency anticorrelations Grangier
site:arxiv.org interferometry Catani toy field theory classical explanation single photon Spekkens Elitzur Vaidman criticism path interferometer contextuality 2025 2026 follow up
site:arxiv.org "triangle" "Mach-Zehnder" single photon Specker Liang Wiseman noncontextuality detectors contextuality three outputs path experiment anticorrelation interference
site:arxiv.org Mach Zehnder optical transmission phase three output singles detector efficiency anticorrelation classical field which-way variable tap shutter loss adjustable visibility halfway measurement
~~~
