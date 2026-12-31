# 59T · A mark can keep its timing when the payment changes

[Proof](markcell-proof.md) · [Checks](markcell-check.md) · [Literature and protocol](markcell-protocol.md)

Imagine a tape of identical empty cells. A meter meets each cell once. On a report it writes the arm into that cell and gives it a fixed energy. Later cells stay blank. We can count the position on the tape without measuring any optical phase.

**Changing the energy of every mark from one unit to six changes none of the arm or time probabilities.** The meter pays by ending at a different remaining energy. In an ideal memory with distinct states of equal energy even a zero-energy mark is possible. We still have to provide the clean tape and arrange its motion.

![The same timing law can accompany three different payments.](markcell.png)

There is a useful restriction. If every continuing meter state has its own distinct energy, with only one way to remain silent, later cells cannot fire more often than earlier ones on the same arm. With two internal states sharing an energy, the meter can rotate between them and beat against the rate of writing. The [two-level timing signal](selftimer.md) returns.

Conserving energy in every meeting has therefore answered only part of the question. The construction leaves the spacing of meetings to a separate clock. The energy we transfer to a cell and the energy required to run that clock are separate measurements.
