# 56E · Four phase settings and one quiet output

[Proof](darkcarry-proof.md) · [Checks](darkcarry-check.md) · [Literature and protocol](darkcarry-protocol.md)

A receiver can reproduce a laser's average wave and still destroy a quantum message. Can we test whether it delivers a whole photon and preserves the phase of a superposition with the empty state?

**Yes, under ordinary quantum mechanics.** Use the four [previous preparations](seenblank.md) with a common reference. Look at the two opposite differences in the mean output field. Set the input to vacuum on additional trials and measure the average number of photons emitted into the target mode.

If those differences reproduce the ideal response and the blank is exactly dark, the receiver transfers the entire two-state message. Even a hidden memory cannot keep a copy of which input came in. This conclusion says nothing about where the message was stored between preparation and release.

## A realistic imperfection

Suppose independent bounds put the calibrated response at least at 0.999 of ideal and the mean blank at most at 0.001 photons per use. On a separate test with one photon in, the chance of getting exactly one in the target is at least **99.01%**. If half of an entangled pair is sent, the probability of passing a test against the original pair is at least **99.45%**. Examples attain both limits.

![Small blank means permit strong delivery guarantees. The fraction of nonempty blanks can fall while the mean stays near one.](darkcarry.png)

## The trap

A detector that reports only whether a blank produced any light can miss the important part. Imagine one blank in 100,001 contains 100,000 photons. A device using such a rare bright component can give exactly the ideal mean field on every phase probe while always sending 100,001 photons on the one-photon test. Its average blank is close to one photon. The device requires a strong external supply.

There is also a trap in the other direction. A good chance of receiving exactly one photon still allows a huge mean energy if the occasional error is bright enough.

**What did we assume?** We started with controllable vacuum and single-photon inputs, a quantum channel, a phase reference and a calibrated photon measure. This shows how much can be deduced about transmission without assuming linear optics. It does not derive the existence of the photon or a rule for the occurrence of a detector record.
