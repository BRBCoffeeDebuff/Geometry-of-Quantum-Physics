# Count rare patterns, including incomplete records

[Assumptions and proof](triadtrial-proof.md) · [Replay](triadtrial-check.md) · [Literature and frozen plan](triadtrial-protocol.md)

A trusted source prepares a two-level system with an unknown phase. Three readers each get one question after the storage boundary. A controller secretly chooses one of [48 tests](triadtrial-draw.csv) per launch. Each specifies a preparation, the three questions and one sign pattern to count. Count a missing or incomplete record too. Do this 250,000 times.

**At 22 counted launches or fewer**, reject a model in which the separated readers can rely on classical storage alone at least one time in sixteen at every trial history, subject to the calibration and isolation conditions. A central decoder can do that well for the ideal channel.

![Two count distributions and the decrease in power as records go missing](triadtrial.png)

The ideal theory expects about 10 counts. The tested boundary expects at least 32 in total. This leaves little room for losses. Even 30 extra missing records per million launches bring the calculated power below 90% under the independent loss model. The example calibration costs a further 2.45 million preparations. This favors a controlled three-register experiment with reliable binary readout. A conventional lossy photon counter would struggle.

This is a design calculation. No device was measured. A low score would constrain how an unknown state was stored, assuming a trusted qubit and genuinely separated questions. It would agree with ordinary quantum mechanics.
