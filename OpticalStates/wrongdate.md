# 59X · An honest time stamp can be checked even if it fades

[Proof](wrongdate-proof.md) · [Checks](wrongdate-check.md) · [Literature and protocol](wrongdate-protocol.md)

Ask a meter for a date the instant it first responds. Check the answer against the laboratory clock. Nobody needs to trust what the display does a moment later. The same apparatus must face every check. It can say nothing, give the wrong date or give the right one.

Two counts already constrain the energy needed to run the meter. Count correct answers before the last tick and wrong answers anywhere, both as fractions of **all** launches. In a 32-tick example they are 0.58942 and 0.03161. Even with mistakes these require a mean generator times one tick of at least 0.26658 in angular units.

![Adding a date supplied by an external clock can falsely imply an excessive lower bound.](wrongdate.png)

The example in orange has a display stuck on “one.” An experimenter could replace that reading with the tick from the laboratory clock. This would suggest a lower bound of 0.62044 for a device actually using 0.17632. The extra information came from the experimenter.

The check allows an inspection to disturb the meter. The precise assumption is that a silent inspection projects onto the same blank space each time. Supplying the meter with a different operation on each visit can hand it a free clock.
