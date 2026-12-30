# 48U · A mode that wins one comparison can fail another

[Screen](missingterm-protocol.md) · [Proof](missingterm-proof.md) · [Checks](missingterm-check.md) · [Previous optimum](shortmix.md)

We found a smooth wave that lets one detector tell two sources apart. Is it always the right wave to keep? Consider a different pair, C and D. In one, no pulse ever contains just one photon. In the other, nearly 6% of launches do. **Their clocks agree, and even the complete number histograms in the smooth wave agree.**

The detector can make two widely separated input times overlap again. That is useful for some questions, but it exposes an unknown correlation between the polarization labels. The new pair uses this correlation to hide the difference.

![The new preparations defeat the smooth projection. Cancelling one outside amplitude gives a useful extra setting on the original sources.](missingterm.png)

For three input times and at most four photons there is a simple fix. On a second set of launches, combine the four exit times with amplitude weights $(-1,1,1,-1)/2$. The first and last input times each cancel, leaving only the middle one. Measure **how often four photons appear** in this combination. With the earlier phase-averaged arrival table, that one extra probability determines the entire incident number distribution, even with hidden states. A tilted version that retains part of the first input strengthens sensitivity to the missing quantity.

There is a cost. Even the improved four-count signal for the original pair is only 225 extra events per million launches at 90% efficiency. Our assumed calibration uncertainty is larger. A fourth possible input time also defeats this particular fix.

The smoothest wave answered a specified discrimination problem. To reconstruct a distribution across sources we needed a different cancellation. Both calculations assume conventional quantum counts and a source with a known maximum photon number.
