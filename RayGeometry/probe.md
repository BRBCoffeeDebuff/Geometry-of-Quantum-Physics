# 34K · Can a small probe expose a hidden energy channel?

[Record](README.md) · [Comparison fixed first](probe-protocol.md) · [Proof](probe-proof.md)

A steady force and a small quantum probe ask different questions. The force sees the mean response of the source. The probe can keep track of different states left behind when energy is removed. Those differences mattered in the [pulse calculation](budget.md).

Take a probe with one idle level and one higher level. Couple it so that raising the probe takes a step down in the source, and the reverse step puts the energy back into the source. The two bare energy steps can differ. When the interaction is on, it contributes to the energy too.

The idle probe beside the empty source has zero energy by design. **Does the combined device have a state below zero?** For the ordinary oscillator at the stated settings, no. For [the source with a downward step](ladder.md), yes. The two have identical energy curves under every classical force.

![A tunable probe finds the extra link through a level crossing. Disconnecting the probe requires work, so the negative coupled energy is not a free energy source.](probe.png)

## A specific comparison

Take a free source step as one energy unit. Set the probe step to eight. Set the link coefficient to 0.95 times the geometric mean of the two steps. Compare the idle vacuum with the lowest combination of states having two excitations in total. This means either two in the source or one each in the source and the probe.

| Source | Lowest energy in this group | Work to turn off the exchange suddenly | Mean free energy immediately after |
|---|---:|---:|---:|
| Ordinary | +0.334 | +2.795 | 3.129 |
| Repeated levels | −0.913 | +4.503 | 3.590 |

The probe can reveal the difference even though the two sources respond identically to **every** classical force. The second result does not provide free work. The empty device stays in its state under this exchange alone. To reach the lower state one needs another preparation or a coupling that changes total excitation. Removing the interaction also costs work.

## How to check it

Use an engineered multilevel simulator with a verified exchange interaction. Calibrate both bare spectra and the coupling matrix independently of the signed energy comparison. Identify the two-excitation subspace. Resolve its lowest energy relative to the idle vacuum, for instance by a calibrated phase measurement of a superposition of the two sectors. Use multiple interrogation times to remove phase wrapping and establish the sign with a known offset. Count failed state preparations and unresolved lines in the uncertainty budget. A resonance frequency without a sign is insufficient.

Fix the comparison at step eight. Under the [specified noise model](probe-test.csv), 24 independent estimates of the signed difference suffice for each alternative, with total absolute bias at most 0.02, sub-Gaussian scale 0.5 and one-sided risk under .01. Reject the ordinary implementation for a negative mean. Reject this repeated-level implementation for a positive one. This sign test alone cannot verify the full response curves. In particular, a term that creates two excitations together can also lower the ground energy. Check leakage between sectors with the exchange on before attributing a negative level to the source.

## Decision

We can rephrase the [channel budget](budget.md) as a stability test using a family of quantum probes. A **single violation** can refute it. Certifying it in general would require simultaneous access to all relevant channels and control over unbounded energy scales. Even testing every single direction separately can miss a joint failure. The [counterexample](probe-proof.md) uses only four source states.

This gives a useful experiment but no reduction in fundamental assumptions. Ordinary passivity concerns extracting work through cycles with a fixed reference Hamiltonian. Here the Hamiltonian itself changes. Stability against every specified exchange interaction is a stronger physical premise. For a known oscillator the usual two by two matrix calculation is shortest.
