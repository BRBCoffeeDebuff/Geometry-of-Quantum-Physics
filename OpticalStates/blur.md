# 37D · When a blurred measurement is easier to predict

[Optical guide](chain.md) · [Proof](blur-proof.md) · [Readout and error budget](blur-check.md) · [Prior results](blur-protocol.md)

Suppose you know the response of an optical box to ordinary waves. A new pulse arrives. You know its scan, the probability of silence at each setting of a reference wave. How much can you predict about its passage through the box if the calibration has small errors?

The [earlier exact answer](calibrate.md) uses a random wave. Add it to the input, run the device, then subtract what the controller says that random wave should contribute. Recovering a sharp probability from noisy data can be difficult. Try instead deliberately moving the final reference a little more and averaging.

## The same random number matters twice

For sufficient extra spread there is an ordinary-wave recipe. Draw an ordinary wave label according to the new pulse's scan. Add a fresh Gaussian random offset. Use **that same offset** to choose the setting of the final detector, with the scale specified in the [calculation](blur-proof.md). Measure whether it stays quiet. The average reproduces the blurred probability for the unfamiliar input.

This comparison needs the rule that preparations with identical scans are interchangeable, including random mixtures. It does not require a Gaussian model for the box. Every step uses positive probabilities, so a uniform error of one percentage point in the ordinary-wave response contributes at most one percentage point to this average. Errors in the input scan and the controls cost extra.

![Sharp and blurred probabilities for a sample input. Shuffling the paired settings changes silence from 23.76% to 12.11%. The sharp guarantee improves slowly as calibration error falls.](blur.png)

In a worked example, each setting separately looks just right even after we shuffle their pairing. Yet the predicted silence rate falls from **23.76% to 12.11%**. The original sharper test gives **29.49%**. These different numbers answer different experimental questions. The blurred test sacrifices resolution.

## The limit

The smallest spread for this universal averaging recipe follows by comparing two Gaussian covariance matrices. A different method using more information about the device might do better. For a single output we can also bound the sharp probability by using the regularity of optical scans. The [bound](blur-check.md) is often too loose to guide an experiment.

The practical gain is a way to compare a difficult input with ordinary waves using real, paired settings. Direct quantum optics predicts the same numbers for the modeled drive. No experiment has been performed.
