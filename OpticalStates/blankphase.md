# 56C · A change of routing predicts light on a blank

[Proof](blankphase-proof.md) · [Checks](blankphase-check.md) · [Literature and protocol](blankphase-protocol.md)

Turn the phase of a laser pulse by a quarter-cycle without changing its strength. Suppose the device in front of you sends three quarters to the left at the first setting and three quarters to the right at the second. Account for every output. How can you tell whether the device needed a supply of energy?

**The average signal coming out must be at least 15.47% stronger than what you put in.** In the corresponding quantum optical device there is a second test. Block the laser and leave the pump on. The output must contain at least **0.1547 photons per use on average**. This means an average over many runs, including empty runs.

![Mean light from vacuum is constrained by a change in the two output profiles. Missing a common output can break the inference.](blankphase.png)

## Why the two drawings are connected

Draw the two input wave components as perpendicular arrows. Their oriented area is one. A linear machine governed by ordinary Hamiltonian mechanics must preserve this area across the entire set of output pairs. If the two pulses come out in very different places, their arrows hardly meet. To get the full area back the machine must enlarge them.

With neither enlargement nor an external source of energy, the device has to treat the two components equally. This supplies a familiar physical reason for an invisible common phase when the reader measures the energy of complete rotating pairs. The ordinary derivation says a passive optical network is unitary, so it carries a common phase unchanged.

The volume of noise on a blank brings in a separate assumption. Quantum oscillators already fluctuate in the vacuum. Stretching their coordinates changes the expected photon count. Classical oscillators left exactly still will stay still under the same linear transformation. Our calculation assumes the quantum vacuum and photon scale when making the count prediction.

## Try to fool it

Route 99% of both signals to a third exit. The remaining light can have the same apparent 75/25 swap at the two visible ports. Now the whole device can emit as little as 0.00134 photons per blank. Discarding the third exit has cost us most of the information. Keeping the absolute gains at the two visible exits gives a different question.
