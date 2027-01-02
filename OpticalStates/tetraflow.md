# 54Q · Where a tetrahedron saves an optical mode

[Proof](tetraflow-proof.md) · [Checks](tetraflow-check.md) · [Literature and protocol](tetraflow-protocol.md)

The source gets two fresh energy ticks. A travelling photon costs three. The receiver must bank two ticks, recover an unknown qubit and restore a reserve shared between the laboratories. We can now do this with **two optical modes and ten paired reserve labels**. For light restricted to vacuum or one photon, two modes are necessary.

The trick is to look at the seven energy levels twice, once before sending and once afterwards. Draw a line for each possible change. Wherever only one line reaches a level, that line has to account for everything we already know at that level. Erase it and continue. In this diagram that determines what every line can reveal about the message. A line can reveal nothing by itself.

![Each energy arrow must preserve a balanced reference. An extra optical mode responds to a separate phase test.](tetraflow.png)

This rules out the nine-label guess that balanced the energy counts. To make ten work, we need two pairs of indices to have exactly the same correlations. A known four-qubit state associated with a regular tetrahedron does that. Here its four indices describe a reference, two internal labels and an optical mode. They do not represent four photons in flight.

The two-mode version passed nine successive uses in a calculation that kept the earlier qubits and an entangled reference. The exact proof allows arbitrarily many ideal uses with fresh supplies. **No energy scale follows from the tetrahedron.** It economizes the way the device stores correlations.
