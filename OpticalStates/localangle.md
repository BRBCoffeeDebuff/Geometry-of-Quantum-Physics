# 44B · How fast can a match turn into a miss?

[Plan](../RESEARCH_PLAN.md) · [Literature](localangle-protocol.md) · [Proof](localangle-proof.md) · [Checks](localangle-check.md)

Imagine turning two polarization controls until a binary test always gives yes. The settings for a perfect no lie on the opposite side of a globe. Mark a route along a great circle from the first point to the other. Use radians on that globe. For linear polarization these angles are twice the physical rotation of the polarizer.

Turn each match probability $P$ into an angle by choosing the number $d$ between zero and $\pi$ for which $\cos d=2P-1$. This is just a change of scale. Any binary table allows it. A physical assumption enters when we insist that a detour through a third setting can never shorten that measured distance.

## A short proof

Suppose that at **each** setting a tiny turn of size $h$ away from a perfect match makes the miss rate grow no faster, to leading order, than $h^2/4$. Then each short step covers at most its own length in measured angle. The whole trip is $\pi$ radians long, and it has to cover exactly $\pi$ of measured angle to reach a perfect no. **Every part of the trip has to use its full length.**

Take an intermediate point at $66.42^\circ$ on this globe, with cosine 0.4. Its measured angle must also have cosine 0.4. Its match probability is therefore $(1+0.4)/2=0.7$. The same argument works for every pair, without the [common drawing of arrows](commonrate.md) or the [120° calibration](threepoints.md).

![Each assumption alone permits an incorrect probability. Finite calibration chains leave an interval around the answer.](localangle.png)

The orange law passes every three-setting geometry check, yet small turns cause too many misses. The green law has precisely the requested leading sensitivity. It gives **75.64%** instead of 70% and fails the detour test. A third example hides its extra motion on a set of zero area. An ordinary random selection of starting points misses that set with probability one. Finite changes can still reveal the problem.

## What did we assume?

The local coefficient is already the curvature of the usual probability law at a perfect match. It can be estimated near alignment but needs independent physical justification. A classical pair of waves gives the same *power* fraction by projection. Calling this a single-trial probability would insert the step we set out to explain. The conventional quantum calculation assumes the probability rule and takes one squared inner product.

This version of the distance idea is economical. It concerns the space of controlled settings. It provides no extra direction of travel for light, no action spacing and no selection of a particular detector on a run. The next question is whether averaging **finite** small turns, before taking any limit, can catch the hidden motion.
