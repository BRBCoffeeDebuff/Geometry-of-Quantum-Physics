# 41Y · How much is one known total worth?

Suppose one pulse shape explains every scan we have. Could a source that secretly alternates among many shapes explain them too?

**There is a way to check.** Set the chamber's decay first to one rate, then to twice that rate. At each, sweep the pitch and measure how much of the pulse remains at the same instant. If the total input is known and a single shape fits the two exact curves, no different mixture can fit. Change the second setting from twice to four times the first and this conclusion can fail.

## Why the total matters

A scan contains information about how two chambers would ring together. The average of their decay rates selects the row that carries that information. Put those comparisons in a table. For a source using just one shape the table has only one independent column. More independent shapes can add columns.

For a source of rank at most $r$, an ideal scan at **$2r$ consecutive multiples** of one positive decay rate can exclude every different source, even one of unlimited rank, if both totals are the same. Without that calibration an extra row is necessary and sufficient. A dimmer pure pulse and a brighter mixture can otherwise give the same entire record. The proof uses positive frequencies, passive linear comparison and the positivity of the state.

![The extra independent direction quickly becomes small. In a separate measurement a small receiver phase error can make a dark port light up.](rankrow.png)

## What a real test could do

The exact argument needs infinitely precise curves. A smaller experiment can compare two specified preparations. Split the incoming wave and send each half through a different chamber. Recombine the stored waves to cancel one known shape. A mixture containing a second shape then gives about 3.2 registrations per thousand launches in an output that should have remained dark. This test requires calibrated interference.

Knowing the total supplies information. The result does not explain why that total should be one quantum, or why a particular detector records the signal.

[Proof](rankrow-proof.md) · [Instrument and failures](rankrow-check.md) · [Prior work](rankrow-protocol.md) · [Boundary follow-up](rankrow-boundary.md) · [Index](README.md)
