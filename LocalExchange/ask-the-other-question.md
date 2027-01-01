# Ask the other question

[One pulse](../ONE_PULSE.md) · [Previous guide](a-clue-in-the-wave.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A device can pass every check we originally gave it and still fail half the time on a different question about the same signal.** That observation replaced a difficult optimization with a much simpler test.

Imagine two meters. Each has some of a spare pulse. A switch, set later, delivers another pulse in unequal shares. One meter gets about 15% and the other 85%. Depending on the switch, either meter could get the small share. A plus answer means the meter with the **small** share must pay out a full pulse. It needs at least 85% in reserve. Only one meter can be ready for that.

If the switch is fair, at most half the launches can give a fully funded plus under this rule. An ordinary qubit prepared opposite our original target gives a plus 85.36% of the time. **Matching that frequency and paying every answer costs at least a quarter of an extra pulse per launch on average.** This holds even if the builder knows the input and can store information about it.

![The qubit response over the preparation circle and the minimum extra supply at one fixed split](otherquestion.png)

## What changed

1. [One budget on every launch](onebudget.md) shows why two check signals would have to be distinguishable in advance for both checks to pass perfectly.
2. [Keeping all the waveform constraints](threeanswers.md) gives the exact best average overlap, about 73.52%, if we only score each check on its intended setting. A mixer achieves that limit. It gives the correct frequencies on the original target too.
3. [Scoring every setting](otherquestion.md) exposes the missing answers. A check designed to give plus with certainty should give plus half the time on the other setting. The budget forces zero there. The opposite pole gives an even clearer comparison.

Only the third question is needed to challenge the fixed supply rule. The first two explain how much the restricted tests can conceal.

## What survives

The geometry gives a short calculation of the required frequencies. A qubit calculator does not specify where a detector gets the energy for a macroscopic signal. A separate power supply easily accommodates the discrepancy. These results are proofs and simulations of a proposed apparatus, with no measured violation of quantum mechanics.

[The earlier chord model](balanceaxis.md) adjusts the incident split with the prepared state. That change avoids the fixed-supply contradiction. It leaves a sharper question. Can one unknown input deliver the right split itself, without telling the equipment its state in advance? We still assume the size of the payment.
