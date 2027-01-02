# Can a second receiver read the hidden difference?

[Plan](../RESEARCH_PLAN.md) · [Five preparations of the same mixture](sixways.md) · [Screen](thirdreader-protocol.md) · [Derivation](thirdreader-proof.md) · [Checks](thirdreader-check.md)

**No.** Give a light source six possible phases around a circle. Pick randomly among three at equal intervals. Then try the three halfway between them. Provided the source sends a single two-mode quantum state and leaves no other clues, the two mixtures are physically identical at the input. Every fixed device must give the same record for them. This includes a device that distributes the phase information to several receivers.

But there is a surprise if we try to explain the results with hidden arrows.

## Two receivers

Use a known approximate quantum copying device with two outputs. Each receiver turns a dial and records a plus or minus. Let each receiver carry a hidden arrow. A dial along an arrow gives a preference for plus, a dial across it gives a fair coin. Once the arrows are chosen the receivers decide independently.

The way the two results agree **forces the arrows to be identical**. Each must turn 45 degrees either way from the phase the source chose, with equal probabilities. In the picture, a source pointing to the right gives either of the two blue arrows. Do this for all six phases. The blue and orange sets never overlap. The instructions contain a perfectly legible distinction that the instrument cannot read.

![Two diagonal choices per source phase, the failure of a third read and a conservative robustness bound](thirdreader.png)

## Why a third read matters

Pretend we can give that same hidden arrow to a third receiver and use all three dials pointing right. Multiply the three signs. For the blue mixture the predicted average is about −.177, for orange it is +.177. **We have just invented a way to read a difference that was absent from the physical input.** Such a third copy of the instructions cannot be freely available.

A source that remembers the setting and prepares three separate systems can reveal the recipe. It gives +.25 and −.25. Its input to the receivers is different. The genuine one-input, three-output device in the middle panel's first comparison gives zero in both cases. Even two of its outputs have correlations too large for the independent arrow picture.

## What did the drawing buy?

For the first two receivers one random bit and a 45-degree turn suffice to explain every pair of equatorial readings for a given phase. This is a genuine simplification for those readings. A measurement of the population imbalance already falls outside that account. The ordinary quantum calculation uses one input state, a specified map and the probability rule. It keeps working as the question changes.

The relevant boundary is the output of a device. A hidden representation of that boundary can contain more information than the physical record. Any geometric proposal has to specify which information can be copied, the cost of doing so and how an additional receiver changes the state. A passive splitter alone cannot turn one photon into three.
