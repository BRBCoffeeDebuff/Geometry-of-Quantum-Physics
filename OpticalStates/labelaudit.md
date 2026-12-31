# 59K · Ask the meter for one answer

[Proof](labelaudit-proof.md) · [Checks](labelaudit-check.md) · [Literature and protocol](labelaudit-protocol.md)

A table giving the true path probabilities for every possible report could be much harder to obtain than the measurement itself. Try a simpler audit. Before the independent checker touches the wave, require a recorded declaration. The meter either names a path or says that the original wave is intact.

* If it names a path, check whether the signal is in that path.
* If it says intact, undo the original splitter. Check whether the signal returns to the starting mode.

Keep every launch, including every miss. The meter never has to supply a numerical probability. It needs to leave the signal available for a check.

**With three equal paths, a meter that names a path half the time and gets 99% of those answers right forces at least 0.32341 in mean squared movement of the estimates.** If the intact declarations also pass 99% of the time, the movement is at most 0.34334. Those numbers bracket the price $1/3$ of an ideal occasional reveal.

![A three-path label test and the permitted range of a separate interference measurement](labelaudit.png)

An optional check recombines all paths regardless of the declaration. This limits which combinations of readings are possible. Within the allowed range it cannot improve the guaranteed minimum from the simple label test. The [proof](labelaudit-proof.md) builds meters reaching the same minimum throughout that range.

The result uses trusted optical checks, with the declaration sealed before the test and the tested wave protected from further preparation. A device able to replace the wave after naming a path could easily pass. And even a perfect check of the outgoing wave does not tell us how a detector makes a permanent mark.
