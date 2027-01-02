# 56W · How expensive is it to write a count?

[Proof](manymarks-proof.md) · [Checks](manymarks-check.md) · [Literature and protocol](manymarks-protocol.md)

Imagine a recording made on a noisy surface. The source can write any pattern it likes, including a different random pattern on each launch. The detector may read every detail. The one restriction that matters here is that the source adds its pattern **independently** of the existing Gaussian fluctuations.

A bright pulse can give overwhelming evidence against a blank. A blank counter with mean 0.04 will very rarely report, say, twenty marks. To make that typical, the source must move the recording far enough away from the blank. Doubling the brightness eventually costs more than doubling the writing budget. This holds even if we demand only the right **average** pulse count and keep the Poisson law for blank.

At high brightness the least average cost, in the action units of the model, grows as **mean count times its natural logarithm**. There is a scheme reaching this leading term. Number a bank of noisy indicators. On each launch the source picks one, boosts it, then lets the reader display the largest number that lit up. The reader gets no separate message. It can produce the full Poisson histogram at every brightness. An unlimited display needs an unlimited bank.

![The left panel shows the failure of shifting only to threshold. The right shows a growing minimum writing cost per count and the actual cost of the construction.](manymarks.png)

For a four-unit input, mean background 0.04 and efficiency 80%, the conventional mean is 3.24. The harmonic wave provides a writing budget of 8. Even the minimum information requirement costs 11.04. The bank uses 20.41. [Two components alone](radialnoise.md) using the variance rule cost 80.07. These three writing costs compare the informative records in the specified experiments. If a harmonic wave must accompany an additional recording, add its cost to the extra writer.

**What failed?** Adding modes greatly reduces the price of imitating a counter. Even so, a fixed writing cost per input action cannot support the whole brightness range. And the bank needs the desired count statistics to choose which indicator to boost. Ordinary coherent-state counting and a classical meter given the intensity and an assumed Poisson emission rule both predict the histogram more simply. This result places a limit on one proposed link between wave geometry and counting. It supplies no reason for one mark to carry a universal amount of action.
