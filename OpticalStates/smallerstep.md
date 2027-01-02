# 54N · The field's smallest packet need not be the final deposit

[Proof](smallerstep-proof.md) · [Checks](smallerstep-check.md) · [Literature and protocol](smallerstep-protocol.md)

Suppose the field can be empty or carry energy in whole units. What if the laboratory can store energy in quarters? Can the receiver bank exactly three quarters every time, deliver an unknown qubit, and restore the energy reserve it shares with the sender?

**Yes, in an engineered quantum model.** Each launch uses a fresh supply of three quarters. In a separate experiment a field counter sees no packet one quarter of the time and a whole packet three quarters of the time. Leave the wave intact and the receiver banks three quarters every time. Both laboratories get their original shared state back.

![Four pairs of source levels in a coherent cycle and the difference between the field reading and the final receipt](smallerstep.png)

The reserve can lend or absorb a difference. When the field is empty the receiver borrows three quarters. When a packet arrives it puts one quarter into the reserve. The arrows of a clock provide a useful way to picture this. Count energy in quarters and look only at the remainder after dividing by four. The receiver's original reserve must look the same after its remainder shifts by one position. Four equally weighted positions work. A single fixed position cannot.

The four positions are alternatives in **one** joint wave. The device does not wait for four messages. It needs a carefully prepared entangled state, internal degrees of freedom, 16 one-photon modes in our implementation and a coherent reader. It uses the ordinary quantum probability and evolution rules.

This pinpoints the limitation of [the one-step result](repaid.md). Exact reuse rules out an empty receipt. The stronger claim that the field determines the deposit size fails. Here the chosen local supply and storage spectrum set that amount. A fractional energy receipt in another system does not divide a photon into fractional counts.
