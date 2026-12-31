# 54E · When a switch must remember a whole bit

[Proof](turnprogram-proof.md) · [Checks](turnprogram-check.md) · [Literature and protocol](turnprogram-protocol.md)

Ask a switch to pass along an unknown two-path wave. Later a reader may ask to reverse one component, but only if an earlier turn occurred. Give the reader a choice of two directions a quarter turn apart, both with and without that conditional reversal. It receives no separate message about the turn.

In the ideal quantum model, accurate answers to just these questions force **both** the original qubit and a perfectly readable yes-or-no record of the turn to reach the reader. They may arrive encoded together. Nobody needs to have installed a separate register marked “history.”

In the noise-free case, [two carefully chosen questions](turnprogram-proof.md#smallest-exact-comparison-among-these-readers) already suffice. The four-question version gives an error bound.

What makes this work? Look at the relation between the two reader directions. One pair of questions fixes their orientation. For the other pair, a reflection changes the orientation if the earlier turn occurred. A comparison of the two orientations locates the record mathematically. Each trial still asks only one question.

![Certified and simulated information about the earlier turn. Sending an input label lets two histories share half their symbols.](turnprogram.png)

Now let the switch learn how the incoming wave was prepared. For two of the four test directions it can tell that a reflection would make no difference. It need only remember the turn on the other two. A six-symbol message gives precisely the same 32 readings with only 75% success for guessing the earlier turn.

This is the price of the stronger conclusion compared with [the two-sign test](paritymark.md). It relies on a trusted input with no revealing label. It concerns an engineered conditional reversal. Ordinary delay alone does not require a record of every turn.
