# 40Q · What a hidden label costs in time

[Two colors](pairtime.md) · [Prior results](sheettime-protocol.md) · [Proof](sheettime-proof.md) · [Test and code](sheettime-check.md)

Imagine turning one signal into two. Give the second one between 35% and 45% of the energy. Put a mark on a piece of memory indicating which side of 40% it received. Leave the memory unread.

**Could we tell that a perfect mark was there?** Try measuring only the time between the two arrivals. Waves from opposite halves can reinforce one another at short delays. If they leave perfectly distinguishable marks, that reinforcement disappears, even when nobody reads them. A sufficiently large short-delay score rules out any such mark remaining in the stated model.

![At the same depth on a sheet, three waves with identical energy probabilities have different profiles. A second graph shows the two-color optimizer's delay mean growing as the measurement is extended.](sheettime.png)

The left plot shows three ways to prepare the same flat spread of energy shares. The area under each curve predicts the corresponding clock score at the upper edge of the input band, before the finite cutoff.

| What's different? | Predicted mean score for the whole band with cutoff |
|---|---:|
| Both halves in step | 0.44843 |
| A perfect mark left in memory | 0.27914 |
| One half turned through half a cycle | 0.10986 |

The time score starts at one and decays exponentially as the arrivals get farther apart. Very late and missed events earn zero. Even a perfect mark with **unknown** wave shapes inside the halves scores at most 0.315168 under our calibrated support and leakage assumptions. The [proposed test](sheettime-check.md) uses 610 launches plus independent calibration. A low score alone cannot tell a mark from an unfortunate phase. Reversing the phase of one half changes which case gives the largest score.

## Why draw the sheet?

Along one edge write the wave for each possible share, including its phase. Fill in the interior as smoothly as possible, minimizing the total squared slope. Measure the squared size of the wave along a line parallel to the edge. Its integral gives the average exponential timing score. Farther inside, the same drawing predicts a clock with a shorter tolerance. The stretch of the entire sheet gives the average absolute delay in scaled units, when finite.

The same rule [previously gave the action of a classical pulse](../ActionScale/boundary.md) from its integrated field history. This time the edge carries the amplitude for possible energy splits. The two edges represent different quantities. They share the mathematics because both measurements weight a Fourier component by the absolute value of its conjugate coordinate. The interior is determined by the edge. No physical travel through the interior has been inferred.

## Where the best score fails

The right plot follows our [best two-color wave](pairtime.md). It scores well in a short gate but **has infinite mean absolute delay**. Sharp jumps in its spectrum create persistent tails. Smoothing can come arbitrarily close to the score with a finite mean. A triangular amplitude gives one example of how to stop the divergence.

Conventional quantum mechanics obtains all of this by Fourier transforming a pair amplitude and adding probabilities for orthogonal memory records. The sheet unifies a family of observations and a cost. It supplies no explanation yet for why the original signal carries one quantum, why a memory mark becomes an enduring individual result, or why a particular interaction takes place.
