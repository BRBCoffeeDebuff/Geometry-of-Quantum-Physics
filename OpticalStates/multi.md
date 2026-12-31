# 36Z · Two ways to undo a stretch

[Guide](route.md) · [Proof](multi-proof.md) · [Experiment and negative controls](multi-check.md) · [Search](multi-protocol.md)

Suppose a machine acts on two tones at once. It stretches one component of the first tone by two and one component of the second by 1.4. It shrinks their partners by the reciprocal factors. Can we use the first stretch without having to buy a machine that leaves the second tone alone?

**Run the machine twice.** On the second tone, a quarter turn between passes swaps the stretched and compressed directions. Undo that turn at the end and the second tone returns unchanged. On the first tone, use no turn and the two gains multiply to four. An intermediate turn can reduce that gain. With the right controls we can make a gain of 1.5 using either tone.

That familiar optical calculation explains the amplitudes. It leaves a question about everything a detector can report.

## An experiment that starts in the dark

Prepare both inputs empty. Apply the quarter turn to both tones between passes. Suppose both detectors always stay quiet. Assume that the machine carries added reference waves through its action on the **whole pattern of quiet probabilities** and treats identical measured preparations interchangeably. These strong conditions, together with the [blank, mixing and readout rules](multi-proof.md), force a common effective transmission for the two tones. One additional rate fixes its value.

Here is the core reason. Make a stretch using one tone. Undo it using the other. If this closed sequence secretly adds fluctuations, running it backward must subtract them. Repeating one of the directions would eventually require negative variance. A loop that restores all amplitudes must also restore the whole measured distribution.

![Different transmissions in the same circuit predict silence above one. In a separate calculation rare large errors drive the mean squared displacement upward while the number of nonquiet returns goes down.](multi.png)

A worked example gives the two tones apparent transmissions of 25% and 75%. Five repetitions predict **113% silence**. The two assignments cannot coexist in that apparatus. Two separate machines that cannot exchange or compare signals need not agree.

## The catch

The exact return is an idealization. A machine that occasionally adds a large random displacement gets all the means right and can return quietly 99.98% of the time. Its rare mistakes can carry enormous energy. [A small proposed experiment](multi-check.md) distinguishes a particular, much larger noise source from a calibrated clean baseline. It cannot establish exact return.

Standard quantum optics already gives a short calculation of these circuits. What we have reduced is the demand for a special single-tone device in the [conditional optical argument](latent.md). We still need controlled access to all the relevant modes, repeatable operations and actual detector outcomes. The [smooth clock construction](isolate.md) proves an amplitude result on wave histories. This measured return rule remains separate.
