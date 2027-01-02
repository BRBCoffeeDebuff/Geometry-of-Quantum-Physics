# Testing the square root

[One pulse](../ONE_PULSE.md) · [Previous guide](what-does-the-gate-switch.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine sending a low tone down a cable, converting it to a high tone at the far end and listening to what comes back. Now swap the tones. The two recordings have crossed the same cable at the same two frequencies. Their ratio can expose how the converter works.

The project has two reasons to try this. A [minimum over an auxiliary surface](../ActionScale/boundary-proof.md) gives a measure of wave action. A [calculation using just the past](../ActionScale/credit-proof.md) gives the same total by integrating a transformed wave squared. The transformation divides by the square root of frequency and turns phase by 45 degrees for positive frequencies. Does a real switch act on that transformed wave or on the ordinary field?

## What would convince us?

Start with the least expensive comparison. If the converter acts on the transformed wave, going up by a factor of three and then testing the opposite direction should give a ratio of **three** in returning field amplitude at equal incident amplitude. A switch on the original wave gives **one**. The factor of three comes from using the square root twice, once for each direction. This prediction assumes matched reciprocal cables and a switch acting by multiplication in one coordinate.

One ratio can only check two tones. How much more information does a sweep buy?

| Test | What survives an attempt to fool it |
|---|---|
| [Move a group of three tones](threecalibrations.md) | A ninefold frequency band works for exact, continuously varied ratios of 1, 2 and 3. A 22% excursion can pass arbitrarily precise versions with nonzero tolerance. |
| [Change the spacing](bendtest.md) | Moving one end at a time exposes that error. One extra harmonic ties the two signs of frequency together. The band can shrink to threefold. |
| [Use finitely many tones](shortlong.md) | Short and long intervals catch different errors. A 65-tone design has at most 191 scalar checks. Its uncertainty calculation concerns the measured tones only. |

![Short and long intervals see different errors](shortlong.png)

**A test anyone can check.** If the magnitude has an extra multiplier $\exp(0.2\sin(2\pi\,53\log_2 x))$, doubling $x$ adds exactly 53 cycles and misses the ripple. Instead compare 1 with the fourth root of 2, about 1.1892. That adds 13 and a quarter cycles. The multiplier reaches its maximum. The predicted reversal ratio is now about 1.774 instead of 1.189.

## What this leaves out

Even perfect agreement permits a change of scale or time origin. On a finite set of tones a sign flip shared by a cable and a wave coordinate is also invisible. Gates acting on the raw field with different outward and return paths can match the complete observations. These limitations apply before discussing a detector.

The simpler conventional account uses the same transfer equation for classical waves. The geometry explains why one particular transformation is interesting. Measuring that response would give evidence about a device. It would leave open why a detector takes one fixed amount, which detector gets it and whether the auxiliary surface describes any physical space.

**Decision.** Keep the short and long checks as the practical comparison. Retain the ninefold result as a warning about exact identification. Return to the [original sweep](../PhaseRouting/FollowUp/README.md) and look for predictions using only individual deposits.
