# 36R · The pulse that never goes completely dark

[How the clock changes the wave](clock.md) · [Why a reference is needed](copies.md) · [What a detector can check](missing-check.md)

A perfectly ordinary wave can leave a detector quiet, even when the wave has energy. Adjust a second wave against it and you can make the detector quiet every time. A squeezed pulse behaves differently. Even at the best setting it can give occasional clicks. At every setting there is still some chance of silence.

Can such a pulse do the job of the special input in our proof? **Yes. It can lack a single excitation even when it contains vacuum and pairs.** This gives us a way to supply the missing reference without asking for a setting at which silence is impossible.

## A test with two lights

Compare two pulses. One is squeezed and one is thermal. Both leave the detector quiet four times in five. Divert a quarter of each pulse to a second detector. Count how often that detector clicks **and the main one stays quiet**.

| Ideal preparation | Chance of this event |
|---|---:|
| Squeezed pulse | 0.915% |
| Same pulse with its phase randomized | 0.915% |
| Thermal pulse | 4.211% |

The event is easy for a single excitation. For a pair, both have to go down the side path. Halve the small tap and single contributions roughly halve. Pairs contribute a quarter as often. In the exact argument, a vanishing initial slope together with some non-vacuum signal suffices.

Now keep a little of the light for the next experiment. If the first available group is a pair, take one member as the herald and keep the other. Require silence everywhere else. The analogous construction works even if the first available group contains more than two. Filtering can make the accepted pulse approach one excitation. The acceptance probability falls as the approximation improves.

![Weak-tap curves, effects of loss on filtering and an apparent purity signal produced by a very mixed source](missing.png)

## What does this say about time?

A [driven retiming](emission.md) can amplify one wave component and reduce the other. The ideal quantum description predicts squeezed light on an empty input in suitable modes. **We can now tell what property of that light matters to the proof.** Even a random mixture of the even occupations supplies it. The phase that would identify the orientation of the stretch is unnecessary here.

In fact any pure one-mode input except an ordinary coherent wave will do. Adjust the reference until silence is most likely. The first term then vanishes. This is a statement about the measured one-mode table, which can already be reconstructed without the special source. A separate [two-copy test](missing-proof.md#can-the-first-relative-term-alone-recognize-purity) recognizes exact purity, though measurement error can fool it badly.

We still assume an independent supply of the pulse, passive wave transformations, calibrated quiet measurements and actual outcomes. A change of time coordinates supplies no power and guarantees no such source. The geometry of a minimum on the time boundary is useful for comparing wave histories. This result explains a different step, the references needed to reconstruct a state from optical measurements.

[Proof](missing-proof.md) · [Finite experiment and error budget](missing-check.md) · [Screen and protocol](missing-protocol.md) · [Index](README.md)
