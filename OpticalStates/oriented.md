# 37A · Why the size and direction of a small loop matter

[Current guide](chain.md) · [Proof and assumptions](oriented-proof.md) · [Checks and proposed experiment](oriented-check.md) · [Prior work](oriented-protocol.md)

Draw a tiny square on a page. The horizontal coordinate tells you how much cosine to add to a tone. The vertical coordinate tells you how much sine. Walk around the square counterclockwise. A device that doubles cosine and halves sine changes the square into a rectangle with the same area. A mirror also keeps the area, but the walk becomes clockwise.

**Can we learn both of those rules from what a detector reports?** For one mode there is a conditional yes. Assume an actual reverse operation on the available inputs, calibrated reference waves, freedom to turn the phase and interchangeability of preparations with identical measured responses. Adding a reference must translate the whole pattern of quiet probabilities through a fixed linear map. Ask that the machine change the measured response of empty space even after correcting a fixed offset.

## Why keep the area?

Apply the machine twice with appropriate rotations. We can arrange for the first pass to stretch along one direction and the second along the other. The combined effect on both coordinates is multiplication by the signed area factor.

Suppose the factor has magnitude different from one. In one direction of operation we have a magnifier. In this model a reversible magnifier must leave the empty response unchanged. It also commutes with the original machine. So either magnifying the empty input first or magnifying the machine's output must give the same result. The first order leaves its response alone. The second scales any change in its fluctuations. Only an area factor of magnitude one is consistent with a changed empty response.

There is a useful failure case. If the machine just reads and rewrites ordinary wave settings, it can magnify both numbers perfectly. Empty stays empty. The [proof](oriented-proof.md) shows that if reversible magnification is possible in this setting, **every** available one-mode response admits an ordinary random-wave description.

## Why keep the direction?

A mirror can look consistent when tested on one tone alone. Mix the tone with an empty reference, mirror one arm, and recombine. This would let us keep the quiet cosine of a stretched input and replace its noisy sine with that of an empty reference. The result would have **more than a 100% chance of silence**. An actual phase-conjugating device adds noise.

![A magnifier drives a quiet rate below zero for a test mixture. Perfect reversal of just one arm raises silence above one. Two admissible controls stay within bounds.](oriented.png)

At gain two and half transmission, [standard optics](oriented-check.md) predicts 83.86% silence for a bypass and 86.77% for a specified noisy mirror. The impossible perfect mirror would require 110.94%. These are calculations. No new laboratory data have been taken.

The [earlier argument](multi.md) assumed that the area with its direction was preserved. For one active mode we can now obtain it from physical reversibility, measured response and access to a reference. Those conditions are substantial. A clock that can replay a recording backward does not ensure them. A rule about the **ratio** of two areas still leaves the value of a universal unit of action unexplained.
