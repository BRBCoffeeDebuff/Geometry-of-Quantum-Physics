# When can one early measurement do the whole job?

[Mathematical proof](onebound-proof.md) · [Tests](onebound-check.md) · [Related work](onebound-protocol.md) · [Practical score](fivescores.md)

Give an apparatus one unknown qubit. It has to decide whether to measure now, saving only a classical message, or preserve quantum information until the experimenter chooses a phase direction. We can now say **exactly** when the first option can reproduce our device. This covers the two perpendicular choices, every combination of three signs or misses, and every equal independent registration efficiency.

At perfect visibility the critical registration probability is **66.554% per reader**. At or below it the early measurement can work. Above it even an unlimited classical record fails. At 80% registration, the critical visibility of the device is about 95.037%.

![Exact boundary and an example of how the earlier measurement pairs responses](onebound.png)

The right picture shows one way to plan both possible answers at 80% efficiency, right on the boundary. Darker cells are more common. A row says what would be seen under the first choice. A column says what would be seen under the second. A reliable answer on one axis is often paired with a less reliable one on the other. Each pair has one unit of squared directional length to spend. The visible pairing meets that budget exactly.

We reached this result by taking seriously the signs left on launches where a detector failed. A whole numerical compatibility calculation collapses to a [single inequality](onebound-proof.md). Outside this device family the shortcut can fail.

The geometry enters through a qubit's allowed measurement directions. The calculation assumes that structure and the rule for probabilities. It does not derive either. A known fixed preparation [can still be imitated](allangles.md), even across three whole circles. Losing visibility in a device can make it easier to imitate. Merely dimming a common preparation before both devices receive it can make their differences harder to see without changing exact compatibility.
