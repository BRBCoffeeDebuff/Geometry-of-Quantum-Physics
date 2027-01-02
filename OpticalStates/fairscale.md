# 59B · When should an extra hint be free?

[Proof](fairscale-proof.md) · [Checks](fairscale-check.md) · [Literature and protocol](fairscale-protocol.md)

A path meter can reveal an answer directly or give a hint first. Suppose the total price, measured by adding the squared lengths of changes in its display, should agree on average. Can we infer how the display is calibrated?

**Yes, if the rule holds for all inputs.** Place a mark on the display for each certain answer. A probability mixture must appear at the weighted average of the marks. A pointer halfway between two marks must be halfway along the line joining them. A curved path along the face of a dial generally fails the test.

A balanced binary example makes the difference visible. Give a hint leading to a 75% or 25% share with equal chances. Finish with a complete reveal. A ruler marked in equal probabilities costs $1/16+3/16=1/4$ on average, exactly the direct price. On the angular ruler of [59A](jumpcost.md) the two steps cost $1/36+7/36=2/9$. The hint saved some writing.

![A curved display hides its defect at balance and on every two-path face](fairscale.png)

The plotted display has an extra coordinate. It passes every one-hint test at equal input and agrees with ordinary shares on every two-path face when three or more paths are available. With all three paths lit unequally, an extra hint changes the price by up to about 0.047 in the scan.

This suggests a practical check for a proposed geometry. Vary the input as well as the meter. It also identifies the price of choosing this ruler. We had to demand equality across reporting schemes. Even a blank display passes, so calibrating distinct marks remains essential.
