# 27Q · Add the same wave twice and learn something new

[Research record](README.md) · [Prior work](intersect-protocol.md) · [Proof](intersect-proof.md) · [Error budget and simulation](intersect-test.md)

**One width of calibration pulse can be enough to force the squared wave rule.** The missing ingredient in [the previous result](narrow.md) was a way to compare different preparations of the same statistical mixture. In the argument below even the chances of the individual branches can be unknown.

![Two wave pairs sharing a difference, with finite precision bounds](intersect.png)

## Think about two recipes

Take two real, positive wavefunctions. In one recipe prepare either the first or the second. In the other prepare either their sum or their difference. Normalize the chosen state before using it. Suppose the two recipes **can** give exactly the same overall histogram. We do not specify how frequently to choose each ingredient. The frequencies must work for the entire histogram at once.

We already know how the meter responds to an ordinary bell-shaped pulse. The distance principle from [27P](narrow-proof.md) then fixes its response to sums of such pulses made with positive coefficients. This leaves one mystery in our recipes, the difference.

Add the same extra peak to both original waves. This changes three of the inputs, but the peak cancels exactly in their difference. Run the reasoning a second time. The unknown histogram now has to fit both comparisons. The proof shows that the only common answer is the **square of the normalized difference**. The branch frequencies then follow as well.

Any real wave can be approached by differences of positive sums of translated bell shapes. The same distance bound carries the answer to the limit and then fixes the reading probabilities for complex waves too.

## How much does a small error matter?

Place the first two peaks 0.56 vacuum RMS units to either side of zero. Put the shared peak at 4. Count readings in the band from −0.5 to 0.5. If each mixture comparison agrees to within 0.001 in total variation, including reference errors, the probability for a single excitation must be **below 9%**. Ordinary quantum mechanics gives 3.09%. The earlier alternative gives 32.56%. Repeating the original setup without changing the background leaves that much freedom even in the limit of perfect mixture agreement. A larger tolerance of 0.005 also spoils the 9% guarantee.

## What did we spend?

We kept the usual geometry of pure states and the principle that measurements cannot increase statistical separation. We calibrated one translated family of pulses. We also required the two recipes to agree for specified superpositions. That last condition has physical content. It would follow from suitable remote preparation, stable responses to the same conditional states and no-signalling together. No-signalling by itself is insufficient.

The peaks in the picture are **amplitudes in the space of states**. Adding two laser beams in a laboratory does not automatically prepare the sum of their quantum state vectors. The proof may save unlimited squeezing while asking for preparations that are difficult in a different way. It explains why the coordinate probabilities have their familiar form under these premises. It leaves open the preparation mechanism, the physical scale of action and the occurrence of a particular reading.
