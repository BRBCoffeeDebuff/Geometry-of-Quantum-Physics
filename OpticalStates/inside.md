# 42F · One photon can escape

[Proof](inside-proof.md) · [Measurements and checks](inside-check.md) · [Search](inside-protocol.md) · [Index](README.md)

How can we make sure a receiver gets a fair chance to see both photons? The previous answer assumed a limit on the root mean square duration and bandwidth. A tiny amount of light very far away can dominate either average. It is hard to rule out that possibility from a short record.

**Use two fractions instead.** On fresh copies, measure the fraction of photons arriving within a time window. On other copies, measure the fraction in a band of colors. Count against a known total, including everything the instruments missed. Add the two fractions. This sum can be larger than one because these are two separate experiments.

![A central wave and a delayed wave give very different double storage for the same one-body measurements](inside.png)

Here is the trap. Send one photon in each of the two waves on the left. The orange one stays entirely in the color band even as we move it far to the right. The other wave scores well in both windows. Their average sum stays above 1.3685. Yet a chamber listening near zero has a vanishingly small chance to catch both. Now send **both photons in the same wave**, choosing blue or orange with equal chances. The average wave images are identical. This time a pair arrives together near zero on half the trials. At the last plotted delay the predicted double storage rates in a single chamber differ by a factor of about 84,000.

## When does the trick stop working?

Let $h$ be the largest sum attainable by a single wave. One escaping photon can keep a score of one. Its partner can score at most $h$. The exact dividing line for the pair average is therefore $(1+h)/2$. The [proof](inside-proof.md) explains why even complicated quantum correlations cannot beat this escape limit. For the narrow example the line lies between 1.368550 and 1.379479. A lower bound of 1.38 on the sum guarantees some minimum sensitivity in the continuously varied receiver. This proof alone gives no useful number of trials.

For a practical comparison, widen both windows and certify a sum of 1.80. At least 80% must then be in the time window. At least 60% of the pairs have **both** photons there. Direct counting uses only this last observation. Our conservative [comparison](inside-check.md) gives 531 test launches for broadband counters versus over 128 million for two chambers, plus independent calibration. If the aim is simply to see a pair, the time fraction alone is enough.

The two fractions are accessible with a calibrated photon count and an independent source promise. Neither explains where the photons or their unit of action came from.
