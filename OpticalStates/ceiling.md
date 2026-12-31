# 38M · Too many large readings

[Prior results](ceiling-protocol.md) · [Proof](ceiling-proof.md) · [Cost](ceiling-cost.md) · [Test and checks](ceiling-check.md) · [Guide](chain.md)

**Even if the detector can choose any signal rule, two promises are incompatible.** Send in vacuum. Promise that every signal leaves exactly one excitation in a specified outgoing mode. Also promise that a signed measurement of this mode, over all attempts together, still looks like vacuum. The two promises cannot both hold at any nonzero signal rate.

Only one histogram is involved. We have dropped almost all of [the previous meter assumptions](payment.md). The verdict uses the conventional shapes of a vacuum wave and a one-excitation wave. It applies to this outgoing mode, without saying what happened inside the detector.

## Why the edge of the histogram decides it

A vacuum reading follows a bell curve. In a one-excitation state the same bell curve is multiplied by the **square of the reading**, measured in vacuum standard deviations. Large excursions therefore become more likely.

Suppose 29.29% of launches produce signals. Even with 80% measurement efficiency, the signals alone would force at least **6.35% of all launches** to give a reading beyond about two standard deviations in either direction. Vacuum gives **4.50%** at that threshold. Whatever happens on blanks can only add to the tail. No sorting by the flag is needed.

![The large readings from one-excitation signals alone exceed what vacuum permits. The second panel tracks the cost of a family of filters approaching the best possible one-excitation fraction.](ceiling.png)

## How close can we get?

Keep the same signal rate and the exact vacuum histogram.

| Allowed change | Greatest fraction with one excitation given a signal |
|---|---:|
| Original linear probe | 60.36% |
| Change how the wave is updated, keep the original calibration and preserve the quadrature | 96.60% |
| Allow any calibration and require only the vacuum histogram on this input | 97.78% |

The last number is a limiting value for finite mean occupation. To see the difficulty, try to give the signal exactly the one-excitation shape. Where this would use more than the entire available bell curve, give it everything available. The blank wave must then fall to zero so abruptly at the join that its mean occupation diverges. Rounding that corner costs a little accuracy. A [calculation of the cost](ceiling-cost.md) shows that each additional decimal place near the best value eventually adds about the same amount of mean occupation.

**What failed.** A clever choice of phase or signal probability cannot achieve a perfect excitation at fixed positive rate while leaving even this one histogram alone. One may instead allow a change in that histogram. The [minimum change](ceiling-proof.md) is computable. A physical model of action deposited in the probe could also have a different outgoing field. The argument does not derive a universal quantum of action or show a failure of quantum mechanics.
