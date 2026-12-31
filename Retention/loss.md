# 31W · What if almost half the light goes missing?

[Research record](README.md) · [Proof and counting test](loss-proof.md) · [Prior work](loss-protocol.md)

Imagine four time slots. Test them separately. A flash in the first slot comes back on 36% of launches, the next on 49%, the next on 64% and the last on 81%. For now, nothing ever comes back in the wrong slot. The rest goes missing. Is there enough information left to test whether the wave keeps its phase?

**Yes, with one more preparation.** Spread a photon evenly across all four times. At the output, undo that preparation and count how often it reappears in the original port. Suppose it does so on 45% of all launches.

Then any combination of these slots has at least a **23.59%** chance of returning to its own matched port. The limit is sharp. A device can actually give that low a return. All percentages include missing photons.

![The shortest segment from the origin to a triangle bounds the return. The orange dashed curve overestimates the guarantee when the four losses are treated as equal.](loss.png)

## The two weakest slots matter most

Take the square roots of the four measured fractions. Draw arrows of lengths .6, .7, .8 and .9. For the equal pulse the length of the average arrow must be the square root of .45. Another pulse can put different weights on the arrows. Its average can land anywhere in the region they enclose.

To make the worst possible device, turn the two shortest arrows away from one another. Line up the two longer ones with the sum of the short pair. The longer arrows help the device pass the equal-pulse test, while a pulse using only the two weaker slots can come close to canceling itself. In the picture the closest point to the origin uses 58.87% of the first slot and 41.13% of the second.

The proof also allows a detector to keep hidden information about the time slot. The arrows can then need many more dimensions. The same two-slot example remains the worst case.

## Why count the wrong times separately?

The earlier [calibration](tail.md) treated almost any missing photon as a possible disturbance and often produced no answer. Here a photon can be lost entirely. The remaining problem is a wave coming back **in another time slot**. That wave can interfere with a signal already there. In a separate example, even half a percent of unwanted returns per slot can reduce a seemingly guaranteed 36% to 25%.

A simulated test with the four unequal transmissions still caught a device deliberately switched between preparations. Using one average efficiency can instead give a false guarantee. Even with perfectly aligned phases, that shortcut promises a 55% minimum when the first slot alone returns just 36%.

The same geometry applies to energy fractions in a passive classical wave system. In the photon version we assume a single excitation and quantum probabilities. Observing a loss does not identify where the energy went, how much one detector kept, or why the input carried one excitation. Those are separate physical questions.
