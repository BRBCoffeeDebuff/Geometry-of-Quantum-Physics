# 31R · Eight dark colors can hide an almost immediate flash

[Research record](README.md) · [Proof and controls](colors-proof.md) · [Literature](colors-protocol.md)

Test an optical device with eight perfectly steady colors. At each one **nothing gets through**. What fraction of a brief flash could come straight through the same device?

In our calculated example, **98.01%**. With a different coupling the fraction can approach 100%. The eight measurements were exact. The problem is what they leave unmeasured.

![Two resonators vanish at the same isolated colors. A separate measurement of two whole bands imposes a sharp 27% limit.](colors.png)

## Why a dark device can pass a flash

A small amount of each wave enters a loop. Light that was already circulating comes back eight clock ticks later and can cancel what is trying to come out now. At the right color, after enough cycles, the two contributions cancel exactly. When the flash first arrives there is no circulating light yet. Nothing can cancel the first transmitted part.

The narrowing of the dips has a cost. The longer the loop remembers the drive, the longer an experiment must wait for steady state. In our slowest example even a resonant pulse lasting 256 round trips still sends about 19% through when all late light is counted. The rest leaves by a separate loss channel.

Knowing phase at each sampled color does not fix this. With enough allowed memory, different passive optical networks can match a finite list of **complete complex measurements** and still let entirely different amounts out during the first several ticks. Measuring the actual short pulse would distinguish them.

## A more informative experiment

Cover the whole frequency range of the slot model in two equal bands. In a separate example the first band transmits 81% on average, the second 9%. Their ordinary average, 45%, is the total energy that gets through from a one-slot flash. How much of it can get through **immediately**?

Causality imposes a stronger limit. Take the square root of the product of the two fractions. The result is **27% of the input**. At least 18% must emerge later. This is a consequence of the geometry of causal wave amplitudes. The bound is tight. Our finite filters approached 26.96% while preserving both measured averages.

These calculations are applications of established interpolation and minimum-phase theory. They improve how we ask what is knowable at a boundary. They do not settle which route light takes or explain a single quantum event. A practical obstacle remains. A perfectly sharp spectral band requires a long probe. The next question is what a few directly timed flashes can certify instead.
