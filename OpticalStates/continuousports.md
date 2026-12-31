# 56K · Can each reader decide alone when exactly one should light?

[Proof](continuousports-proof.md) · [Checks](continuousports-check.md) · [Literature and protocol](continuousports-protocol.md)

Imagine one wave entering a mixer. Three meters see different fractions of its action. Each knows only its own reading and uses the same rule as the others. If each meter lights above half, two never light together. But when all receive close to a third, the room goes dark. Lowering the threshold trades silence for double reports.

Give each division of the wave equal area in a triangle. Count the lights $C$ and charge $(C-1)^2$. The best threshold is **three sevenths** of the total. No other common rule, even a random one, does better under the [locality and independence assumptions](continuousports-proof.md). A fixed known total lets the meters set this threshold locally.

![Triangle of action shares with one, zero and two reports, and the error for each threshold](continuousports.png)

In 49 equal parts of area, four give silence, three give two lights and 42 give one. The mean charge is $1/7$. A single photon measured with quiet 95% efficient counters would give 0.05. This is a comparison of specified source and reader models. Ordinary quantum mechanics already gives the photon prediction.

## Where the picture fails

* One controller reading all three shares can light the largest. It gets zero charge. The project's minimum-adjustment comparison also uses the whole vector and needs a separate rule making a record. This test cannot exclude such coordination.
* A short list of unequal settings can unintentionally tell each reader the entire setting through its own value. The [demonstration](continuousports-check.md) defeats the test with 24 settings.
* To challenge these particular local wave readers alone, there is a simpler experiment. Divide exactly equally and randomize each phase independently. Three identical independent lamps have minimum charge $5/8$. The triangle earns its place when also asking how often an uncharacterized quantized input had [exactly one excitation](threereaders.md).

The triangle uses two real shares and one unknown common response curve. The one-photon calculation at this coarse resolution needs only a known preparation and an efficiency. Neither gives a physical reason for an action unit.
