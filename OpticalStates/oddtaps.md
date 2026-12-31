# 46D · A dark spot under the microscope

[Research plan](../RESEARCH_PLAN.md) · [Prior work](oddtaps-protocol.md) · [Proof](oddtaps-proof.md) · [Reproduction](oddtaps-check.md)

In the [last calculation](oneabsent.md) we used an assumption about places where the quiet probability vanishes. We required the picture to be smooth however closely we looked. Can that come from the behavior of the apparatus?

Take two independent preparations. Mix them as before and keep the difference output. Divert one sixteenth of its power to three equal taps. Look for a rare event. **Every tap responds while the main arm stays quiet.** Repeat the thought experiment with 7 taps, then 15, 31 and so on. The total fraction diverted stays fixed.

A physical probability must be nonnegative. The [proof](oddtaps-proof.md) shows that even these scattered requirements force the picture of quiet probabilities to be smooth, assuming the stated optical calibration. Rough edges would put too much weight into fine variations. For odd numbers of taps, those variations can drive the calculated probability below zero.

![Three plausible quiet curves at left. At right the fractional powers eventually give a negative probability, shown by a hollow symbol at the absolute magnitude.](oddtaps.png)

The orange curve is a trap. With squared reference amplitude $u$, it follows $u^{3/2}e^{-u}$ up to normalization. It passes the local differential equation, even at its dark center. Yet quantum wave amplitudes have zeros of integer order. With three taps the calculated probability is positive. At seven it is about **minus 2.5 parts per billion**. That is a contradiction in the proposed description. One could never observe a negative frequency.

## What the price tells us

We can trade the mathematical assumption of smoothness for assumptions about a family of measurements. This makes the logic more explicit. As a practical experiment it is expensive. Even a three-tap comparison between ordinary sources can take millions of pairs with the chosen weak split. A finite set of accurate measurements can only constrain some of the fine detail.

The conventional explanation uses the count distribution of the difference beam. To hit every tap without sending anything down the main arm, at least as many excitations must be present as there are taps. Their allocation gives a manifestly positive probability. Our reverse argument asks what can be learned before assuming such a distribution. It does not give a microscopic account of why a counter clicks.
